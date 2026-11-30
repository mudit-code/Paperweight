import re

with open('website/promo-english.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Build the complete updated script block
timeline_code = """
    // ==========================================
    // DETERMINISTIC GSAP TIMELINE ENGINE (BANG MOTION V3.0)
    // Synchronized to Jon's English Voiceover (37.66s)
    // Dynamic Reel Captions (● Setup -> HERO PUNCH -> Resolving line)
    // ==========================================
    const DURATION = 37.66;
    const tl = gsap.timeline({ paused: true });

    const world = $('#world');
    const heroStage = $('#hero-stage');
    const glow = $('#glow');
    const vault = $('#vault');
    const mouse = $('#virtual-mouse');
    const searchBar = $('#google-search-bar');
    const searchInput = $('#search-input-text');
    const searchDropdown = $('#search-results-menu');
    const dropzone = $('#web-dropzone');
    const uploadBarFill = $('#upload-bar-fill');
    const uploadPct = $('#upload-percentage');

    // 1. Initial State Resets
    tl.set(world, { z: 0, rotateX: 0, rotateY: 0, transformOrigin: 'center center' });
    tl.set(heroStage, { autoAlpha: 0, y: 140, rotateX: 12, rotateY: -4, z: -60 });
    
    // Reel Captions Reset
    tl.set('.cap-group', { autoAlpha: 0, y: 22, scale: 0.90 });
    tl.set('.cap-top', { autoAlpha: 0, y: -10 });
    tl.set('.cap-hero', { autoAlpha: 0, scale: 0.82 });
    tl.set('.cap-bottom', { autoAlpha: 0, y: 10 });

    // 3D Layers Reset
    tl.set('#layer-dilemma', { autoAlpha: 0 });
    tl.set('#layer-google', { autoAlpha: 0 });
    tl.set('#layer-browser', { autoAlpha: 0 });
    tl.set('#layer-shield', { autoAlpha: 0 });
    tl.set('#layer-compressor', { autoAlpha: 0 });
    tl.set('#layer-converter', { autoAlpha: 0 });
    tl.set('#layer-scanner', { autoAlpha: 0 });
    tl.set('#brand-climax', { autoAlpha: 0 });

    tl.set(mouse, { x: 964, y: 920, autoAlpha: 0 });
    tl.set('#drag-doc-stack', { x: 0, y: 0, autoAlpha: 1 });
    tl.set('#doc-payslip', { autoAlpha: 0, x: 0, y: -20, rotate: -4, scale: 1 });
    tl.set('#doc-contract', { autoAlpha: 0, x: 20, y: 0, rotate: 2, scale: 0.98 });
    tl.set('#doc-personal', { autoAlpha: 0, x: 40, y: 20, rotate: 6, scale: 0.96 });
    tl.set(searchInput, { textContent: '' });

    // Helper: Kinetic Reel Caption Animator (● Setup -> HERO PUNCH -> Resolving line)
    function enterCaption(id, tTop, tHero, tBottom = null) {
      tl.set(id, { autoAlpha: 1, y: 0, scale: 1 }, tTop);
      tl.to(`${id} .cap-top`, { autoAlpha: 1, y: 0, duration: 0.35, ease: 'power2.out' }, tTop);
      tl.fromTo(`${id} .cap-hero`, 
        { autoAlpha: 0, scale: 0.80 },
        { autoAlpha: 1, scale: 1.0, duration: 0.45, ease: 'back.out(2)' }, 
        tHero
      );
      if (tBottom !== null) {
        tl.fromTo(`${id} .cap-bottom`,
          { autoAlpha: 0, y: 12 },
          { autoAlpha: 1, y: 0, duration: 0.35, ease: 'power2.out' },
          tBottom
        );
      }
    }
    function exitCaption(id, tOut) {
      tl.to(id, { autoAlpha: 0, y: -18, scale: 0.94, duration: 0.25, ease: 'power2.in' }, tOut);
    }

    // ==========================================
    // SCENE 1: THE DILEMMA (0.0s - 4.8s)
    // VO: "Think about the last time you needed to compress a file or convert a document."
    // ==========================================
    enterCaption('#cg-1a', 0.3, 0.9);
    exitCaption('#cg-1a', 2.3);

    enterCaption('#cg-1b', 2.4, 2.9, 3.6);
    exitCaption('#cg-1b', 4.6);

    tl.set('#act-tag', { textContent: 'ACT 01 // STUCK FILES · FRICTION' }, 0.3);
    tl.set('#v-title', { textContent: 'DESKTOP_WORKSPACE // UNRESOLVED TASKS' }, 0.3);
    tl.set('#v-status', { textContent: 'LOCAL STORAGE' }, 0.3);

    // Hero stage lands with 3D tilt
    tl.to(heroStage, { autoAlpha: 1, y: 0, rotateX: 6, rotateY: -3, z: 0, duration: 1.2, ease: 'power3.out' }, 0.4);
    tl.to('#layer-dilemma', { autoAlpha: 1, duration: 0.6 }, 0.5);

    tl.fromTo('#card-dilemma-1', 
      { x: -60, autoAlpha: 0 }, 
      { x: 0, autoAlpha: 1, duration: 0.8, ease: 'power3.out' }, 
      0.7
    );
    tl.fromTo('#card-dilemma-2', 
      { x: 60, autoAlpha: 0 }, 
      { x: 0, autoAlpha: 1, duration: 0.8, ease: 'power3.out' }, 
      2.6
    );

    // ==========================================
    // SCENE 2: "YOU JUST GOOGLED IT..." (4.8s - 8.8s)
    // VO: "You just Googled it, picked the first site, uploaded your stuff."
    // ==========================================
    enterCaption('#cg-2a', 4.8, 5.4);
    exitCaption('#cg-2a', 6.5);

    enterCaption('#cg-2b', 6.6, 7.0);
    exitCaption('#cg-2b', 7.6);

    enterCaption('#cg-2c', 7.7, 8.1);
    exitCaption('#cg-2c', 8.7);

    tl.set('#act-tag', { textContent: 'ACT 02 // "YOU JUST GOOGLED IT"' }, 4.8);
    tl.set('#v-title', { textContent: 'GOOGLE_SEARCH // "free pdf compressor"' }, 4.8);
    tl.set('#v-status', { textContent: 'WEB WORKFLOW' }, 4.8);

    // Smooth transition from Dilemma to Google Search
    tl.to('#layer-dilemma', { autoAlpha: 0, y: 50, duration: 0.4, ease: 'power2.in' }, 4.6);
    tl.fromTo('#layer-google', 
      { autoAlpha: 0, y: 40 },
      { autoAlpha: 1, y: 0, duration: 0.6, ease: 'power3.out' }, 
      4.8
    );

    // Mouse cursor moves to search bar center
    tl.to(mouse, { autoAlpha: 1, x: 964, y: 705, duration: 0.6, ease: 'power2.out' }, 4.8);
    tl.to(searchBar, { className: 'search-bar-wrap active', duration: 0.1 }, 5.4);

    // Autocomplete dropdown pops down as VO says "picked the first site"
    tl.to(searchDropdown, { autoAlpha: 1, y: 0, duration: 0.35, ease: 'back.out(1.5)' }, 6.8);

    // Mouse moves down to first hit and clicks
    tl.to(mouse, { x: 964, y: 800, duration: 0.35, ease: 'power2.inOut' }, 7.0);
    tl.to('#search-first-hit', { scale: 0.97, duration: 0.1, yoyo: true, repeat: 1 }, 7.35);

    // ==========================================
    // SCENE 3: SENSITIVE PERSONAL FILES (8.8s - 13.0s)
    // VO: "Maybe it was a pay slip, a contract, something personal..."
    // ==========================================
    enterCaption('#cg-3a', 8.8, 9.3);
    exitCaption('#cg-3a', 10.2);

    enterCaption('#cg-3b', 10.3, 10.7);
    exitCaption('#cg-3b', 11.5);

    enterCaption('#cg-3c', 11.6, 12.0);
    exitCaption('#cg-3c', 12.9);

    tl.set('#act-tag', { textContent: 'ACT 03 // SENSITIVE DATA DETECTED' }, 8.8);
    tl.set('#v-title', { textContent: 'XYZCOMPRESSOR.COM // UPLOAD PORTAL' }, 8.8);
    tl.set('#v-status', { textContent: 'REMOTE HOST' }, 8.8);

    // Google dissolves into Web Browser dropzone
    tl.to('#layer-google', { autoAlpha: 0, duration: 0.3 }, 8.6);
    tl.to('#layer-browser', { autoAlpha: 1, duration: 0.5 }, 8.8);

    // 3 Sensitive document cards fan out in 3D
    tl.to('#doc-payslip', { autoAlpha: 1, duration: 0.5, ease: 'power3.out' }, 9.0);
    tl.to('#doc-contract', { autoAlpha: 1, duration: 0.5, ease: 'power3.out' }, 10.4);
    tl.to('#doc-personal', { autoAlpha: 1, duration: 0.5, ease: 'power3.out' }, 11.7);

    // Mouse gathers the 3 cards into a tight stack
    tl.to(mouse, { autoAlpha: 1, x: 1600, y: 540, duration: 0.5, ease: 'power2.out' }, 12.0);
    tl.to(['#doc-payslip', '#doc-contract', '#doc-personal'], {
      x: 0, y: 0, rotate: 0, scale: 1, duration: 0.4, ease: 'power2.inOut'
    }, 12.5);

    // ==========================================
    // SCENE 4: HANDED OVER TO UNKNOWN SERVER (13.0s - 18.2s)
    // VO: "and you just handed it over to a website you'd never even heard of before."
    // ==========================================
    enterCaption('#cg-4a', 13.0, 13.6);
    exitCaption('#cg-4a', 14.9);

    enterCaption('#cg-4b', 15.0, 15.6, 16.5);
    exitCaption('#cg-4b', 18.0);

    // Drag file stack in perfect synchrony into web dropzone center
    tl.to(mouse, { x: 960, y: 590, duration: 1.4, ease: 'power2.inOut' }, 13.0);
    tl.to('#drag-doc-stack', { x: -640, y: 50, duration: 1.4, ease: 'power2.inOut' }, 13.0);

    // Dropzone reacts as files approach
    tl.to(dropzone, { className: 'dropzone-box drag-over', duration: 0.3 }, 13.8);

    // Files drop into dropzone with suction scale
    tl.to('#drag-doc-stack', { scale: 0.3, autoAlpha: 0, duration: 0.3 }, 14.4);
    tl.to(mouse, { autoAlpha: 0, duration: 0.3 }, 14.4);
    tl.to(dropzone, { className: 'dropzone-box danger-upload', duration: 0.3 }, 14.5);

    // Upload progress bar fills to 100%
    tl.to('#drop-cloud-icon', { autoAlpha: 0, duration: 0.2 }, 14.6);
    tl.to('#drop-text-main', { textContent: 'UPLOADING TO THIRD-PARTY CLOUD...', style: 'color: var(--red)', duration: 0.2 }, 14.6);
    tl.to('#drop-text-sub', { textContent: 'Destination: unverified storage cache', duration: 0.2 }, 14.6);
    tl.to('#upload-progress-box', { autoAlpha: 1, duration: 0.3 }, 14.7);

    tl.to(uploadBarFill, { width: '100%', duration: 2.2, ease: 'power1.inOut' }, 14.8);
    const upObj = { val: 0 };
    tl.to(upObj, {
      val: 100,
      duration: 2.2,
      ease: 'power1.inOut',
      onUpdate: () => { uploadPct.textContent = Math.floor(upObj.val) + '%'; }
    }, 14.8);

    // Red offshore server telemetry flaring
    tl.to('#server-telemetry', { autoAlpha: 1, y: 0, duration: 0.5 }, 15.4);
    tl.set('#status-dot', { className: 'live-dot warn' }, 15.4);
    tl.set('#act-tag', { textContent: 'EXPOSURE: UNVERIFIED STORAGE' }, 15.4);
    tl.set(vault, { className: 'doc-vault warn-mode' }, 15.4);
    tl.to(glow, { opacity: 0.9, duration: 0.4, yoyo: true, repeat: 2 }, 16.5);

    // ==========================================
    // SCENE 5: THE PIVOT — HARDWARE VAULT LOCKS (18.2s - 23.0s)
    // VO: "What if you never had to do that again?"
    // ==========================================
    enterCaption('#cg-5a', 18.2, 18.8);
    exitCaption('#cg-5a', 20.1);

    enterCaption('#cg-5b', 20.2, 20.8);
    exitCaption('#cg-5b', 22.8);

    // Dread vanishes
    tl.to('#layer-browser', { autoAlpha: 0, duration: 0.3 }, 18.3);
    tl.to('#layer-shield', { autoAlpha: 1, duration: 0.5 }, 18.5);

    tl.set('#status-dot', { className: 'live-dot' }, 18.5);
    tl.set('#act-tag', { textContent: '100% PRIVATE HARDWARE VAULT' }, 18.5);
    tl.set(vault, { className: 'doc-vault' }, 18.5);
    tl.set('#v-title', { textContent: 'AIRPLANE_MODE_READY · ZERO NETWORK' }, 18.5);
    tl.set('#v-status', { textContent: '100% ON-DEVICE', style: 'color: var(--gold)' }, 18.5);

    // Heavy vault slam & Golden Lock Shield burst
    tl.fromTo('#lock-shield-elem',
      { scale: 0.2, rotate: -25, autoAlpha: 0 },
      { scale: 1, rotate: 0, autoAlpha: 1, duration: 0.9, ease: 'back.out(2)' },
      18.7
    );
    tl.to(heroStage, { rotateX: 0, rotateY: 0, scale: 1.05, duration: 1.0, ease: 'power3.out' }, 18.6);

    // ==========================================
    // SCENE 6: UNIFIED LOCAL FEATURE SUITE (23.0s - 34.0s)
    // VO: "compress, convert, merge, resize, even scan to PDF, happening right on your device..."
    // ==========================================
    enterCaption('#cg-6a', 23.0, 23.6);
    exitCaption('#cg-6a', 25.2);

    enterCaption('#cg-6b', 25.4, 25.8);
    exitCaption('#cg-6b', 27.0);

    enterCaption('#cg-6c', 27.2, 27.6);
    exitCaption('#cg-6c', 29.0);

    enterCaption('#cg-6d', 29.2, 29.6, 30.2);
    exitCaption('#cg-6d', 31.4);

    enterCaption('#cg-6e', 31.6, 32.1, 32.8);
    exitCaption('#cg-6e', 33.8);

    // 6A: COMPRESSOR (23.0s - 25.4s) - "compress..."
    tl.to('#layer-shield', { autoAlpha: 0, duration: 0.3 }, 22.8);
    tl.to('#layer-compressor', { autoAlpha: 1, duration: 0.5 }, 23.0);
    tl.set('#act-tag', { textContent: 'FEATURE 01 // CALIBRATED COMPRESSOR' }, 23.0);
    tl.set('#v-title', { textContent: 'ANNUAL_AUDIT_REPORT.PDF · 14.2 MB' }, 23.0);

    tl.to(heroStage, { rotateX: 4, rotateY: -6, scale: 1.05, duration: 1.0, ease: 'power2.inOut' }, 23.0);
    tl.fromTo('#slider-fill', { width: '100%' }, { width: '35%', duration: 1.8, ease: 'power2.inOut' }, 23.2);
    tl.fromTo('#slider-thumb', { left: '100%' }, { left: '35%', duration: 1.8, ease: 'power2.inOut' }, 23.2);

    const compNum = { size: 14.2 };
    tl.to(compNum, {
      size: 0.84,
      duration: 1.8,
      ease: 'power2.inOut',
      onUpdate: () => {
        const el = $('#compress-size');
        if (el) el.textContent = compNum.size < 1 ? (compNum.size * 1024).toFixed(0) + ' KB' : compNum.size.toFixed(1) + ' MB';
      }
    }, 23.2);
    tl.fromTo('#compress-saved', { scale: 0.8 }, { scale: 1.15, repeat: 1, yoyo: true, duration: 0.3 }, 24.8);

    // 6B: CONVERTER & MERGER (25.4s - 29.0s) - "convert, merge, resize..."
    tl.to('#layer-compressor', { autoAlpha: 0, duration: 0.3 }, 25.2);
    tl.to('#layer-converter', { autoAlpha: 1, duration: 0.5 }, 25.4);
    tl.set('#act-tag', { textContent: 'FEATURE 02 // FORMAT CONVERTER & MERGE' }, 25.4);
    tl.set('#v-title', { textContent: 'LOCAL_SIMD_BATCH · ZERO UPLOAD' }, 25.4);

    tl.fromTo('.format-chip', 
      { y: 40, autoAlpha: 0, rotateX: 20 },
      { y: 0, autoAlpha: 1, rotateX: 0, stagger: 0.12, duration: 0.6, ease: 'back.out(1.6)' },
      25.5
    );
    tl.to('#chip-pdf', { rotateY: 15, z: 35, duration: 2.0, ease: 'sine.inOut' }, 26.0);
    tl.to('#chip-img', { rotateY: -15, z: 35, duration: 2.0, ease: 'sine.inOut' }, 26.0);

    // 6C: SCANNER (29.0s - 34.0s) - "even scan to PDF, happening right on your device..."
    tl.to('#layer-converter', { autoAlpha: 0, duration: 0.3 }, 28.8);
    tl.to('#layer-scanner', { autoAlpha: 1, duration: 0.5 }, 29.0);
    tl.set('#act-tag', { textContent: 'FEATURE 03 // SMART HARDWARE SCANNER' }, 29.0);
    tl.set('#v-title', { textContent: 'DOCUMENT_CAMERA.RAW · AUTO EDGE QUAD' }, 29.0);

    tl.to(heroStage, { rotateX: -4, rotateY: 7, scale: 1.08, duration: 1.0, ease: 'power2.inOut' }, 29.0);
    tl.fromTo('#paper-sheet', 
      { rotate: -8, scale: 0.9, autoAlpha: 0 },
      { rotate: 0, scale: 1, autoAlpha: 1, duration: 0.7, ease: 'power3.out' },
      29.1
    );
    tl.to('.scan-corner', { autoAlpha: 1, stagger: 0.08, duration: 0.3, ease: 'back.out(2)' }, 29.5);
    tl.to('#scan-beam', { autoAlpha: 1, duration: 0.1 }, 29.7);
    tl.fromTo('#scan-beam', { top: '0%' }, { top: '100%', duration: 1.8, ease: 'power1.inOut' }, 29.7);
    tl.to('#scan-beam', { autoAlpha: 0, duration: 0.2 }, 31.8);

    // ==========================================
    // SCENE 7: GRAND CLIMAX & BRAND REVEAL (34.0s - 37.7s)
    // VO: "Paperweight for Windows and Android, free."
    // ==========================================
    enterCaption('#cg-7a', 34.0, 34.4, 35.0);

    tl.to(heroStage, { autoAlpha: 0, scale: 0.8, z: -150, duration: 0.6, ease: 'power3.in' }, 33.6);

    tl.set('#act-tag', { textContent: 'PAPERWEIGHT · AVAILABLE NOW' }, 33.8);
    tl.to('#brand-climax', { autoAlpha: 1, duration: 0.5 }, 33.8);

    tl.to(world, { z: 90, duration: 2.0, ease: 'power3.out' }, 33.8);
    tl.fromTo('#brand-logo-anim', 
      { y: -300, scale: 2.0, autoAlpha: 0 },
      { y: 0, scale: 1, autoAlpha: 1, duration: 0.8, ease: 'bounce.out' },
      34.0
    );

    tl.to(glow, { opacity: 1, scale: 1.4, duration: 0.6, ease: 'power2.out' }, 34.3);
    tl.fromTo('.brand-title', { autoAlpha: 0, y: 30 }, { autoAlpha: 1, y: 0, duration: 0.6, ease: 'power4.out' }, 34.4);
    tl.fromTo('.brand-tagline', { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.5 }, 34.6);
    tl.fromTo('.brand-pill', 
      { autoAlpha: 0, y: 20 },
      { autoAlpha: 1, y: 0, stagger: 0.12, duration: 0.5, ease: 'power4.out' },
      34.8
    );

    tl.to({}, { duration: 3.0 }, 34.8);

    tl.eventCallback('onComplete', () => {
      vo.currentTime = 0;
      vo.play().catch(()=>{});
      tl.play(0);
    });

    // Render loop & Audio Sync
    const clock = $('#clock');
    const scrub = $('#scrub');
    const btnPlay = $('#btn-play');
    let scrubbing = false;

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
      clock.textContent = t.toFixed(2) + 's';
      if (!scrubbing) scrub.value = String((t / DURATION) * 1000);
      updateTyping(t);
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
      btnPlay.textContent = 'Pause';
    }

    const toggle = () => {
      if (tl.paused()) {
        tl.play();
        vo.currentTime = tl.time();
        vo.play().catch(()=>{});
        btnPlay.textContent = 'Pause';
        audioToggle.classList.add('active');
        audioLabel.textContent = 'Playing';
      } else {
        tl.pause();
        vo.pause();
        btnPlay.textContent = 'Play';
        audioToggle.classList.remove('active');
        audioLabel.textContent = 'Sound Muted';
      }
    };

    btnPlay.addEventListener('click', toggle);
    audioToggle.addEventListener('click', toggle);
    document.addEventListener('keydown', e => {
      if (e.code === 'Space') { e.preventDefault(); toggle(); }
      if (e.key === 'h' || e.key === 'H') {
        const ui = $('#ui');
        ui.style.display = ui.style.display === 'none' ? 'flex' : 'none';
      }
    });

    scrub.addEventListener('input', () => {
      scrubbing = true;
      const t = (parseFloat(scrub.value) / 1000) * DURATION;
      tl.time(t);
      vo.currentTime = t;
      updateTyping(t);
    });
    scrub.addEventListener('change', () => { scrubbing = false; });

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
        if (gsap.ticker.tick) gsap.ticker.tick();
        renderBg(t);
      }
    };

    document.fonts.ready.then(() => {
      if (!Q.has('clean')) {
        startPlayback();
      }
    });
"""

# Replace script block from "const tl = gsap.timeline" to end of script
script_start = html.find('const tl = gsap.timeline')
script_end = html.find('</script>\n</body>')
if script_start != -1 and script_end != -1:
    html = html[:script_start] + timeline_code + '\n  ' + html[script_end:]
    with open('website/promo-english.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('Timeline successfully patched into promo-english.html!')
else:
    print('Markers not found:', script_start, script_end)
