import { spawn } from 'child_process';
import fs from 'fs';
import path from 'path';
import os from 'os';

const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9263;
const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'chrome-live-cap-'));

const chrome = spawn(CHROME_PATH, [
  '--headless=new',
  `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${userDataDir}`,
  '--disable-gpu',
  '--allow-file-access-from-files',
  '--window-size=1920,1080',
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
      await sleep(250);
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
  const fileUrl = 'file:///' + path.resolve('website/promo-english.html').replace(/\\/g, '/') + '?clean=1';
  await sendPage('Page.navigate', { url: fileUrl });
  await sleep(1500);

  const snaps = [
    { t: 0.5, name: 'snap_live_cap_1_think_about.png' },
    { t: 1.3, name: 'snap_live_cap_2_last_time.png' },
    { t: 3.8, name: 'snap_live_cap_3_compress_doc.png' },
    { t: 5.8, name: 'snap_live_cap_4_googled_it.png' },
    { t: 22.8, name: 'snap_live_cap_5_everything_you_need.png' },
    { t: 24.3, name: 'snap_live_cap_6_compress.png' },
    { t: 32.0, name: 'snap_live_cap_7_nothing_uploaded.png' },
    { t: 33.2, name: 'snap_live_cap_8_never_leave.png' }
  ];

  for (const s of snaps) {
    console.log(`Capturing t=${s.t}s (${s.name})...`);
    await sendPage('Runtime.evaluate', { expression: `window.OPENER.seek(${s.t}); fit();` });
    await sleep(350);
    const shot = await sendPage('Page.captureScreenshot', { format: 'png' });
    const outPath = path.join(artifactDir, s.name);
    fs.writeFileSync(outPath, Buffer.from(shot.result.data, 'base64'));
    console.log(`Saved: ${outPath}`);
  }

  console.log('All live caption verification snapshots captured successfully!');
  chrome.kill();
  process.exit(0);
}

main().catch(err => {
  console.error(err);
  chrome.kill();
  process.exit(1);
});
