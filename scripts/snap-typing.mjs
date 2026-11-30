import { spawn } from 'child_process';
import fs from 'fs';
import path from 'path';
import os from 'os';

const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9226;
const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'chrome-bang-snap-'));

const chrome = spawn(CHROME_PATH, [
  '--headless=new',
  `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${userDataDir}`,
  '--disable-gpu',
  '--window-size=1920,1080',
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
    if (callbacks.has(msg.id)) {
      const cb = callbacks.get(msg.id);
      callbacks.delete(msg.id);
      cb(msg);
    }
  });

  function send(method, params = {}) {
    return new Promise(resolve => {
      const reqId = id++;
      callbacks.set(reqId, resolve);
      ws.send(JSON.stringify({ id: reqId, method, params }));
    });
  }

  const target = await send('Target.createTarget', { url: 'about:blank' });
  const pageWs = new WebSocket(`ws://127.0.0.1:${PORT}/devtools/page/${target.result.targetId}`);
  await new Promise(r => pageWs.addEventListener('open', r));

  const pageCallbacks = new Map();
  pageWs.addEventListener('message', evt => {
    const msg = JSON.parse(evt.data);
    if (pageCallbacks.has(msg.id)) {
      const cb = pageCallbacks.get(msg.id);
      pageCallbacks.delete(msg.id);
      cb(msg);
    }
  });

  function sendPage(method, params = {}) {
    return new Promise(resolve => {
      const reqId = id++;
      pageCallbacks.set(reqId, resolve);
      pageWs.send(JSON.stringify({ id: reqId, method, params }));
    });
  }

  await sendPage('Page.enable');
  await sendPage('Runtime.enable');
  await sendPage('Emulation.setDeviceMetricsOverride', {
    width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false
  });

  const artifactDir = 'C:/Users/desktop/.gemini/antigravity/brain/a412131a-0dfc-43cf-915c-f0be9bfbb040';

  // 1. English Google Typing (t=6.2s)
  let fileUrl = 'file:///' + path.resolve('website/promo-english.html').replace(/\\/g, '/') + '?clean=1';
  await sendPage('Page.navigate', { url: fileUrl });
  await sleep(1500);

  await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(6.2); fit();' });
  await sleep(400);
  let shot = await sendPage('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(artifactDir, 'snap_eng_google_typing.png'), Buffer.from(shot.result.data, 'base64'));

  // 2. English Dragging Payslip (t=10.5s)
  await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(10.5); fit();' });
  await sleep(400);
  shot = await sendPage('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(artifactDir, 'snap_eng_drag_payslip.png'), Buffer.from(shot.result.data, 'base64'));

  // 3. Hinglish Google Typing (t=2.4s)
  fileUrl = 'file:///' + path.resolve('website/promo-hinglish.html').replace(/\\/g, '/') + '?clean=1';
  await sendPage('Page.navigate', { url: fileUrl });
  await sleep(1500);

  await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(2.4); fit();' });
  await sleep(400);
  shot = await sendPage('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(artifactDir, 'snap_hin_google_typing.png'), Buffer.from(shot.result.data, 'base64'));

  // 4. Hinglish Dragging Aadhar (t=5.0s)
  await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(5.0); fit();' });
  await sleep(400);
  shot = await sendPage('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(artifactDir, 'snap_hin_drag_aadhar.png'), Buffer.from(shot.result.data, 'base64'));

  console.log('Extra snapshots captured successfully!');
  chrome.kill();
  process.exit(0);
}

main().catch(err => {
  console.error(err);
  chrome.kill();
  process.exit(1);
});
