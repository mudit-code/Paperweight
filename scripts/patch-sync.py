import re

with open('website/promo-english.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. ADD CSS FOR MERGE AND RESIZE
css_to_add = """    /* ── SCENE 4C: DOCUMENT MERGER ── */
    .merge-stage {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 14px;
      width: 680px;
      position: relative;
    }
    .merge-card {
      width: 100%;
      padding: 13px 22px;
      background: var(--surface-elevated);
      border: 1px solid var(--border);
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-family: 'IBM Plex Mono', monospace;
      font-size: 14px;
      color: var(--ink);
      box-shadow: 0 10px 25px rgba(0,0,0,0.5);
    }
    .m-badge {
      font-size: 11px;
      font-weight: 700;
      color: var(--gold);
      background: rgba(242, 209, 75, 0.12);
      border: 1px solid rgba(242, 209, 75, 0.3);
      padding: 4px 10px;
      border-radius: 6px;
    }
    .m-name { font-weight: 600; letter-spacing: 0.02em; }
    .m-pages { color: var(--muted); font-size: 13px; }
    .merged-output {
      position: absolute;
      inset: 0;
      background: rgba(26, 26, 30, 0.96);
      border: 2px solid var(--gold);
      border-radius: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 14px;
      font-family: 'IBM Plex Mono', monospace;
      font-size: 16px;
      font-weight: 700;
      color: var(--gold);
      box-shadow: 0 0 35px rgba(242, 209, 75, 0.35);
      opacity: 0;
      visibility: hidden;
      transform: scale(0.92);
    }

    /* ── SCENE 4D: RESIZE & SCALE ── */
    .resize-box {
      width: 520px;
      height: 280px;
      border: 2px dashed var(--gold);
      border-radius: 16px;
      position: relative;
      background: rgba(242, 209, 75, 0.04);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 24px;
      box-shadow: 0 0 40px rgba(242, 209, 75, 0.15);
    }
    .resize-handle {
      position: absolute;
      width: 14px; height: 14px;
      background: var(--gold);
      border: 2px solid #FFFFFF;
      border-radius: 4px;
    }
    .resize-handle.top-left { top: -7px; left: -7px; }
    .resize-handle.top-right { top: -7px; right: -7px; }
    .resize-handle.bottom-left { bottom: -7px; left: -7px; }
    .resize-handle.bottom-right { bottom: -7px; right: -7px; }
    .resize-info-row {
      display: flex;
      align-items: center;
      gap: 16px;
      margin-bottom: 20px;
      font-family: 'IBM Plex Mono', monospace;
    }
    .res-tag {
      font-size: 11px;
      font-weight: 700;
      color: var(--muted);
      background: var(--surface);
      border: 1px solid var(--border);
      padding: 4px 10px;
      border-radius: 6px;
    }
    .res-tag.gold {
      color: var(--gold);
      border-color: rgba(242, 209, 75, 0.4);
      background: rgba(242, 209, 75, 0.12);
    }
    .res-dim {
      font-size: 18px;
      font-weight: 700;
      color: var(--ink-pure);
    }
    .resize-grid-preview {
      width: 100%;
      height: 120px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 16px;
    }
    .res-inner-card {
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .res-line {
      height: 10px;
      background: var(--border);
      border-radius: 5px;
    }
    .res-line.gold {
      background: var(--gold);
      box-shadow: 0 0 10px rgba(242, 209, 75, 0.4);
    }
"""

html = html.replace(
    '    /* 4C: Smart Scanner */',
    css_to_add + '\n    /* 4C: Smart Scanner */'
)

# 2. UPDATE HTML CAPTIONS FOR SCENE 6
old_captions = """        <!-- 23.0s - 25.4s -->
        <div class="cap-group" id="cg-6a">
          <div class="cap-top"><span class="cap-dot"></span> Everything you need:</div>
          <div class="cap-hero gold">COMPRESS.</div>
        </div>

        <!-- 25.4s - 27.2s -->
        <div class="cap-group" id="cg-6b">
          <div class="cap-top">and universal</div>
          <div class="cap-hero gold">CONVERT.</div>
        </div>

        <!-- 27.2s - 29.0s -->
        <div class="cap-group" id="cg-6c">
          <div class="cap-top">all-in-one local</div>
          <div class="cap-hero gold">MERGE & RESIZE.</div>
        </div>

        <!-- 29.0s - 31.4s -->
        <div class="cap-group" id="cg-6d">
          <div class="cap-top">even scan to</div>
          <div class="cap-hero gold">PDF.</div>
          <div class="cap-bottom">right on your device.</div>
        </div>

        <!-- 31.4s - 34.0s -->
        <div class="cap-group" id="cg-6e">
          <div class="cap-top"><span class="cap-dot"></span> Nothing uploaded.</div>
          <div class="cap-hero">YOUR FILES NEVER LEAVE</div>
          <div class="cap-bottom">your hands.</div>
        </div>"""

new_captions = """        <!-- 22.2s - 23.6s: Everything you need -->
        <div class="cap-group" id="cg-60">
          <div class="cap-top"><span class="cap-dot"></span> Local toolsuite</div>
          <div class="cap-hero gold">EVERYTHING YOU NEED</div>
        </div>

        <!-- 23.7s - 25.0s: Compress -->
        <div class="cap-group" id="cg-6a">
          <div class="cap-top">precision on-device</div>
          <div class="cap-hero gold">COMPRESS.</div>
        </div>

        <!-- 25.1s - 26.5s: Convert -->
        <div class="cap-group" id="cg-6b">
          <div class="cap-top">instant format</div>
          <div class="cap-hero gold">CONVERT.</div>
        </div>

        <!-- 26.6s - 27.5s: Merge -->
        <div class="cap-group" id="cg-6c">
          <div class="cap-top">document compiler</div>
          <div class="cap-hero gold">MERGE.</div>
        </div>

        <!-- 27.5s - 28.5s: Resize -->
        <div class="cap-group" id="cg-6d">
          <div class="cap-top">lossless dynamic</div>
          <div class="cap-hero gold">RESIZE.</div>
        </div>

        <!-- 28.6s - 29.6s: Even scan to PDF -->
        <div class="cap-group" id="cg-6e">
          <div class="cap-top">hardware camera</div>
          <div class="cap-hero gold">SCAN TO PDF.</div>
        </div>

        <!-- 29.7s - 30.6s: Happening right on your device -->
        <div class="cap-group" id="cg-6f">
          <div class="cap-top"><span class="cap-dot"></span> Realtime execution</div>
          <div class="cap-hero">ON YOUR DEVICE.</div>
        </div>

        <!-- 30.7s - 33.8s: Nothing uploaded / Your files never leave your hands -->
        <div class="cap-group" id="cg-6g">
          <div class="cap-top"><span class="cap-dot"></span> Nothing uploaded · Zero cloud</div>
          <div class="cap-hero">YOUR FILES NEVER LEAVE</div>
          <div class="cap-bottom">your hands.</div>
        </div>"""

html = html.replace(old_captions, new_captions)

# 3. ADD MERGER AND RESIZER LAYERS IN HTML
merger_resizer_html = """            <!-- SCENE 4C: DOCUMENT MERGER (26.6s - 27.5s) -->
            <div class="vault-layer" id="layer-merger">
              <div class="merge-stage">
                <div class="merge-card" id="m-card-1">
                  <span class="m-badge">PART 01</span>
                  <span class="m-name">PROJECT_SPEC.PDF</span>
                  <span class="m-pages">14 pgs</span>
                </div>
                <div class="merge-card" id="m-card-2">
                  <span class="m-badge">PART 02</span>
                  <span class="m-name">FINANCIAL_APPENDIX.PDF</span>
                  <span class="m-pages">8 pgs</span>
                </div>
                <div class="merge-card" id="m-card-3">
                  <span class="m-badge">PART 03</span>
                  <span class="m-name">SIGNATURE_PAGE.PDF</span>
                  <span class="m-pages">2 pgs</span>
                </div>
                <div class="merged-output" id="merged-output">
                  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="var(--gold)" stroke-width="2"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                  <span>COMBINED_PORTFOLIO.PDF · 24 PAGES UNIFIED</span>
                </div>
              </div>
            </div>

            <!-- SCENE 4D: RESIZE & SCALE (27.5s - 28.5s) -->
            <div class="vault-layer" id="layer-resizer">
              <div class="resize-box" id="resize-box">
                <div class="resize-handle top-left"></div>
                <div class="resize-handle top-right"></div>
                <div class="resize-handle bottom-left"></div>
                <div class="resize-handle bottom-right"></div>
                <div class="resize-info-row">
                  <span class="res-tag">AUTO DPI RESCALE</span>
                  <span class="res-dim" id="res-dims">2480 × 3508 px</span>
                  <span class="res-tag gold">A4 ➔ COMPACT</span>
                </div>
                <div class="resize-grid-preview">
                  <div class="res-inner-card">
                    <div class="res-line gold" style="width: 50%;"></div>
                    <div class="res-line" style="width: 80%;"></div>
                    <div class="res-line" style="width: 65%;"></div>
                  </div>
                </div>
              </div>
            </div>"""

html = html.replace(
    '            <!-- SCENE 4C: SMART SCANNER (30.0s - 33.5s) -->',
    merger_resizer_html + '\n\n            <!-- SCENE 4C: SMART SCANNER (30.0s - 33.5s) -->'
)

# 4. UPDATE JS INITIAL SETUPS
html = html.replace(
    "tl.set('#layer-scanner', { autoAlpha: 0 });",
    "tl.set('#layer-merger', { autoAlpha: 0 });\n    tl.set('#layer-resizer', { autoAlpha: 0 });\n    tl.set('#layer-scanner', { autoAlpha: 0 });"
)

# 5. UPDATE SCENE 6 TIMELINE IN JS
old_scene_6 = """    // ==========================================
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
    tl.to('#scan-beam', { autoAlpha: 0, duration: 0.2 }, 31.5);"""

new_scene_6 = """    // ==========================================
    // SCENE 6: UNIFIED LOCAL FEATURE SUITE (22.2s - 34.0s)
    // PRECISE 1:1 SYNC WITH ELEVENLABS AUDIO BURSTS:
    // 22.4s: "Everything you need"
    // 23.8s: "compress"
    // 25.2s: "convert"
    // 26.8s: "merge"
    // 27.6s: "resize"
    // 28.7s: "even scan to PDF"
    // 29.8s: "happening right on your device"
    // 30.8s: "Nothing uploaded. Nothing shared. No account needed."
    // 32.3s: "Your files never leave your hands."
    // ==========================================

    // 1. "Everything you need" (22.2s - 23.6s)
    enterCaption('#cg-60', 22.2, 22.4);
    exitCaption('#cg-60', 23.6);
    tl.set('#act-tag', { textContent: 'ALL-IN-ONE HARDWARE SUITE' }, 22.2);

    // 2. "compress," (23.7s - 25.0s)
    enterCaption('#cg-6a', 23.7, 23.8);
    exitCaption('#cg-6a', 25.0);

    tl.to('#layer-shield', { autoAlpha: 0, duration: 0.25 }, 23.5);
    tl.to('#layer-compressor', { autoAlpha: 1, duration: 0.35 }, 23.7);
    tl.set('#act-tag', { textContent: 'FEATURE 01 // CALIBRATED COMPRESSOR' }, 23.7);
    tl.set('#v-title', { textContent: 'ANNUAL_AUDIT_REPORT.PDF · 14.2 MB' }, 23.7);

    tl.to(heroStage, { rotateX: 4, rotateY: -6, scale: 1.05, duration: 0.8, ease: 'power2.inOut' }, 23.7);
    tl.fromTo('#slider-fill', { width: '100%' }, { width: '35%', duration: 1.0, ease: 'power2.inOut' }, 23.8);
    tl.fromTo('#slider-thumb', { left: '100%' }, { left: '35%', duration: 1.0, ease: 'power2.inOut' }, 23.8);

    const compNum = { size: 14.2 };
    tl.to(compNum, {
      size: 0.84,
      duration: 1.0,
      ease: 'power2.inOut',
      onUpdate: () => {
        const el = $('#compress-size');
        if (el) el.textContent = compNum.size < 1 ? (compNum.size * 1024).toFixed(0) + ' KB' : compNum.size.toFixed(1) + ' MB';
      }
    }, 23.8);
    tl.fromTo('#compress-saved', { scale: 0.8 }, { scale: 1.15, repeat: 1, yoyo: true, duration: 0.25 }, 24.5);

    // 3. "convert," (25.1s - 26.5s)
    enterCaption('#cg-6b', 25.1, 25.2);
    exitCaption('#cg-6b', 26.5);

    tl.to('#layer-compressor', { autoAlpha: 0, duration: 0.2 }, 25.0);
    tl.to('#layer-converter', { autoAlpha: 1, duration: 0.3 }, 25.1);
    tl.set('#act-tag', { textContent: 'FEATURE 02 // FORMAT CONVERTER' }, 25.1);
    tl.set('#v-title', { textContent: 'FORMAT_EXCHANGE // PDF ↔ IMAGES ↔ WEBP' }, 25.1);

    tl.fromTo('.format-chip', 
      { y: 30, autoAlpha: 0, rotateX: 18 },
      { y: 0, autoAlpha: 1, rotateX: 0, stagger: 0.08, duration: 0.45, ease: 'back.out(1.8)' },
      25.1
    );
    tl.to('#chip-pdf', { rotateY: 12, z: 25, duration: 1.2, ease: 'sine.inOut' }, 25.3);
    tl.to('#chip-img', { rotateY: -12, z: 25, duration: 1.2, ease: 'sine.inOut' }, 25.3);
    tl.fromTo('#chip-arrow', { scale: 0.9 }, { scale: 1.15, yoyo: true, repeat: 1, duration: 0.3, ease: 'power1.inOut' }, 25.4);

    // 4. "merge," (26.6s - 27.5s)
    enterCaption('#cg-6c', 26.6, 26.8);
    exitCaption('#cg-6c', 27.5);

    tl.to('#layer-converter', { autoAlpha: 0, duration: 0.2 }, 26.5);
    tl.to('#layer-merger', { autoAlpha: 1, duration: 0.3 }, 26.6);
    tl.set('#act-tag', { textContent: 'FEATURE 03 // DOCUMENT MERGER' }, 26.6);
    tl.set('#v-title', { textContent: 'BATCH_COMPILE // 3 FILES → 1 BUNDLE' }, 26.6);

    tl.fromTo(['#m-card-1', '#m-card-2', '#m-card-3'],
      { x: (i) => (i === 1 ? -40 : 40), autoAlpha: 0 },
      { x: 0, autoAlpha: 1, stagger: 0.06, duration: 0.35, ease: 'power2.out' },
      26.6
    );
    // Cards fuse together into unified dossier
    tl.to(['#m-card-1', '#m-card-2', '#m-card-3'], { scale: 0.95, autoAlpha: 0.2, duration: 0.2 }, 27.0);
    tl.to('#merged-output', { autoAlpha: 1, scale: 1.0, duration: 0.35, ease: 'back.out(2)' }, 27.0);

    // 5. "resize," (27.5s - 28.5s)
    enterCaption('#cg-6d', 27.5, 27.6);
    exitCaption('#cg-6d', 28.5);

    tl.to('#layer-merger', { autoAlpha: 0, duration: 0.2 }, 27.4);
    tl.to('#layer-resizer', { autoAlpha: 1, duration: 0.3 }, 27.5);
    tl.set('#act-tag', { textContent: 'FEATURE 04 // DYNAMIC RESIZER' }, 27.5);
    tl.set('#v-title', { textContent: 'CANVAS_RESCALE // DPI OPTIMIZED' }, 27.5);

    tl.fromTo('#resize-box',
      { scale: 1.15, autoAlpha: 0 },
      { scale: 1.0, autoAlpha: 1, duration: 0.4, ease: 'back.out(1.5)' },
      27.5
    );
    tl.call(() => {
      const el = $('#res-dims');
      if (el) el.textContent = '1920 × 1080 px';
    }, null, 27.9);

    // 6. "even scan to PDF," (28.6s - 29.6s)
    enterCaption('#cg-6e', 28.6, 28.7);
    exitCaption('#cg-6e', 29.6);

    tl.to('#layer-resizer', { autoAlpha: 0, duration: 0.2 }, 28.5);
    tl.to('#layer-scanner', { autoAlpha: 1, duration: 0.3 }, 28.6);
    tl.set('#act-tag', { textContent: 'FEATURE 05 // SMART CAMERA SCANNER' }, 28.6);
    tl.set('#v-title', { textContent: 'DOCUMENT_CAMERA.RAW · AUTO EDGE QUAD' }, 28.6);

    tl.to(heroStage, { rotateX: -3, rotateY: 6, scale: 1.06, duration: 0.8, ease: 'power2.inOut' }, 28.6);
    tl.fromTo('#paper-sheet', 
      { rotate: -6, scale: 0.92, autoAlpha: 0 },
      { rotate: 0, scale: 1, autoAlpha: 1, duration: 0.45, ease: 'power3.out' }, 
      28.65
    );
    tl.to('.scan-corner', { autoAlpha: 1, stagger: 0.05, duration: 0.2, ease: 'back.out(2)' }, 28.75);
    tl.to('#scan-beam', { autoAlpha: 1, duration: 0.08 }, 28.8);
    tl.fromTo('#scan-beam', { top: '0%' }, { top: '100%', duration: 0.75, ease: 'power1.inOut' }, 28.8);
    tl.to('#scan-beam', { autoAlpha: 0, duration: 0.15 }, 29.55);

    // 7. "happening right on your device." (29.7s - 30.6s)
    enterCaption('#cg-6f', 29.7, 29.8);
    exitCaption('#cg-6f', 30.6);

    tl.set('#act-tag', { textContent: 'REALTIME ON-DEVICE EXECUTION' }, 29.7);
    tl.set('#v-title', { textContent: 'SANDBOX // 100% AIRPLANE MODE READY' }, 29.7);
    tl.to(heroStage, { rotateX: 0, rotateY: 0, scale: 1.08, duration: 0.8, ease: 'power2.out' }, 29.7);

    // 8. "Nothing uploaded. Nothing shared. No account needed. Your files never leave your hands." (30.7s - 33.8s)
    enterCaption('#cg-6g', 30.7, 31.0, 32.3);
    exitCaption('#cg-6g', 33.8);

    tl.set('#act-tag', { textContent: 'ZERO CLOUD · ZERO TELEMETRY' }, 30.7);
    tl.to(vault, { className: 'doc-vault' }, 30.7);"""

html = html.replace(old_scene_6, new_scene_6)

with open('website/promo-english.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Patch applied successfully!")
