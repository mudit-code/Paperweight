import { spawn } from 'child_process';
import fs from 'fs';
import path from 'path';
import os from 'os';

const CHROME_PATH = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9230;
const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'chrome-verify-typing-'));

const chrome = spawn(CHROME_PATH, [
  '--headless=new',
  `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${userDataDir}`,
  '--disable-gpu',
  '--window-size=1440,900',
  'about:blank'
]);

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function run() {
  let connected = false;
  let data = null;
  for (let i = 0; i < 20; i++) {
    await sleep(500);
    try {
      const res = await fetch(`http://127.0.0.1:${PORT}/json/version`);
      data = await res.json();
      connected = true;
      break;
    } catch(e){}
  }
  if (!connected) throw new Error('Could not connect to Chrome debugging port');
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
      callbacks.set(reqId, resolve);
      pageWs.send(JSON.stringify({ id: reqId, method, params }));
    });
  }

  await sendPage('Page.enable');
  await sendPage('Runtime.enable');
  await sendPage('Emulation.setDeviceMetricsOverride', {
    width: 1440, height: 900, deviceScaleFactor: 1, mobile: false
  });

  console.log('Navigating to http://localhost:3000/ ...');
  await sendPage('Page.navigate', { url: 'http://localhost:3000/' });
  await sleep(1000);

  const artifactDir = 'C:/Users/desktop/.gemini/antigravity/brain/ba4d3455-f100-424f-acee-8379f808d6c8';

  // 1. Initial State (t ≈ 1.2s, after "PDF compression" has typed)
  await sleep(1000);
  const eval1 = await sendPage('Runtime.evaluate', {
    expression: `(() => {
      const eyebrow = document.querySelector('.hero-copy .eyebrow');
      const pills = document.querySelectorAll('.subtext-pill');
      const typingText = document.getElementById('hero-typing-text');
      const headerBox = document.querySelector('.hero-card-header')?.getBoundingClientRect();
      const cardBox = document.querySelector('.hero-widget-wrap')?.getBoundingClientRect();
      const insideHeaders = document.querySelectorAll('.hero-widget-wrap .spc-header');

      const headerCenter = headerBox ? (headerBox.left + headerBox.width / 2) : 0;
      const cardCenter = cardBox ? (cardBox.left + cardBox.width / 2) : 0;

      return {
        eyebrowText: eyebrow ? eyebrow.textContent.trim() : null,
        pillsCount: pills.length,
        typingText: typingText ? typingText.textContent : null,
        insideHeadersCount: insideHeaders.length,
        headerCenter,
        cardCenter,
        centerDelta: Math.abs(headerCenter - cardCenter)
      };
    })()`,
    returnByValue: true
  });
  console.log('Initial State Check:', JSON.stringify(eval1.result.value, null, 2));

  let shot1 = await sendPage('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(artifactDir, 'hero_typing_state_1.png'), Buffer.from(shot1.result.data, 'base64'));

  // 2. Wait for backspace & next typing (~4.5s into cycle)
  console.log('Waiting for backspacing and transition to card 2 (Scan to PDF)...');
  await sleep(3500);

  const eval2 = await sendPage('Runtime.evaluate', {
    expression: `(() => {
      const typingText = document.getElementById('hero-typing-text');
      const activeCard = document.querySelector('.hero-widget-wrap .service-preview-card.active');
      return {
        typingText: typingText ? typingText.textContent : null,
        activeCard: activeCard ? activeCard.getAttribute('data-card') : null
      };
    })()`,
    returnByValue: true
  });
  console.log('Mid-transition State Check:', JSON.stringify(eval2.result.value, null, 2));

  let shot2 = await sendPage('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(artifactDir, 'hero_typing_state_2.png'), Buffer.from(shot2.result.data, 'base64'));

  // 3. Wait for card 2 to fully settle
  await sleep(1500);
  const eval3 = await sendPage('Runtime.evaluate', {
    expression: `(() => {
      const typingText = document.getElementById('hero-typing-text');
      const activeCard = document.querySelector('.hero-widget-wrap .service-preview-card.active');
      return {
        typingText: typingText ? typingText.textContent : null,
        activeCard: activeCard ? activeCard.getAttribute('data-card') : null
      };
    })()`,
    returnByValue: true
  });
  console.log('Card 2 Settle Check:', JSON.stringify(eval3.result.value, null, 2));

  let shot3 = await sendPage('Page.captureScreenshot', { format: 'png' });
  fs.writeFileSync(path.join(artifactDir, 'hero_typing_state_3.png'), Buffer.from(shot3.result.data, 'base64'));

  console.log('Console Errors:', consoleErrors);

  chrome.kill();
  try { fs.rmSync(userDataDir, { recursive: true, force: true }); } catch(e){}
  process.exit(0);
}

run().catch(err => {
  console.error(err);
  chrome.kill();
  process.exit(1);
});
