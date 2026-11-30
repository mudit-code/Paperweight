import { spawn } from 'child_process';
import path from 'path';

const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--remote-debugging-port=9253', '--disable-gpu', '--allow-file-access-from-files', 'about:blank'
]);

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function main() {
  await sleep(1000);
  const res = await fetch('http://127.0.0.1:9253/json/version');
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
  const pageWs = new WebSocket('ws://127.0.0.1:9253/devtools/page/' + target.result.targetId);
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
  const fileUrl = 'file:///' + path.resolve('website/promo-english.html').replace(/\\/g, '/');
  await sendPage('Page.navigate', { url: fileUrl });
  await sleep(1500);

  const evalRes = await sendPage('Runtime.evaluate', {
    awaitPromise: true,
    returnByValue: true,
    expression: `(async () => {
      const resp = await fetch('promo-eng.mp3');
      const ab = await resp.arrayBuffer();
      const ctx = new AudioContext();
      const buf = await ctx.decodeAudioData(ab);
      const data = buf.getChannelData(0);
      const sr = buf.sampleRate;

      // Scan between 22s and 30s in 100ms steps
      const step = Math.floor(sr * 0.1);
      const rows = [];
      for (let t = 21.0; t <= 31.0; t += 0.1) {
        const idx = Math.floor(t * sr);
        let sum = 0;
        for (let k = 0; k < step; k++) sum += Math.abs(data[idx + k] || 0);
        const amp = sum / step;
        const bar = '#'.repeat(Math.min(50, Math.floor(amp * 120)));
        rows.push({ t: t.toFixed(1), amp: amp.toFixed(3), bar });
      }
      return rows;
    })()`
  });

  console.log('TIMING PROFILE 21s - 31s:');
  for (const r of evalRes.result.result.value) {
    console.log(`${r.t}s | ${r.amp} | ${r.bar}`);
  }

  chrome.kill();
  process.exit(0);
}

main().catch(e => { console.error(e); chrome.kill(); process.exit(1); });
