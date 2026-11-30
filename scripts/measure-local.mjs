import { spawn } from 'child_process';
import path from 'path';

const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--remote-debugging-port=9242', '--disable-gpu', 'about:blank'
]);

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function main() {
  await sleep(1000);
  const res = await fetch('http://127.0.0.1:9242/json/version');
  const data = await res.json();
  const ws = new WebSocket(data.webSocketDebuggerUrl);
  await new Promise(r => ws.addEventListener('open', r));

  let id = 1;
  const callbacks = new Map();
  ws.addEventListener('message', evt => {
    const msg = JSON.parse(evt.data);
    if (callbacks.has(msg.id)) callbacks.get(msg.id)(msg);
  });
  function send(method, params = {}) {
    return new Promise(r => { const reqId = id++; callbacks.set(reqId, r); ws.send(JSON.stringify({ id: reqId, method, params })); });
  }

  const target = await send('Target.createTarget', { url: 'about:blank' });
  const pageWs = new WebSocket('ws://127.0.0.1:9242/devtools/page/' + target.result.targetId);
  await new Promise(r => pageWs.addEventListener('open', r));
  pageWs.addEventListener('message', evt => {
    const msg = JSON.parse(evt.data);
    if (callbacks.has(msg.id)) callbacks.get(msg.id)(msg);
  });
  function sendPage(method, params = {}) {
    return new Promise(r => { const reqId = id++; callbacks.set(reqId, r); pageWs.send(JSON.stringify({ id: reqId, method, params })); });
  }

  await sendPage('Page.enable');
  await sendPage('Runtime.enable');
  await sendPage('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  const fileUrl = 'file:///' + path.resolve('website/promo-english.html').replace(/\\/g, '/') + '?clean=1';
  await sendPage('Page.navigate', { url: fileUrl });
  await sleep(1500);

  // Check at t=5.0 (Google search)
  await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(5.0);' });
  let evalRes = await sendPage('Runtime.evaluate', {
    returnByValue: true,
    expression: `(() => {
      const hero = document.getElementById('hero-stage');
      const sb = document.getElementById('google-search-bar');
      const mouse = document.getElementById('virtual-mouse');
      const heroR = hero.getBoundingClientRect();
      const sbR = sb.getBoundingClientRect();
      const mouseR = mouse.getBoundingClientRect();
      return {
        sbScreen: { x: sbR.x + sbR.width/2, y: sbR.y + sbR.height/2 },
        mouseScreen: { x: mouseR.x, y: mouseR.y },
        diff: { dx: (sbR.x + sbR.width/2) - mouseR.x, dy: (sbR.y + sbR.height/2) - mouseR.y }
      };
    })()`
  });
  console.log('AT t=5.0 GOOGLE:', JSON.stringify(evalRes.result.result.value, null, 2));

  // Check at t=9.5 (Browser view)
  await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(9.5);' });
  evalRes = await sendPage('Runtime.evaluate', {
    returnByValue: true,
    expression: `(() => {
      const hero = document.getElementById('hero-stage');
      const dz = document.getElementById('web-dropzone');
      const stack = document.getElementById('drag-doc-stack');
      const mouse = document.getElementById('virtual-mouse');
      const heroR = hero.getBoundingClientRect();
      const dzR = dz.getBoundingClientRect();
      const stackR = stack.getBoundingClientRect();
      const mouseR = mouse.getBoundingClientRect();
      return {
        dzScreen: { x: dzR.x + dzR.width/2, y: dzR.y + dzR.height/2 },
        stackScreen: { x: stackR.x + stackR.width/2, y: stackR.y + stackR.height/2 },
        mouseScreen: { x: mouseR.x, y: mouseR.y }
      };
    })()`
  });
  console.log('AT t=9.5 BROWSER:', JSON.stringify(evalRes.result.result.value, null, 2));

  chrome.kill();
  process.exit(0);
}

main().catch(e => { console.error(e); chrome.kill(); process.exit(1); });
