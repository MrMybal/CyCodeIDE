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
import concurrent.futures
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
    suffix='.exe' if os.name=='nt' else ''
    for name in ('CyCodeIDE'+suffix, 'cycode_cli'+suffix, 'app/CyTool.json'):
        if not (source/name).is_file(): raise RuntimeError('Missing production payload; do not retry or relocate a removed binary')
    output.mkdir(parents=True)
    stage = output/'installation'; stage.mkdir()
    for name in ('app', 'icons', 'tools', 'extensions'):
        if (source/name).is_dir(): shutil.copytree(source/name, stage/name)
    for file in source.iterdir():
        if file.is_file() and (file.suffix.lower() in ('.exe', '.dll', '.so') or file.name in ('CyCodeIDE','cycode_cli')):
            shutil.copy2(file, stage/file.name)
    project = output/'project'; project.mkdir()
    (project/'sample.txt').write_text('// café 👋\nint answer = 1;\n', encoding='utf-8')
    original = (project/'sample.txt').read_text('utf-8')
    gui, cli = stage/('CyCodeIDE'+suffix), stage/('cycode_cli'+suffix)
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
        process=subprocess.Popen([str(gui),'--workspace',str(project),'--disable-plugins','--test-hidden','--test-frames',str(max(frames,1000000)),'--test-complete-file',str(report.with_suffix('.complete')),'--test-assistant',json.dumps(config),'--test-report',str(report)],cwd=stage,stdout=log,stderr=subprocess.STDOUT,env=dict(child_env,CYCODE_IDE_TRACE_FILE=str(output/(name+'.cytrace'))))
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
        capture=(output/(report.stem+'.cytrace')).read_bytes()
        assert b'CyMCP.' in capture
        assert all(marker not in capture for marker in (str(project).encode(),b'sample.txt',b'PRIVATE_TRACE_SENTINEL_cyide080',b'cycodeide://documentation/ai-guide'))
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
            assert value['result']['serverInfo']=={'name':'CyCodeIDE','version':'0.8.0'}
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
            assert value=={'name':'CyCodeIDE','version':'0.8.0','protocol':'mcp','path':'/mcp','requiresToken':requires_token}
            assert headers.get('Cache-Control')=='no-store'
            for private in (endpoint.get('readToken'),endpoint.get('editToken'),str(project)):
                if private:assert private not in json.dumps(value)
            for executable in (cli,gui):
                found=json.loads(command([executable,'--sdk','probe-local-mcp',url,'--timeout','2']))
                (output/('probe-'+executable.stem+'-'+url.split(':')[-1].split('/')[0]+'.json')).write_text(json.dumps(found,indent=2)+'\n',encoding='utf-8')
                assert found['status']==('authentication_required' if requires_token else 'active'), {key:found.get(key) for key in ('status','error','name','version')}
                assert found['name']=='CyCodeIDE' and found['version']=='0.8.0'
                if requires_token:assert found['advertised']
            # Existing /v1 authentication stays intact.
            if requires_token:
                try:http(endpoint['readUrl'],{'id':1,'method':'Describe','params':{}})
                except urllib.error.HTTPError as error:assert error.code==401
                else:raise AssertionError('/v1 lost its token protection')
            else:
                _,headers=http(endpoint['readUrl'],{'id':1,'method':'Describe','params':{}})
    def gateway_checks(endpoint, code_mode):
        tools=rpc(endpoint,'tools/list')['result']['tools']
        names={row['name'] for row in tools}
        assert len(names)==(6 if code_mode else 5) and ('cy_tools_execute' in names)==code_mode
        def tool(name,arguments):return unpack(rpc(endpoint,'tools/call',{'name':name,'arguments':arguments}))
        categories=tool('cy_tools_search',{'view':'categories'})
        (output/('categories-'+str(code_mode)+'.json')).write_text(json.dumps(categories,indent=2),encoding='utf-8')
        assert 'documents' in json.dumps(categories) and 'ide' in json.dumps(categories)
        assert categories['total_functions']>=len(json.loads((stage/'app/IDEAutomationMethods.json').read_text('utf-8'))['operations'])
        functions=tool('cy_tools_search',{'category':'ide','query':'document'})
        assert 'ide.open_document' in json.dumps(functions) and 'inputSchema' not in json.dumps(functions)
        assert 'path' in json.dumps(tool('cy_tools_describe',{'name':'documents.read'}))
        docs=tool('cy_tools_search',{'view':'documentation'})
        (output/('documentation-'+str(code_mode)+'.json')).write_text(json.dumps(docs,indent=2),encoding='utf-8')
        assert 'ai-guide' in json.dumps(docs) and 'cydoc' in json.dumps(docs)
        ai=tool('cy_tools_search',{'view':'documentation','kind':'ai'})
        assert 'ai-guide' in json.dumps(ai) and 'assistant-fr' not in json.dumps(ai)
        guide=tool('cy_resources_read',{'uri':'cycodeide://documentation/ai-guide'})
        assert 'CyCodeIDE' in json.dumps(guide)
        for language in ('en','fr'):
            manual=tool('cy_resources_grep',{'uri':'cycodeide://documentation/manual-text/'+language,'text':'CyCodeIDE','limit':1,'context_lines':1})
            assert manual['matches'] and 'CyCodeIDE' in manual['matches'][0]['text']
        matches=tool('cy_tools_call',{'name':'ide.commands','arguments':{'limit':100},'grep':{'text':'id','limit':1,'context_lines':1}})
        uri=matches['resource']['uri'];seen=[]
        while True:
            seen.extend(matches['matches'])
            if not matches.get('nextCursor'):break
            matches=tool('cy_resources_grep',{'uri':uri,'text':'id','limit':1,'context_lines':1,'cursor':matches['nextCursor']})
            assert len(seen)<150
        assert len(seen)>2 and len({row['line'] for row in seen})==len(seen)
        private=rpc(endpoint,'tools/call',{'name':'cy_resources_grep','arguments':{'uri':uri,'text':'id','limit':1}},editing=True)
        assert private['result'].get('isError'), 'A retained result escaped its principal'
        invalid=rpc(endpoint,'tools/call',{'name':'cy_tools_call','arguments':{'name':'documents.read','arguments':{'path':123}}})
        assert invalid['result'].get('isError'), 'Argument validation was bypassed'
        # Independent parallel requests share the gateway but not request IDs or private result ownership.
        def read(index):
            value,_=http(endpoint['mcpReadUrl'],{'jsonrpc':'2.0','id':1000+index,'method':'tools/call',
                'params':{'name':'cy_tools_call','arguments':{'name':'documents.read','arguments':{'path':'sample.txt'}}}},session=sessions.get((endpoint['mcpReadUrl'],None)))
            return unpack(value)
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
            revisions=[row['revision'] for row in executor.map(read,range(8))]
        assert len(set(revisions))==1
        if code_mode:
            result=tool('cy_tools_execute',{'code':'const sentinel="PRIVATE_TRACE_SENTINEL_cyide080"; const a = await tools.call("documents.read", {path: "sample.txt"}); const b = await tools.call("ide.state", {}); return {revision: a.revision, open: b.documents.length};'})
            assert result['calls']==2 and result['result']['open']>=1
            result=tool('cy_tools_execute',{'code':'const rows = await Promise.all([tools.call("documents.read", {path:"sample.txt"}), tools.call("documents.read", {path:"sample.txt"})]); return rows.map(r => r.revision);'})
            assert result['calls']==2 and len(set(result['result']))==1
        checks['gatewayCategoriesDocumentationGrepParallel'+str(code_mode)]=True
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
        gateway_checks(endpoint,True)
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
        for enabled in (True,False):
            flags=[] if enabled else ['--no-mcp-code-mode']
            output_lines=command([cli,'--sdk','--bridge-config',free[2],*flags,'mcp'],''.join(json.dumps(row)+'\n' for row in messages))
            assert any(row.get('id')==2 and len(row['result']['tools'])==(6 if enabled else 5) for row in (json.loads(line) for line in output_lines.splitlines() if line.strip()))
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
        fallback=launch('without-code-mode',{'localAccessProfile':'free','codeMode':False},chat=True)
        unpack(invoke(fallback[3],'ide.open_document',{'path':'sample.txt'}))
        gateway_checks(fallback[3],False);finish(fallback,'free')
        disabled=launch('without-documentation',{'localAccessProfile':'free','documentation':False})
        value=rpc(disabled[3],'tools/call',{'name':'cy_resources_read','arguments':{'uri':'cycodeide://documentation/ai-guide'}})
        assert value['result'].get('isError');finish(disabled,'free')
        custom=output/'custom-index.json';(output/'guide.md').write_text('Configured CyCodeIDE documentation.',encoding='utf-8')
        custom.write_text(json.dumps({'format':'cycode-documentation-index/1','entries':[{'id':'custom-guide','title':'Configured guide','uri':'cycodeide://test/guide','format':'markdown','kind':'app','file':'guide.md'}]}),encoding='utf-8')
        configured=launch('configured-documentation',{'localAccessProfile':'free','documentationIndex':str(custom)})
        value=rpc(configured[3],'tools/call',{'name':'cy_resources_read','arguments':{'uri':'cycodeide://test/guide'}})
        assert 'Configured CyCodeIDE documentation' in json.dumps(unpack(value));finish(configured,'free')
        checks['documentationDisabledAndCustomIndex']=True
        for profile,required in (('local-controlled',False),('token-only',True),('protected',True)):
            window=launch(profile,{'localAccessProfile':profile});endpoint=window[3]
            discovery(endpoint,required)
            token=endpoint['readToken'] if required else None
            if required:unauthorized(endpoint);unauthorized(endpoint,'invalid-isolated-token')
            assert 'documents' in unpack(invoke(endpoint,'ide_state',token=token))
            if profile=='token-only':
                assert unpack(invoke(endpoint,'ide_open_document',{'path':'sample.txt'},token=token))['opened']
            else:denied(invoke(endpoint,'ide_open_document',{'path':'sample.txt'},token=token))
            if profile in ('local-controlled','protected'):
                value=rpc(endpoint,'tools/call',{'name':'cy_tools_execute','arguments':{'code':'try { await tools.call("ide.open_document", {path:"sample.txt"}); return {allowed:true}; } catch (error) { return {code:error.code}; }'}},token)
                assert unpack(value)['result']['code']=='AccessDenied'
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
        (output/'results.json').write_text(json.dumps({'checks':checks,'sdkVersion':'0.8.0','sdkRevision':'721df76c33e49d7d7b05bb55dc388e2b2207184b'},indent=2)+'\n',encoding='utf-8')
        print(json.dumps(checks,indent=2))
    finally:
        for process in processes:
            if process.poll() is None:
                process.terminate()
                try:process.wait(timeout=10)
                except subprocess.TimeoutExpired:process.kill();process.wait(timeout=5)
        model.shutdown();model.server_close()


if __name__=='__main__':main()
