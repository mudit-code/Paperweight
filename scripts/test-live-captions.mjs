import { spawn } from 'child_process';
import path from 'path';

const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--remote-debugging-port=9259', '--disable-gpu', '--allow-file-access-from-files', 'about:blank'
]);

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function main() {
  await sleep(1000);
  const res = await fetch('http://127.0.0.1:9259/json/version');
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
  const pageWs = new WebSocket('ws://127.0.0.1:9259/devtools/page/' + target.result.targetId);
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

  const testTimes = [
    { t: 0.5, desc: 'cg-1a line 1 only' },
    { t: 1.2, desc: 'cg-1a lines 1 and 2' },
    { t: 2.6, desc: 'cg-1b line 1 only' },
    { t: 3.1, desc: 'cg-1b lines 1 and 2' },
    { t: 3.8, desc: 'cg-1b lines 1, 2 and 3' },
    { t: 5.0, desc: 'cg-2a line 1 only' },
    { t: 5.8, desc: 'cg-2a lines 1 and 2' },
    { t: 31.0, desc: 'cg-6g line 1' },
    { t: 31.5, desc: 'cg-6g lines 1 and 2' },
    { t: 32.0, desc: 'cg-6g lines 1, 2 and 3' },
    { t: 32.5, desc: 'cg-6h line 1' },
    { t: 33.0, desc: 'cg-6h lines 1 and 2' }
  ];

  for (const item of testTimes) {
    await sendPage('Runtime.evaluate', { expression: `window.OPENER.seek(${item.t}); fit();` });
    const evalRes = await sendPage('Runtime.evaluate', {
      returnByValue: true,
      expression: `(() => {
        const visibleLines = [];
        document.querySelectorAll('.cap-group').forEach(g => {
          const gStyle = window.getComputedStyle(g);
          if (parseFloat(gStyle.opacity) > 0.05 && gStyle.visibility !== 'hidden') {
            ['.cap-top', '.cap-hero', '.cap-bottom'].forEach(sel => {
              const el = g.querySelector(sel);
              if (el) {
                const style = window.getComputedStyle(el);
                if (parseFloat(style.opacity) > 0.1 && style.visibility !== 'hidden') {
                  visibleLines.push({
                    group: g.id,
                    selector: sel,
                    text: el.textContent.trim(),
                    fontSize: style.fontSize,
                    opacity: style.opacity
                  });
                }
              }
            });
          }
        });
        return visibleLines;
      })()`
    });
    console.log(`\n--- t=${item.t}s (${item.desc}) ---`);
    const val = evalRes.result?.result?.value || evalRes.result?.value;
    console.log(JSON.stringify(val, null, 2));
  }

  chrome.kill();
  process.exit(0);
}

main().catch(err => {
  console.error(err);
  chrome.kill();
  process.exit(1);
});
