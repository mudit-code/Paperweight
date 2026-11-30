import { spawn } from 'child_process';
import fs from 'fs';
import path from 'path';
import os from 'os';

const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9227;
const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'chrome-bang-measure-'));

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

  const fileUrl = 'file:///' + path.resolve('website/promo-english.html').replace(/\\/g, '/') + '?clean=1';
  await sendPage('Page.navigate', { url: fileUrl });
  await sleep(1500);

  // Measure at t=5.5s (Google active)
  await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(5.5); fit();' });
  await sleep(200);
  let evalRes = await sendPage('Runtime.evaluate', {
    returnByValue: true,
    expression: `(() => {
      const stage = document.getElementById('stage').getBoundingClientRect();
      const sb = document.getElementById('google-search-bar').getBoundingClientRect();
      const hit = document.getElementById('search-first-hit').getBoundingClientRect();
      return {
        stage: { x: stage.x, y: stage.y, w: stage.width, h: stage.height },
        searchBar: { x: sb.x - stage.x, y: sb.y - stage.y, cx: sb.x - stage.x + sb.width/2, cy: sb.y - stage.y + sb.height/2 },
        firstHit: { x: hit.x - stage.x, y: hit.y - stage.y, cx: hit.x - stage.x + hit.width/2, cy: hit.y - stage.y + hit.height/2 }
      };
    })()`
  });
  console.log('MEASURE GOOGLE:', JSON.stringify(evalRes.result?.result?.value || evalRes, null, 2));

  // Measure at t=9.5s (Browser portal active)
  await sendPage('Runtime.evaluate', { expression: 'window.OPENER.seek(9.5); fit();' });
  await sleep(200);
  evalRes = await sendPage('Runtime.evaluate', {
    returnByValue: true,
    expression: `(() => {
      const stage = document.getElementById('stage').getBoundingClientRect();
      const dz = document.getElementById('web-dropzone').getBoundingClientRect();
      const doc = document.getElementById('draggable-file-card').getBoundingClientRect();
      return {
        dropzone: { x: dz.x - stage.x, y: dz.y - stage.y, cx: dz.x - stage.x + dz.width/2, cy: dz.y - stage.y + dz.height/2 },
        docCard: { x: doc.x - stage.x, y: doc.y - stage.y, cx: doc.x - stage.x + doc.width/2, cy: doc.y - stage.y + doc.height/2 }
      };
    })()`
  });
  console.log('MEASURE BROWSER:', JSON.stringify(evalRes.result?.result?.value || evalRes, null, 2));

  chrome.kill();
  process.exit(0);
}

main().catch(e => {
  console.error(e);
  chrome.kill();
  process.exit(1);
});
