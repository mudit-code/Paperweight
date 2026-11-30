import { spawn } from 'child_process';
import path from 'path';

const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--remote-debugging-port=9247', '--disable-gpu', 'about:blank'
]);

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function main() {
  await sleep(1000);
  const res = await fetch('http://127.0.0.1:9247/json/version');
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
  const pageWs = new WebSocket('ws://127.0.0.1:9247/devtools/page/' + target.result.targetId);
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

  for (const t of [5.0, 9.5, 12.0, 13.5]) {
    await sendPage('Runtime.evaluate', { expression: `window.OPENER.seek(${t}); fit();` });
    const evalRes = await sendPage('Runtime.evaluate', {
      returnByValue: true,
      expression: `(() => {
        const m = document.getElementById('virtual-mouse');
        const r = m.getBoundingClientRect();
        const style = window.getComputedStyle(m);
        const stack = document.getElementById('drag-doc-stack').getBoundingClientRect();
        return {
          t: ${t},
          mouseRect: { x: r.x, y: r.y, w: r.width, h: r.height },
          stackRect: { x: stack.x, y: stack.y, cx: stack.x + stack.width/2, cy: stack.y + stack.height/2 },
          transform: style.transform,
          opacity: style.opacity,
          parent: m.parentElement.tagName + '.' + m.parentElement.className
        };
      })()`
    });
    console.log(`TIME ${t}s:`, JSON.stringify(evalRes.result.result.value, null, 2));
  }

  chrome.kill();
  process.exit(0);
}

main().catch(e => { console.error(e); chrome.kill(); process.exit(1); });
