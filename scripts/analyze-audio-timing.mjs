import { spawn } from 'child_process';
import path from 'path';

const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--remote-debugging-port=9250', '--disable-gpu', 'about:blank'
]);

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function main() {
  await sleep(1000);
  const res = await fetch('http://127.0.0.1:9250/json/version');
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
  const pageWs = new WebSocket('ws://127.0.0.1:9250/devtools/page/' + target.result.targetId);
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

  // Decode audio buffer and find peaks / energy between 20s and 32s
  const evalRes = await sendPage('Runtime.evaluate', {
    awaitPromise: true,
    returnByValue: true,
    expression: `(async () => {
      const resp = await fetch('promo-eng.mp3');
      const arrayBuffer = await resp.arrayBuffer();
      const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      const audioBuffer = await audioCtx.decodeAudioData(arrayBuffer);

      const sampleRate = audioBuffer.sampleRate;
      const channelData = audioBuffer.getChannelData(0);

      // Window energy in 50ms chunks (0.05s)
      const windowSize = Math.floor(sampleRate * 0.05);
      const startSec = 20.0;
      const endSec = 33.0;
      const startSample = Math.floor(startSec * sampleRate);
      const endSample = Math.floor(endSec * sampleRate);

      const energies = [];
      for (let i = startSample; i < endSample; i += windowSize) {
        let sum = 0;
        for (let j = 0; j < windowSize && (i + j) < channelData.length; j++) {
          sum += Math.abs(channelData[i + j]);
        }
        const rms = sum / windowSize;
        const time = (i / sampleRate).toFixed(2);
        energies.push({ time: parseFloat(time), rms: parseFloat(rms.toFixed(4)) });
      }

      // Find bursts of speech (rms > 0.04)
      const speechBursts = [];
      let inBurst = false;
      let burstStart = 0;
      for (const e of energies) {
        if (e.rms > 0.035 && !inBurst) {
          inBurst = true;
          burstStart = e.time;
        } else if (e.rms <= 0.025 && inBurst) {
          inBurst = false;
          if (e.time - burstStart >= 0.15) {
            speechBursts.push({ start: burstStart, end: e.time, dur: parseFloat((e.time - burstStart).toFixed(2)) });
          }
        }
      }

      return { totalDuration: audioBuffer.duration, speechBursts, energies: energies.filter(e => e.rms > 0.03) };
    })()`
  });

  console.log('AUDIO TIMING BURSTS (20s - 33s):', JSON.stringify(evalRes.result.result.value, null, 2));
  chrome.kill();
  process.exit(0);
}

main().catch(e => { console.error(e); chrome.kill(); process.exit(1); });
