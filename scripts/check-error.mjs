import { spawn } from 'child_process';
import path from 'path';

const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9233;
const chrome = spawn(CHROME_PATH, [
  '--headless=new',
  `--remote-debugging-port=${PORT}`,
  '--disable-gpu',
  'about:blank'
]);

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function main() {
  await sleep(1200);
  const res = await fetch(`http://127.0.0.1:${PORT}/json/version`);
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
  const pageWs = new WebSocket(`ws://127.0.0.1:${PORT}/devtools/page/${target.result.targetId}`);
  await new Promise(r => pageWs.addEventListener('open', r));

  pageWs.addEventListener('message', evt => {
    const msg = JSON.parse(evt.data);
    if (msg.method === 'Runtime.exceptionThrown') {
      console.error('JS EXCEPTION:', JSON.stringify(msg.params.exceptionDetails, null, 2));
    }
    if (msg.method === 'Runtime.consoleAPICalled') {
      console.log('CONSOLE:', msg.params.args.map(a => a.value).join(' '));
    }
  });

  function sendPage(method, params = {}) {
    return new Promise(r => { const reqId = id++; callbacks.set(reqId, r); pageWs.send(JSON.stringify({ id: reqId, method, params })); });
  }

  await sendPage('Page.enable');
  await sendPage('Runtime.enable');
  const fileUrl = 'file:///' + path.resolve('website/promo-english.html').replace(/\\/g, '/') + '?clean=1';
  await sendPage('Page.navigate', { url: fileUrl });
  await sleep(2000);
  chrome.kill();
  process.exit(0);
}

main().catch(err => { console.error(err); chrome.kill(); process.exit(1); });
