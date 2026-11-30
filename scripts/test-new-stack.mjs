import { spawn } from 'child_process';
import path from 'path';

const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--remote-debugging-port=9243', '--disable-gpu', 'about:blank'
]);

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function main() {
  await sleep(1000);
  const res = await fetch('http://127.0.0.1:9243/json/version');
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
  const pageWs = new WebSocket('ws://127.0.0.1:9243/devtools/page/' + target.result.targetId);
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

  // Apply style test dynamically to inspect
  await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(9.5);' });
  const evalRes = await sendPage('Runtime.evaluate', {
    returnByValue: true,
    expression: `(() => {
      const stack = document.getElementById('drag-doc-stack');
      stack.style.top = '365px';
      stack.style.left = '50%';
      stack.style.right = 'auto';
      stack.style.transform = 'translateX(-50%)';

      const dz = document.getElementById('web-dropzone').getBoundingClientRect();
      const stackR = stack.getBoundingClientRect();
      return {
        dz: { x: dz.x, y: dz.y, w: dz.width, h: dz.height, cx: dz.x + dz.width/2, cy: dz.y + dz.height/2 },
        stack: { x: stackR.x, y: stackR.y, w: stackR.width, h: stackR.height, cx: stackR.x + stackR.width/2, cy: stackR.y + stackR.height/2 },
        dxToCenter: (dz.x + dz.width/2) - (stackR.x + stackR.width/2),
        dyToCenter: (dz.y + dz.height/2) - (stackR.y + stackR.height/2)
      };
    })()`
  });
  console.log('STACK BELOW DROPZONE TEST:', JSON.stringify(evalRes.result.result.value, null, 2));

  chrome.kill();
  process.exit(0);
}

main().catch(e => { console.error(e); chrome.kill(); process.exit(1); });
