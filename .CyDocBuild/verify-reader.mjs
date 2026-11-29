// DOM-only checks against the real export. No browser, server or native application.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { createDocumentation, createLink, parseLink } from './node_modules/cydoc/dist/index.js';
import { mountViewer } from './node_modules/cydoc/dist/viewer.js';
import image from './node_modules/cydoc/dist/modules/image.js';
import gallery from './node_modules/cydoc/dist/modules/gallery.js';
import graph from './node_modules/cydoc/dist/modules/graph.js';
const workspace = fileURLToPath(new URL('.', import.meta.url));
const lock = JSON.parse(await readFile(new URL('cydoc.lock.json', import.meta.url), 'utf8'));
const { Window } = await import(new URL(`internal/cydoc-source-${lock.revision.slice(0,7)}/node_modules/happy-dom/lib/index.js`, import.meta.url));
const data = JSON.parse(await readFile(new URL('../Documentation/DocData/manifest.json', import.meta.url), 'utf8'));
const baseline = JSON.parse(await readFile(new URL('compatibility.json', import.meta.url), 'utf8'));
const docs = createDocumentation(data);
const settle = async () => { for (let i=0;i<5;i++) await new Promise(resolve => setImmediate(resolve)); };

function fixture(t, hash) {
  const window = new Window({settings:{disableJavaScriptFileLoading:true,enableJavaScriptEvaluation:false,enableImageFileLoading:false,enableCSSFileLoading:false}});
  const route = {hash, href:'file:///offline%20%C3%A9/Documentation.html'+hash};
  let networkCalls = 0;
  const noNetwork = () => { networkCalls++; throw new Error('Network is disabled in the offline fixture'); };
  window.fetch = noNetwork;
  class VisibleObserver {
    constructor(callback) { this.callback=callback; }
    observe(target) { queueMicrotask(() => this.callback([{target,isIntersecting:true,intersectionRatio:1}])); }
    unobserve() {} disconnect() {}
  }
  const bindings={window,document:window.document,localStorage:window.localStorage,location:route,navigator:window.navigator,ResizeObserver:window.ResizeObserver,IntersectionObserver:VisibleObserver,matchMedia:window.matchMedia.bind(window),requestAnimationFrame:window.requestAnimationFrame.bind(window),cancelAnimationFrame:window.cancelAnimationFrame.bind(window),fetch:noNetwork};
  const previous = new Map();
  for (const [key,value] of Object.entries(bindings)) { previous.set(key,Object.getOwnPropertyDescriptor(globalThis,key)); Object.defineProperty(globalThis,key,{configurable:true,writable:true,value}); }
  const host = window.document.createElement('div'); window.document.body.append(host);
  const viewer = mountViewer(host,data,{storageId:'cycodeide-documentation-fixture',assetBase:'DocData/',modules:{image:async()=>image,gallery:async()=>gallery,graph:async()=>graph}});
  const navigate = hash => { route.hash=hash; route.href='file:///offline%20%C3%A9/Documentation.html'+hash; window.dispatchEvent(new window.Event('hashchange')); };
  t.after(async()=>{viewer.destroy();assert.equal(networkCalls,0);await window.happyDOM.abort();window.close();for(const [key,value]of previous){if(value)Object.defineProperty(globalThis,key,value);else delete globalThis[key];}});
  return {host,window,route,navigate};
}

test('offline URL encoding, legacy aliases and actual guide/API search',()=>{
  const base=pathToFileURL(resolve(workspace,'internal','dossier espace-é','Documentation.html')).href;
  const url=createLink({locale:'fr',pageId:'troubleshooting',anchor:'code-services'},base);
  assert.match(url,/%20/);assert.match(url,/%C3%A9/);
  assert.deepEqual(parseLink(new URL(url).hash),{locale:'fr',pageId:'troubleshooting',anchor:'code-services'});
  for (const [alias,target]of Object.entries(baseline.aliases)) {
    const route=docs.canonicalRoute({locale:'en',pageId:alias});
    const [pageId,anchor]=target.split('#');assert.equal(route.pageId,pageId);if(anchor)assert.equal(route.anchor,anchor);
  }
  assert.ok(docs.search('minimap','en',30).some(result=>result.page.id==='settings'));
  const api=docs.search('workspace','en',20,{kind:'api'});assert.ok(api.length);assert.ok(api.every(result=>result.page.kind==='api'));
  assert.deepEqual(docs.availableLocales().map(locale=>locale.code).sort(),['en','fr']);
});

