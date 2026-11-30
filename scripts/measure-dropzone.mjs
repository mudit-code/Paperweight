import { spawn } from 'child_process';
import path from 'path';

const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--remote-debugging-port=9241', '--disable-gpu', 'about:blank'
]);

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function main() {
  await sleep(1000);
  const res = await fetch('http://127.0.0.1:9241/json/version');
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
  const pageWs = new WebSocket('ws://127.0.0.1:9241/devtools/page/' + target.result.targetId);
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

  await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(9.5);' });
  const evalRes = await sendPage('Runtime.evaluate', {
    returnByValue: true,
    expression: `(() => {
      const dz = document.getElementById('web-dropzone').getBoundingClientRect();
      const hero = document.getElementById('hero-stage').getBoundingClientRect();
      const vault = document.getElementById('vault').getBoundingClientRect();
      const mouse = document.getElementById('virtual-mouse').getBoundingClientRect();
      return {
        dropzone: { x: dz.x, y: dz.y, w: dz.width, h: dz.height, cx: dz.x + dz.width/2, cy: dz.y + dz.height/2 },
        hero: { x: hero.x, y: hero.y, w: hero.width, h: hero.height },
        mouse: { x: mouse.x, y: mouse.y, w: mouse.width, h: mouse.height }
      };
    })()`
  });
  console.log('MEASURED RECTS:', JSON.stringify(evalRes.result.result.value, null, 2));
  chrome.kill();
  process.exit(0);
}

main().catch(e => { console.error(e); chrome.kill(); process.exit(1); });
