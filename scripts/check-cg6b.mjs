import { spawn } from 'child_process';
import path from 'path';

const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--remote-debugging-port=9258', '--disable-gpu', '--allow-file-access-from-files', 'about:blank'
]);

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function main() {
  await sleep(1000);
  const res = await fetch('http://127.0.0.1:9258/json/version');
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
  const pageWs = new WebSocket('ws://127.0.0.1:9258/devtools/page/' + target.result.targetId);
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

  for (const t of [22.8, 24.3, 25.8, 27.1, 28.0, 29.1]) {
    await sendPage('Runtime.evaluate', { expression: `window.OPENER.seek(${t}); fit();` });
    const evalRes = await sendPage('Runtime.evaluate', {
      returnByValue: true,
      expression: `(() => {
        const groups = Array.from(document.querySelectorAll('.cap-group')).map(g => {
          const style = window.getComputedStyle(g);
          const top = g.querySelector('.cap-top');
          const hero = g.querySelector('.cap-hero');
          return {
            id: g.id,
            topText: top ? top.textContent.trim() : '',
            heroText: hero ? hero.textContent.trim() : '',
            opacity: style.opacity,
            visibility: style.visibility,
            topOpacity: top ? window.getComputedStyle(top).opacity : null,
            heroOpacity: hero ? window.getComputedStyle(hero).opacity : null,
            heroScale: hero ? window.getComputedStyle(hero).transform : null
          };
        }).filter(g => parseFloat(g.opacity) > 0.05);
        return { t: ${t}, visibleGroups: groups };
      })()`
    });
    console.log(JSON.stringify(evalRes.result.result.value, null, 2));
  }

  chrome.kill();
  process.exit(0);
}

main().catch(e => { console.error(e); chrome.kill(); process.exit(1); });
