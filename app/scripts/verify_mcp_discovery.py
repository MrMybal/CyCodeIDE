"""Opt-in production MCP/CLI/chat checks in a NEW isolated directory.

Requires the owner's native-execution authorization. Never changes antivirus
settings, reuses a user project or retries a removed/blocked executable.
"""
import argparse
from pathlib import Path
import json
import os
import shutil
import subprocess
import threading
import time
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--installation', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--hub', type=Path)
    args = parser.parse_args()
    output = args.output.resolve()
    if output.exists(): raise RuntimeError('Preserve existing evidence; choose a NEW output directory')
    source = args.installation.resolve()
    if output.is_relative_to(source) or source.is_relative_to(output):
        raise RuntimeError('Keep the isolated output separate from the source installation')
    for name in ('CyCodeIDE.exe', 'cycode_cli.exe', 'app/CyTool.json'):
        if not (source/name).is_file(): raise RuntimeError('Missing production payload; do not retry or relocate a removed binary')
    output.mkdir(parents=True)
    stage = output/'installation'; stage.mkdir()
    for name in ('app', 'icons', 'tools', 'extensions'):
        if (source/name).is_dir(): shutil.copytree(source/name, stage/name)
    for file in source.iterdir():
        if file.is_file() and file.suffix.lower() in ('.exe', '.dll'):
            shutil.copyfile(file, stage/file.name)
    project = output/'project'; project.mkdir()
    (project/'sample.txt').write_text('// café 👋\nint answer = 1;\n', encoding='utf-8')
    original = (project/'sample.txt').read_text('utf-8')
    gui, cli = stage/'CyCodeIDE.exe', stage/'cycode_cli.exe'
    # Local fixture checks must not inherit provider credentials from the user.
    child_env={key:value for key,value in os.environ.items()
               if 'API_KEY' not in key.upper() and not key.upper().endswith('_TOKEN')}
    checks, processes, sessions, model_calls = {}, [], {}, []
    settings = stage/'data/settings/ui-preferences.json'

    class Model(BaseHTTPRequestHandler):
        def log_message(self, *unused): pass
        def do_GET(self):
            data=json.dumps({'object':'list','data':[{'id':'fixture','object':'model'}]}).encode()
            self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
        def do_POST(self):
            # The real Hub scan also probes this fixture's port for MCP.
            if self.path != '/v1/chat/completions':
                self.send_error(404, 'Not a model endpoint')
                return
            assert not self.headers.get('Authorization'), 'The simulated provider needs no credential'
            body=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            has_tool=any(row.get('role')=='tool' for row in body['messages'])
            model_calls.append(has_tool)
            self.send_response(200);self.send_header('Content-Type','text/event-stream');self.end_headers()
            def event(delta, finish=None):
                value={'id':'fixture','object':'chat.completion.chunk','model':'fixture','choices':[{'index':0,'delta':delta,'finish_reason':finish}]}
                self.wfile.write(('data: '+json.dumps(value)+'\n\n').encode());self.wfile.flush()
            try:
                if not has_tool:
                    event({'role':'assistant','content':'Opening the document. '})
                    call=json.dumps({'name':'ide_open_document','arguments':{'path':'sample.txt'}})
                    event({'tool_calls':[{'index':0,'id':'fixture-open','type':'function','function':{'name':'cy_tools_call','arguments':call}}]})
                    event({},'tool_calls')
                else:
                    event({'role':'assistant','content':'The document is open. '});event({'content':'Ready.'});event({},'stop')
                self.wfile.write(b'data: [DONE]\n\n');self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError): pass

    model=ThreadingHTTPServer(('127.0.0.1',0),Model)
    threading.Thread(target=model.serve_forever,daemon=True).start()
    base='http://127.0.0.1:'+str(model.server_port)+'/v1'
    def command(values, stdin=None, env=None, timeout=45):
        result=subprocess.run([str(v) for v in values],cwd=stage,input=stdin,text=True,capture_output=True,encoding='utf-8',errors='replace',timeout=timeout,env=env if env is not None else child_env)
        if result.returncode: raise AssertionError('Production command failed (exit '+str(result.returncode)+'); inspect private local evidence')
        return result.stdout
    def launch(name, preferences, chat=False, frames=600):
        assert all(process.poll() is not None for process in processes)
        settings.parent.mkdir(parents=True,exist_ok=True)
        value=json.loads(settings.read_text('utf-8')) if settings.exists() else {}
        value.update({'checkUpdatesAtStartup':False,'restoreWorkspaceSession':False,'automation':preferences})
        settings.write_text(json.dumps(value),encoding='utf-8')
        old=set((stage/'data/bridge').glob('core-*.json'))
        report=output/(name+'.json')
        config={'connect':False}
        if chat: config={'provider':'openai-compatible','baseUrl':base,'model':'fixture','edit':True,'prompt':'Open sample.txt using the IDE tool.'}
        log=(output/(name+'.log')).open('w',encoding='utf-8')
        process=subprocess.Popen([str(gui),'--workspace',str(project),'--disable-plugins','--test-hidden','--test-frames',str(max(frames,1000000)),'--test-complete-file',str(report.with_suffix('.complete')),'--test-assistant',json.dumps(config),'--test-report',str(report)],cwd=stage,stdout=log,stderr=subprocess.STDOUT,env=child_env)
        processes.append(process)
        deadline=time.monotonic()+90
        while time.monotonic()<deadline:
            if process.poll() is not None: raise AssertionError('Owned GUI stopped before publishing its endpoint')
            for file in (stage/'data/bridge').glob('core-*.json'):
                if file not in old:
                    try: return process, report, file, json.loads(file.read_text('utf-8')), log
                    except (OSError,json.JSONDecodeError): pass
            time.sleep(.05)
        raise AssertionError('Owned GUI did not publish its endpoint')
    def finish(window, profile):
        process,report,descriptor,endpoint,log=window
        report.with_suffix('.complete').touch()
        process.wait(timeout=120);log.close()
        assert process.returncode==0, 'Owned GUI failed'
        state=json.loads(report.read_text('utf-8'))
        assert state['automation']['localAccessProfile']==profile
        assert not state['automation']['error']
        assert state['assistant']['testPhase']==3
        saved=json.loads(settings.read_text('utf-8'))['automation']
        assert saved['localAccessProfile']==profile
        return state
    def http(url, data=None, token=None, session=None):
        headers={'Content-Type':'application/json'}
        if token:headers['Authorization']='Bearer '+token
        if session:headers['Mcp-Session-Id']=session
        request=urllib.request.Request(url,json.dumps(data).encode() if data is not None else None,headers=headers)
        with urllib.request.urlopen(request,timeout=15) as response:
            return json.load(response), response.headers
    def rpc(endpoint, method, params=None, token=None, editing=False):
        url=endpoint['mcpEditUrl' if editing else 'mcpReadUrl'];key=(url,token)
        if method!='initialize' and key not in sessions:
            rpc(endpoint,'initialize',{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'isolated-ide-check','version':'1'}},token,editing)
        value,headers=http(url,{'jsonrpc':'2.0','id':1,'method':method,'params':params or {}},token,sessions.get(key))
        if method=='initialize':
            assert 'result' in value
            assert value['result']['serverInfo']=={'name':'CyCodeIDE','version':'0.7.5'}
            if headers.get('Mcp-Session-Id'):sessions[key]=headers['Mcp-Session-Id']
        return value
    def invoke(endpoint,name,arguments=None,token=None,editing=False):
        return rpc(endpoint,'tools/call',{'name':'cy_tools_call','arguments':{'name':name,'arguments':arguments or {}}},token,editing)
    def unpack(value):
        result=value['result'];assert not result.get('isError'), 'Business operation returned an error'
        return result.get('structuredContent') or json.loads(result['content'][0]['text'])
    def denied(value):
        assert value['result'].get('isError') and 'AccessDenied' in json.dumps(value)
    def unauthorized(endpoint, token=None):
        try: rpc(endpoint,'initialize',{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'isolated-ide-check','version':'1'}},token)
        except urllib.error.HTTPError as error: assert error.code==401;return
        raise AssertionError('Token profile accepted a missing or invalid credential')
    def discovery(endpoint, requires_token):
        for key in ('mcpReadUrl','mcpEditUrl'):
            url=endpoint[key];origin=url.removesuffix('/mcp')
            value,headers=http(origin+'/.well-known/cymcp')
            assert set(value)=={'name','version','protocol','path','requiresToken'}
            assert value=={'name':'CyCodeIDE','version':'0.7.5','protocol':'mcp','path':'/mcp','requiresToken':requires_token}
            assert headers.get('Cache-Control')=='no-store'
            for private in (endpoint.get('readToken'),endpoint.get('editToken'),str(project)):
                if private:assert private not in json.dumps(value)
            for executable in (cli,gui):
                found=json.loads(command([executable,'--sdk','probe-local-mcp',url,'--timeout','2']))
                (output/('probe-'+executable.stem+'-'+url.split(':')[-1].split('/')[0]+'.json')).write_text(json.dumps(found,indent=2)+'\n',encoding='utf-8')
                assert found['status']==('authentication_required' if requires_token else 'active'), {key:found.get(key) for key in ('status','error','name','version')}
                assert found['name']=='CyCodeIDE' and found['version']=='0.7.5'
                if requires_token:assert found['advertised']
            # Existing /v1 authentication stays intact.
            if requires_token:
                try:http(endpoint['readUrl'],{'id':1,'method':'Describe','params':{}})
                except urllib.error.HTTPError as error:assert error.code==401
                else:raise AssertionError('/v1 lost its token protection')
            else:
                _,headers=http(endpoint['readUrl'],{'id':1,'method':'Describe','params':{}})
    try:
        command([gui,'--sdk','--help']);command([cli,'--version'])
        catalogue=json.loads(command([cli,'--sdk','--workspace',project,'--data-dir',output/'headless','list-operations']))
        rows=catalogue.get('operations',catalogue) if isinstance(catalogue,dict) else catalogue
        assert not any(row['id'].startswith('ide_') for row in rows)
        checks['legacyCliAndHeadlessCatalogue']=True
        free=launch('free',{'cacheTtlMs':150},chat=True,frames=1800 if args.hub else 900)
        endpoint=free[3];assert endpoint['localAccessProfile']=='free' and not endpoint['requireToken'] and not endpoint['controlOperations']
        discovery(endpoint,False);checks['freePublicAdvertisementAndSdkProbes']=True
        unpack(invoke(endpoint,'ide_open_document',{'path':'sample.txt'}))
        before=unpack(invoke(endpoint,'documents_read',{'path':'sample.txt'}))
        changed=unpack(invoke(endpoint,'documents_replace',{'path':'sample.txt','text':'// Free café 👋\nint answer = 2;\n','expectedRevision':before['revision']}))
        assert (project/'sample.txt').read_text('utf-8')==original
        assert unpack(invoke(endpoint,'documents_read',{'path':'sample.txt'}))['revision']==changed['revision']
        deadline=time.monotonic()+5
        while time.monotonic()<deadline:
            state=unpack(invoke(endpoint,'ide_state'))
            if any(row['path']=='sample.txt' and row['revision']==changed['revision'] and row['dirty'] for row in state['documents']):break
            time.sleep(.05)
        else:raise AssertionError('The real IDE tab did not observe the native live-buffer mutation')
        selected=unpack(invoke(endpoint,'ide_editor_preferences',{'zoom':1.1,'minimap':True}));assert selected['minimap']
        invalid=invoke(endpoint,'ide_editor_preferences',{'zoom':99});assert invalid['result'].get('isError')
        assert abs(unpack(invoke(endpoint,'ide_state'))['zoom']-1.1)<.01
        cli_state=json.loads(command([cli,'--sdk','--connect',endpoint['mcpReadUrl'],'invoke','ide_state','--params','{}']))
        assert cli_state['activeDocument']=='sample.txt'
        messages=[{'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'isolated-stdio','version':'1'}}},{'jsonrpc':'2.0','method':'notifications/initialized'},{'jsonrpc':'2.0','id':2,'method':'tools/list','params':{}}]
        output_lines=command([cli,'--sdk','--bridge-config',free[2],'mcp'],''.join(json.dumps(row)+'\n' for row in messages))
        assert any(row.get('id')==2 and len(row['result']['tools'])==5 for row in (json.loads(line) for line in output_lines.splitlines() if line.strip()))
        checks['freeActualBusinessCallsValidationCliAndStdio']=True
        if args.hub and args.hub.is_file():
            home=output/'hub-profile';home.mkdir()
            env=dict(child_env,USERPROFILE=str(home),APPDATA=str(home/'roaming'),LOCALAPPDATA=str(home/'local'),CYMCP_HUB_WORKSPACE=str(project))
            config=home/'connection.json';config.write_text(json.dumps({'mcpServers':{'isolated-ide':{'url':endpoint['mcpReadUrl']}}}),encoding='utf-8')
            inventory=json.loads(command([args.hub,'--workspace',project,'--config',config,'--no-port-scan','--list'],env=env,timeout=35))
            matching=[row for row in inventory['servers'] if row.get('serverName')=='CyCodeIDE' or row.get('server_name')=='CyCodeIDE' or row.get('name')=='CyCodeIDE']
            # Store metadata booleans only; never retain the user's full Hub inventory.
            checks['hubConfiguredEndpointDetected']=any(row.get('status')=='verified' and row.get('connection',{}).get('url')==endpoint['mcpReadUrl'] for row in matching)
            scan_env=dict(env,CYMCP_HUB_CONFIG='')
            try:
                inventory=json.loads(command([args.hub,'--workspace',project,'--list'],env=scan_env,timeout=35))
                checks['hubPortScanDetected']=any(row.get('status')=='verified' and row.get('connection',{}).get('url') in {endpoint['mcpReadUrl'],endpoint['mcpEditUrl']} and row.get('serverName')=='CyCodeIDE' for row in inventory['servers'])
            except (subprocess.TimeoutExpired,AssertionError):
                checks['hubPortScanDetected']=False
                checks['hubPortScanUnavailableOrTimedOut']=True
        unpack(invoke(endpoint,'documents_save',{'path':'sample.txt','expectedRevision':changed['revision']}))
        free_state=finish(free,'free');assert not free_state['assistant']['errorCode'] and free_state['assistant']['messages']>=2
        assert any(model_calls), 'Chat did not receive the real business tool result'
        checks['chatStreamsAndRunsRealIdeTool']=True
        for profile,required in (('local-controlled',False),('token-only',True),('protected',True)):
            window=launch(profile,{'localAccessProfile':profile});endpoint=window[3]
            discovery(endpoint,required)
            token=endpoint['readToken'] if required else None
            if required:unauthorized(endpoint);unauthorized(endpoint,'invalid-isolated-token')
            assert 'documents' in unpack(invoke(endpoint,'ide_state',token=token))
            if profile=='token-only':
                assert unpack(invoke(endpoint,'ide_open_document',{'path':'sample.txt'},token=token))['opened']
            else:denied(invoke(endpoint,'ide_open_document',{'path':'sample.txt'},token=token))
            if profile=='protected' and args.hub and args.hub.is_file():
                config.write_text(json.dumps({'mcpServers':{'isolated-ide':{'url':endpoint['mcpReadUrl']}}}),encoding='utf-8')
                inventory=json.loads(command([args.hub,'--workspace',project,'--config',config,'--no-port-scan','--list'],env=env,timeout=35))
                checks['hubProtectedIdentityDetected']=any(row.get('connection',{}).get('url')==endpoint['mcpReadUrl'] and row.get('serverName')=='CyCodeIDE' for row in inventory['servers'])
            finish(window,profile);checks[profile+'AdvertisementProbeAndPermissions']=True
        window=launch('protected-granted',{'localAccessProfile':'protected','allowEditing':True},chat=True)
        endpoint=window[3];unauthorized(endpoint)
        assert unpack(invoke(endpoint,'ide_open_document',{'path':'sample.txt'},endpoint['editToken'],True))['opened']
        denied(invoke(endpoint,'ide_editor_preferences',{'zoom':1.2},endpoint['editToken'],True))
        state=finish(window,'protected');assert not state['assistant']['errorCode']
        checks['protectedGrantedEditingSettingsRemainSeparateAndChat']=True
        saved=json.loads(settings.read_text('utf-8'))['automation']
        window=launch('protected-restored',saved);unauthorized(window[3]);finish(window,'protected')
        checks['explicitProtectedProfilePreservedOnRestart']=True
        window=launch('legacy-controlled',{'requireToken':False,'controlOperations':True,'cacheTtlMs':321})
        assert not window[3]['requireToken'] and window[3]['controlOperations']
        finish(window,'local-controlled')
        assert json.loads(settings.read_text('utf-8'))['automation']['cacheTtlMs']==321
        checks['legacyFlagsAndIndependentPreferencesPreserved']=True
        (output/'results.json').write_text(json.dumps({'checks':checks,'sdkVersion':'0.7.5','sdkRevision':'35d2d4fd85982d3d0ba278594e85fa37f325b4f2'},indent=2)+'\n',encoding='utf-8')
        print(json.dumps(checks,indent=2))
    finally:
        for process in processes:
            if process.poll() is None:
                process.terminate()
                try:process.wait(timeout=10)
                except subprocess.TimeoutExpired:process.kill();process.wait(timeout=5)
        model.shutdown();model.server_close()


if __name__=='__main__':main()
