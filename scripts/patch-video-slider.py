import re

with open('website/promo-english.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Video Player Bar CSS
video_bar_css = """
    /* Video Player Timeline Controller Bar (Always Accessible) */
    .video-player-bar {
      position: fixed;
      bottom: 22px; left: 50%;
      transform: translateX(-50%);
      width: min(1020px, 92vw);
      background: rgba(21, 21, 23, 0.90);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 16px;
      padding: 10px 18px;
      display: flex;
      align-items: center;
      gap: 14px;
      z-index: 99999;
      backdrop-filter: blur(20px);
      box-shadow: 0 16px 40px rgba(0, 0, 0, 0.8), 0 0 0 1px rgba(255, 255, 255, 0.06);
      transition: border-color 0.25s ease, background 0.25s ease;
    }
    .video-player-bar:hover {
      border-color: rgba(242, 209, 75, 0.4);
      background: rgba(24, 24, 28, 0.95);
    }
    .v-ctrl-row {
      display: flex;
      align-items: center;
      gap: 12px;
      width: 100%;
    }
    .v-btn {
      width: 36px; height: 36px;
      border-radius: 10px;
      background: rgba(255, 255, 255, 0.07);
      border: 1px solid rgba(255, 255, 255, 0.1);
      color: #ECEAE4;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.16s ease;
      flex-shrink: 0;
    }
    .v-btn:hover {
      background: rgba(242, 209, 75, 0.18);
      border-color: var(--gold);
      color: var(--gold);
      transform: scale(1.06);
    }
    .v-btn:active {
      transform: scale(0.95);
    }
    .v-time-display {
      font-family: 'IBM Plex Mono', monospace;
      font-size: 13px;
      font-weight: 600;
      color: #ECEAE4;
      letter-spacing: 0.02em;
      white-space: nowrap;
      min-width: 90px;
      user-select: none;
    }
    .v-time-sep {
      color: rgba(255, 255, 255, 0.35);
      margin: 0 2px;
    }
    .v-progress-container {
      position: relative;
      flex: 1;
      height: 24px;
      display: flex;
      align-items: center;
      cursor: pointer;
    }
    .v-progress-track {
      position: relative;
      width: 100%;
      height: 6px;
      background: rgba(255, 255, 255, 0.14);
      border-radius: 999px;
      overflow: visible;
      transition: height 0.15s ease;
    }
    .v-progress-container:hover .v-progress-track {
      height: 8px;
    }
    .v-progress-fill {
      position: absolute;
      top: 0; left: 0; bottom: 0;
      width: 0%;
      background: linear-gradient(90deg, #E5BA2B 0%, #F2D14B 100%);
      border-radius: 999px;
      box-shadow: 0 0 12px rgba(242, 209, 75, 0.5);
      pointer-events: none;
    }
    .v-progress-thumb {
      position: absolute;
      top: 50%;
      left: 0%;
      width: 15px; height: 15px;
      background: #FFFFFF;
      border: 2px solid var(--gold);
      border-radius: 50%;
      transform: translate(-50%, -50%);
      box-shadow: 0 2px 8px rgba(0,0,0,0.6);
      pointer-events: none;
      transition: transform 0.15s ease;
    }
    .v-progress-container:hover .v-progress-thumb {
      transform: translate(-50%, -50%) scale(1.25);
    }
    .v-native-slider {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      opacity: 0;
      cursor: pointer;
      margin: 0;
      z-index: 10;
    }
    .v-video-tag {
      font-family: 'IBM Plex Mono', monospace;
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.1em;
      color: rgba(242, 209, 75, 0.9);
      display: flex;
      align-items: center;
      gap: 7px;
      padding: 4px 10px;
      background: rgba(242, 209, 75, 0.08);
      border: 1px solid rgba(242, 209, 75, 0.25);
      border-radius: 999px;
      white-space: nowrap;
      flex-shrink: 0;
    }
    .v-live-dot {
      width: 6px; height: 6px;
      border-radius: 50%;
      background: var(--gold);
      box-shadow: 0 0 8px var(--gold);
      animation: vPulse 1.6s infinite ease-in-out;
    }
    @keyframes vPulse {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.4; transform: scale(0.8); }
    }
"""

# Replace old scrub controller CSS
old_scrub_css = r'/\* Scrub Controller \*/.*?#scrub::-moz-range-thumb \{ background: var\(--gold\); \}'
html = re.sub(old_scrub_css, video_bar_css, html, flags=re.DOTALL)

# 2. Video Player Bar HTML
video_bar_html = """
  <!-- Video Player Timeline Controller Bar (Always Accessible) -->
  <div class="video-player-bar" id="video-bar">
    <div class="v-ctrl-row">
      <!-- Play/Pause Button -->
      <button type="button" class="v-btn" id="v-btn-play" title="Play / Pause (Space)">
        <svg id="v-icon-play" width="16" height="16" viewBox="0 0 24 24" fill="currentColor" style="display:none;"><polygon points="5 3 19 12 5 21 5 3"></polygon></svg>
        <svg id="v-icon-pause" width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="4" width="4" height="16"></rect><rect x="14" y="4" width="4" height="16"></rect></svg>
      </button>

      <!-- Restart Button -->
      <button type="button" class="v-btn" id="v-btn-restart" title="Restart from 0:00">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M1 4v6h6"></path><path d="M3.51 15a9 9 0 1 0 2.13-9.36L1 10"></path></svg>
      </button>

      <!-- Time Readout -->
      <div class="v-time-display">
        <span id="v-time-curr">0:00</span><span class="v-time-sep">/</span><span id="v-time-total">0:37</span>
      </div>

      <!-- Scrubber Slider Track -->
      <div class="v-progress-container" id="v-progress-wrap">
        <div class="v-progress-track">
          <div class="v-progress-fill" id="v-prog-fill"></div>
          <div class="v-progress-thumb" id="v-prog-thumb"></div>
        </div>
        <input type="range" class="v-native-slider" id="v-scrub-input" min="0" max="1000" value="0" step="1">
      </div>

      <!-- Sound Mute Toggle -->
      <button type="button" class="v-btn" id="v-btn-sound" title="Toggle Sound">
        <svg id="v-icon-sound-on" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"></path></svg>
        <svg id="v-icon-sound-off" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="display:none;"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><line x1="23" y1="9" x2="17" y2="15"></line><line x1="17" y1="9" x2="23" y2="15"></line></svg>
      </button>

      <!-- Video Badge -->
      <div class="v-video-tag">
        <span class="v-live-dot"></span> PROMO VIDEO
      </div>
    </div>
  </div>
"""

old_ui_html = r'<!-- Scrub Controller -->\s+<div id="ui">.*?</div>\s+</div>'
html = re.sub(r'<!-- Scrub Controller -->\s+<div id="ui">.*?</div>', video_bar_html, html, flags=re.DOTALL)

# 3. Video Bar JavaScript
video_bar_js = """
    // Video Player Timeline Controls
    const vBtnPlay = $('#v-btn-play');
    const vIconPlay = $('#v-icon-play');
    const vIconPause = $('#v-icon-pause');
    const vBtnRestart = $('#v-btn-restart');
    const vBtnSound = $('#v-btn-sound');
    const vIconSoundOn = $('#v-icon-sound-on');
    const vIconSoundOff = $('#v-icon-sound-off');
    const vTimeCurr = $('#v-time-curr');
    const vTimeTotal = $('#v-time-total');
    const vProgFill = $('#v-prog-fill');
    const vProgThumb = $('#v-prog-thumb');
    const vScrubInput = $('#v-scrub-input');

    let isScrubbing = false;

    function formatTime(s) {
      const m = Math.floor(s / 60);
      const sec = Math.floor(s % 60);
      return `${m}:${sec < 10 ? '0' : ''}${sec}`;
    }

    if (vTimeTotal) vTimeTotal.textContent = formatTime(DURATION);

    function updateVideoBar(t) {
      const pct = Math.min(100, Math.max(0, (t / DURATION) * 100));
      if (vProgFill) vProgFill.style.width = pct + '%';
      if (vProgThumb) vProgThumb.style.left = pct + '%';
      if (vTimeCurr) vTimeCurr.textContent = formatTime(t);
      if (!isScrubbing && vScrubInput) vScrubInput.value = String((t / DURATION) * 1000);

      if (tl.paused()) {
        if (vIconPlay) vIconPlay.style.display = 'block';
        if (vIconPause) vIconPause.style.display = 'none';
      } else {
        if (vIconPlay) vIconPlay.style.display = 'none';
        if (vIconPause) vIconPause.style.display = 'block';
      }
    }

    function updateTyping(t) {
      const q = "xyzcompressor.com";
      if (t < 5.2) {
        searchInput.textContent = '';
      } else if (t >= 5.2 && t <= 6.6) {
        const p = (t - 5.2) / 1.4;
        searchInput.textContent = q.slice(0, Math.max(1, Math.floor(p * q.length)));
      } else {
        searchInput.textContent = q;
      }
    }

    function frame() {
      const t = tl.time();
      updateTyping(t);
      updateVideoBar(t);
      renderBg(t);
      requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);

    function startPlayback() {
      vo.currentTime = tl.time();
      vo.play().then(() => {
        audioToggle.classList.add('active');
        audioLabel.textContent = 'Playing';
      }).catch(e => console.log('Audio ready on click:', e));
      tl.play();
      updateVideoBar(tl.time());
    }

    const toggle = () => {
      if (tl.paused()) {
        tl.play();
        vo.currentTime = tl.time();
        vo.play().catch(()=>{});
        audioToggle.classList.add('active');
        audioLabel.textContent = 'Playing';
      } else {
        tl.pause();
        vo.pause();
        audioToggle.classList.remove('active');
        audioLabel.textContent = 'Sound Muted';
      }
      updateVideoBar(tl.time());
    };

    if (vBtnPlay) vBtnPlay.addEventListener('click', toggle);
    if (audioToggle) audioToggle.addEventListener('click', toggle);

    if (vBtnRestart) {
      vBtnRestart.addEventListener('click', () => {
        tl.time(0);
        vo.currentTime = 0;
        tl.play();
        vo.play().catch(()=>{});
        updateVideoBar(0);
      });
    }

    if (vBtnSound) {
      vBtnSound.addEventListener('click', () => {
        vo.muted = !vo.muted;
        if (vo.muted) {
          vIconSoundOn.style.display = 'none';
          vIconSoundOff.style.display = 'block';
          audioToggle.classList.remove('active');
          audioLabel.textContent = 'Sound Muted';
        } else {
          vIconSoundOn.style.display = 'block';
          vIconSoundOff.style.display = 'none';
          audioToggle.classList.add('active');
          audioLabel.textContent = 'Playing';
        }
      });
    }

    if (vScrubInput) {
      vScrubInput.addEventListener('input', () => {
        isScrubbing = true;
        const t = (parseFloat(vScrubInput.value) / 1000) * DURATION;
        tl.time(t);
        vo.currentTime = t;
        updateTyping(t);
        updateVideoBar(t);
      });
      vScrubInput.addEventListener('change', () => { isScrubbing = false; });
    }

    document.addEventListener('keydown', e => {
      if (e.code === 'Space') { e.preventDefault(); toggle(); }
      if (e.key === 'ArrowRight') {
        const nextT = Math.min(DURATION, tl.time() + 2);
        tl.time(nextT); vo.currentTime = nextT;
      }
      if (e.key === 'ArrowLeft') {
        const prevT = Math.max(0, tl.time() - 2);
        tl.time(prevT); vo.currentTime = prevT;
      }
    });

    setInterval(() => {
      if (!tl.paused() && !vo.paused) {
        const delta = Math.abs(vo.currentTime - tl.time());
        if (delta > 0.15) {
          tl.time(vo.currentTime);
        }
      }
    }, 400);

    window.OPENER = {
      tl,
      seek: (t) => {
        tl.pause(t);
        updateTyping(t);
        updateVideoBar(t);
        if (gsap.ticker.tick) gsap.ticker.tick();
        renderBg(t);
      }
    };
"""

# Replace script block from "// Render loop & Audio Sync" down to "window.OPENER = { ... }"
old_loop_pattern = r'// Render loop & Audio Sync.*?window\.OPENER = \{.*?\}\;'
html = re.sub(old_loop_pattern, video_bar_js, html, flags=re.DOTALL)

with open('website/promo-english.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('promo-english.html patched with Video Player Timeline Bar!')
