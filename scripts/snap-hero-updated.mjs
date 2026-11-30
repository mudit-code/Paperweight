import { spawn } from 'child_process';
import fs from 'fs';
import path from 'path';
import os from 'os';

const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9260;
const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'chrome-snap-hero-'));

const chrome = spawn(CHROME_PATH, [
  '--headless=new',
  `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${userDataDir}`,
  '--disable-gpu',
  '--allow-file-access-from-files',
  '--window-size=1440,900',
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
  const consoleErrors = [];

  pageWs.addEventListener('message', evt => {
    const msg = JSON.parse(evt.data);
    if (msg.method === 'Runtime.consoleAPICalled' && msg.params.type === 'error') {
      consoleErrors.push(msg.params.args.map(a => a.value || a.description).join(' '));
    }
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
    width: 1440, height: 900, deviceScaleFactor: 1, mobile: false
  });

  console.log('Navigating to http://localhost:3001/ ...');
  await sendPage('Page.navigate', { url: 'http://localhost:3001/' });
  await sleep(1500);

  const artifactDir = 'C:/Users/desktop/.gemini/antigravity/brain/ba4d3455-f100-424f-acee-8379f808d6c8';

  const check1 = await sendPage('Runtime.evaluate', {
    expression: `(() => {
      const hl = document.querySelector('.highlight-box');
      const hlStyle = hl ? window.getComputedStyle(hl) : null;
      const heading = document.querySelector('.hero-card-heading');
      const headingStyle = heading ? window.getComputedStyle(heading) : null;
      const title = document.querySelector('.hero-title');
      const titleStyle = title ? window.getComputedStyle(title) : null;
      const typing = document.getElementById('hero-typing-text');
      const eyebrow = document.querySelector('.hero-copy .eyebrow');

      return {
        eyebrow: eyebrow ? eyebrow.textContent.trim() : null,
        highlightBoxBg: hlStyle ? hlStyle.backgroundColor : null,
        highlightBoxColor: hlStyle ? hlStyle.color : null,
        heroTitleSize: titleStyle ? titleStyle.fontSize : null,
        heroCardHeadingSize: headingStyle ? headingStyle.fontSize : null,
        typingText: typing ? typing.textContent : null
      };
    })()`,
    returnByValue: true
  });

  console.log('DOM & Computed Style Check:', JSON.stringify(check1.result.value, null, 2));

  // Wait 4.2s (trigger backspacing)
  await sleep(4200);
  let shotBack = await sendPage('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(artifactDir, 'snap_hero_backspacing.png'), Buffer.from(shotBack.result.data, 'base64'));

  // Wait 1.8s (card 2 "Scan to PDF" typed)
  await sleep(1800);
  let shotCard2 = await sendPage('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(artifactDir, 'snap_hero_card2_scan.png'), Buffer.from(shotCard2.result.data, 'base64'));

  console.log('Saved backspacing and card2 screenshots!');
  console.log('Console Errors:', consoleErrors);

  chrome.kill();
  try { fs.rmSync(userDataDir, { recursive: true, force: true }); } catch (e) {}
  process.exit(0);
}

main().catch(err => {
  console.error(err);
  chrome.kill();
  process.exit(1);
});
