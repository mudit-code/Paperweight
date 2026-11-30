import { spawn } from 'child_process';
import path from 'path';

const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9229;
const chrome = spawn(CHROME_PATH, [
  '--headless=new',
  `--remote-debugging-port=${PORT}`,
  '--disable-gpu',
  'about:blank'
]);

await new Promise(r => setTimeout(r, 1200));
const res = await fetch(`http://127.0.0.1:${PORT}/json/version`);
const data = await res.json();
const ws = new WebSocket(data.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));

let id = 1;
const callbacks = new Map();
ws.addEventListener('message', evt => {
  const msg = JSON.parse(evt.data);
  if (callbacks.has(msg.id)) {
    const cb = callbacks.get(msg.id);
    callbacks.delete(msg.id);
    cb(msg);
  }
});
function send(method, params = {}) {
  return new Promise(r => { const reqId = id++; callbacks.set(reqId, r); ws.send(JSON.stringify({ id: reqId, method, params })); });
}

const target = await send('Target.createTarget', { url: 'about:blank' });
const pageWs = new WebSocket(`ws://127.0.0.1:${PORT}/devtools/page/${target.result.targetId}`);
await new Promise(r => pageWs.addEventListener('open', r));

pageWs.addEventListener('message', evt => {
  const msg = JSON.parse(evt.data);
  if (callbacks.has(msg.id)) {
    const cb = callbacks.get(msg.id);
    callbacks.delete(msg.id);
    cb(msg);
  }
});
function sendPage(method, params = {}) {
  return new Promise(r => { const reqId = id++; callbacks.set(reqId, r); pageWs.send(JSON.stringify({ id: reqId, method, params })); });
}

await sendPage('Page.enable');
await sendPage('Runtime.enable');
const fileUrl = 'file:///' + path.resolve('website/promo-english.html').replace(/\\/g, '/') + '?clean=1';
await sendPage('Page.navigate', { url: fileUrl });
await new Promise(r => setTimeout(r, 1500));

await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(6.2);' });
const resEval = await sendPage('Runtime.evaluate', {
  returnByValue: true,
  expression: `(() => {
    const el = document.getElementById('search-input-text');
    const tween = window.OPENER.tl.getChildren().find(c => c.startTime() === 5.4 && c.duration() === 1.3);
    const target = tween.targets()[0];
    const beforeText = el.textContent;
    if (tween.vars && tween.vars.onUpdate) {
      tween.vars.onUpdate();
    }
    return {
      tlTime: window.OPENER.tl.time(),
      beforeText,
      afterText: el.textContent,
      targetCount: target.count,
      progress: tween.progress()
    };
  })()`
});
console.log('RESEVAL:', JSON.stringify(resEval, null, 2));
chrome.kill();
process.exit(0);