for(const locale of ['en','fr']) test(`${locale}: learning path, section and language, keyboard search and enabled media`,async t=>{
  const {host,window,route,navigate}=fixture(t,`#/${locale}/quickstart/first-work`);
  assert.equal(host.querySelector('article').lang,locale);
  assert.equal(host.querySelector('.pagination-next').getAttribute('href'),`#/${locale}/tour/interface`);
  assert.ok(host.querySelector('.page-breadcrumb a[href="#/'+locale+'/overview"]'));
  assert.equal(window.document.activeElement.id,'first-work');assert.equal(host.querySelectorAll('.content-steps > li').length,4);
  document.dispatchEvent(new window.KeyboardEvent('keydown',{key:'k',ctrlKey:true,bubbles:true,cancelable:true}));
  assert.equal(host.querySelector('.search-dialog').open,true);
  const input=host.querySelector('.search-form input'); input.value='minimap';input.dispatchEvent(new window.Event('input',{bubbles:true}));
  assert.ok(host.querySelectorAll('.search-result').length);
  const kind=host.querySelector('[data-search-kind]');kind.value='api';kind.dispatchEvent(new window.Event('change',{bubbles:true}));input.value='workspace';input.dispatchEvent(new window.Event('input',{bubbles:true}));assert.ok(host.querySelectorAll('.search-result').length);host.querySelector('[data-reset-search-filters]').click();assert.equal(kind.value,'');
  document.dispatchEvent(new window.KeyboardEvent('keydown',{key:'Escape',bubbles:true}));
  assert.equal(host.querySelector('.search-dialog').open,false);
  navigate(`#/${locale}/tour/interface`); await settle();
  const picture=host.querySelector('[data-cydoc-id="interface-image"]');assert.ok(picture.querySelector('.image-pan'));
  const items=host.querySelector('[data-cydoc-id="interface-gallery"]'); assert.ok(items.querySelector('[data-gallery=next]'));
  items.querySelector('[data-gallery=next]').click();await settle();assert.match(items.querySelector('output').textContent,/2 \/ 2/);
  const workflow=host.querySelector('[data-cydoc-id="project-workflow"]');assert.equal(workflow.querySelectorAll('.graph-node').length,5);
  workflow.querySelector('[data-node=find]').click();assert.equal(workflow.querySelector('.graph-details a').getAttribute('href'),`#/${locale}/search/find`);
  const text=workflow.querySelector('.graph-text-view');text.open=true;text.dispatchEvent(new window.Event('toggle'));assert.equal(text.querySelectorAll('[data-locate-node]').length,5);
  const expand=picture.querySelector('[data-action=expand]');assert.ok(expand);expand.click();assert.ok(picture.classList.contains('media-expanded'));
  document.dispatchEvent(new window.KeyboardEvent('keydown',{key:'Escape',bubbles:true}));assert.equal(picture.classList.contains('media-expanded'),false);
  const select=host.querySelector('.locale-control select');select.value=locale==='en'?'fr':'en';select.dispatchEvent(new window.Event('change'));
  assert.equal(route.hash,`#/${select.value}/tour/interface`);navigate(route.hash);assert.equal(host.querySelector('article').lang,select.value);assert.equal(window.document.activeElement.id,'interface');
  navigate(`#/${locale}/troubleshooting/code-services`);assert.ok(host.querySelector('.diagram svg'));assert.ok(host.querySelector('#report'));
  assert.ok([...host.querySelectorAll('.media-error,.module-error')].every(node=>!node.textContent.trim()));
});
