import { spawn } from 'child_process';
import path from 'path';

const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9236;
const chrome = spawn(CHROME_PATH, [
  '--headless=new',
  `--remote-debugging-port=${PORT}`,
  '--disable-gpu',
  'about:blank'
]);

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function getWsUrl() {
  for (let i = 0; i < 30; i++) {
    try {
      const res = await fetch(`http://127.0.0.1:${PORT}/json/version`);
      const data = await res.json();
      return data.webSocketDebuggerUrl;
    } catch (e) {
      await sleep(200);
    }
  }
  throw new Error('Chrome did not start');
}

async function main() {
  const wsUrl = await getWsUrl();
  const ws = new WebSocket(wsUrl);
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
  const pageWs = new WebSocket(`ws://127.0.0.1:${PORT}/devtools/page/${target.result.targetId}`);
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
  await sendPage('Emulation.setDeviceMetricsOverride', {
    width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false
  });
  const fileUrl = 'file:///' + path.resolve('website/promo-english.html').replace(/\\/g, '/') + '?clean=1';
  await sendPage('Page.navigate', { url: fileUrl });
  await sleep(1500);

  await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(9.5);' });
  const evalRes = await sendPage('Runtime.evaluate', {
    returnByValue: true,
    expression: `(() => {
      const dz = document.getElementById('web-dropzone').getBoundingClientRect();
      const stack = document.getElementById('drag-doc-stack').getBoundingClientRect();
      return {
        dropzoneCenter: { x: dz.x + dz.width/2, y: dz.y + dz.height/2 },
        stackCenter: { x: stack.x + stack.width/2, y: stack.y + stack.height/2 },
        dx: (dz.x + dz.width/2) - (stack.x + stack.width/2),
        dy: (dz.y + dz.height/2) - (stack.y + stack.height/2)
      };
    })()`
  });
  console.log('DROP CALCULATION:', JSON.stringify(evalRes.result.result.value, null, 2));
  chrome.kill();
  process.exit(0);
}

main().catch(e => { console.error(e); chrome.kill(); process.exit(1); });
