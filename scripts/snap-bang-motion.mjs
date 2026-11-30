import { spawn } from 'child_process';
import http from 'http';
import fs from 'fs';
import path from 'path';
import os from 'os';

const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9222;
const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'chrome-bang-v3-'));

const chrome = spawn(CHROME_PATH, [
  '--headless=new',
  `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${userDataDir}`,
  '--disable-gpu',
  '--window-size=1920,1080',
  'about:blank'
]);

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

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

  // Create target page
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
    width: 1920,
    height: 1080,
    deviceScaleFactor: 1,
    mobile: false
  });

  const artifactDir = 'C:/Users/desktop/.gemini/antigravity/brain/a412131a-0dfc-43cf-915c-f0be9bfbb040';

  // 1. SNAPSHOT HINGLISH PROMO
  console.log('--- Capturing Hinglish Promo ---');
  let fileUrl = 'file:///' + path.resolve('website/promo-hinglish.html').replace(/\\/g, '/') + '?clean=1';
  await sendPage('Page.navigate', { url: fileUrl });
  await sleep(1500);

  const hinTimes = [
    { t: 2.5, name: 'snap_hin_act1_upload.png' },
    { t: 11.0, name: 'snap_hin_act2_dread.png' },
    { t: 19.5, name: 'snap_hin_act3_lock.png' },
    { t: 25.5, name: 'snap_hin_act4_scanner.png' },
    { t: 29.5, name: 'snap_hin_act4_compressor.png' },
    { t: 33.5, name: 'snap_hin_act4_converter.png' },
    { t: 38.5, name: 'snap_hin_act5_brand.png' }
  ];

  for (const item of hinTimes) {
    console.log(`Hinglish seek t=${item.t}s...`);
    await sendPage('Runtime.evaluate', {
      expression: `window.OPENER.seek(${item.t}); fit();`
    });
    await sleep(400);
    const shot = await sendPage('Page.captureScreenshot', { format: 'png' });
    const outPath = path.join(artifactDir, item.name);
    fs.writeFileSync(outPath, Buffer.from(shot.result.data, 'base64'));
    console.log(`Saved: ${outPath}`);
  }

  // 2. SNAPSHOT ENGLISH PROMO
  console.log('--- Capturing English Promo ---');
  fileUrl = 'file:///' + path.resolve('website/promo-english.html').replace(/\\/g, '/') + '?clean=1';
  await sendPage('Page.navigate', { url: fileUrl });
  await sleep(1500);

  const engTimes = [
    { t: 3.5, name: 'snap_eng_act1_upload.png' },
    { t: 12.0, name: 'snap_eng_act2_dread.png' },
    { t: 20.0, name: 'snap_eng_act3_lock.png' },
    { t: 28.5, name: 'snap_eng_act4_compressor.png' },
    { t: 35.5, name: 'snap_eng_act5_brand.png' }
  ];

  for (const item of engTimes) {
    console.log(`English seek t=${item.t}s...`);
    await sendPage('Runtime.evaluate', {
      expression: `window.OPENER.seek(${item.t}); fit();`
    });
    await sleep(400);
    const shot = await sendPage('Page.captureScreenshot', { format: 'png' });
    const outPath = path.join(artifactDir, item.name);
    fs.writeFileSync(outPath, Buffer.from(shot.result.data, 'base64'));
    console.log(`Saved: ${outPath}`);
  }

  chrome.kill();
  process.exit(0);
}

main().catch(err => {
  console.error(err);
  chrome.kill();
  process.exit(1);
});
