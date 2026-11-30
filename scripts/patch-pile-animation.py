import re

with open('website/promo-english.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update .drag-doc-stack CSS
new_drag_stack_css = """    /* Scene 3: Three Sensitive Document Cards Stack (Positioned Right Below Dropbox) */
    .drag-doc-stack {
      position: absolute;
      top: 365px; left: 50%;
      transform: translateX(-50%);
      width: 440px; height: 160px;
      z-index: 55;
      pointer-events: none;
    }
    .doc-stack-item {
      position: absolute;
      top: 0; left: 0; width: 100%;
      padding: 14px 20px;
      background: var(--surface-elevated);
      border: 1px solid var(--border);
      border-radius: 14px;
      display: flex;
      align-items: center;
      gap: 14px;
      box-shadow: 0 16px 36px rgba(0,0,0,0.7), 0 0 0 1px rgba(255,255,255,0.06);
      opacity: 0;
      visibility: hidden;
      transform-origin: center center;
    }
    .doc-stack-item.sensitive {
      border-color: var(--red-border);
    }"""

content = re.sub(
    r'/\* Scene 3: Three Sensitive Document Cards Stack \*/.*?\.doc-stack-item\.sensitive \{.*?border-color: var\(--red-border\);\s+\}',
    new_drag_stack_css,
    content,
    flags=re.DOTALL
)

# 2. Update .mouse-cursor CSS
new_mouse_css = """    /* Animated Virtual Mouse Cursor (Screen Space) */
    .mouse-cursor {
      position: absolute;
      top: 0; left: 0;
      width: 28px; height: 28px;
      pointer-events: none;
      z-index: 9999;
      opacity: 0;
      filter: drop-shadow(0 4px 10px rgba(0,0,0,0.85));
      transform-origin: 4px 3px;
    }
    .mouse-cursor svg { width: 100%; height: 100%; }"""

content = re.sub(
    r'/\* Animated Virtual Mouse Cursor \*/.*?\.mouse-cursor svg \{ width: 100%; height: 100%; \}',
    new_mouse_css,
    content,
    flags=re.DOTALL
)

# 3. Move #virtual-mouse from #hero-stage to #stage
content = re.sub(
    r'\s+<!-- Virtual Animated Mouse Cursor -->\s+<div class="virtual-mouse" id="virtual-mouse">.*?</div>\s+</div><!-- hero-stage -->',
    '\n      </div><!-- hero-stage -->',
    content,
    flags=re.DOTALL
)

# Put virtual mouse right after </div><!-- world -->
mouse_html = """  <!-- Virtual Animated Mouse Cursor (Screen Space 1920x1080) -->
  <div class="mouse-cursor" id="virtual-mouse">
    <svg width="28" height="28" viewBox="0 0 24 24" fill="none">
      <path d="M4 3L11 21L14.5 13.5L22 10L4 3Z" fill="#FFFFFF" stroke="#151517" stroke-width="1.5" stroke-linejoin="round"/>
    </svg>
  </div>"""

content = re.sub(
    r'(</div><!-- world -->)',
    r'\1\n\n' + mouse_html,
    content
)

# 4. Update the GSAP timeline in JS
old_timeline_block = r'// Initial setups\s+tl\.set\(heroStage.*?' + re.escape('tl.to(uploadBarFill, { width: \'100%\', duration: 2.2, ease: \'power1.inOut\' }, 14.8);')

new_timeline_block = """// Initial setups
    tl.set(heroStage, { autoAlpha: 0, y: 160, rotateX: 16, rotateY: -6, z: -80 });
    tl.set('#layer-dilemma', { autoAlpha: 0 });
    tl.set('#layer-google', { autoAlpha: 0 });
    tl.set('#layer-browser', { autoAlpha: 0 });
    tl.set('#layer-shield', { autoAlpha: 0 });
    tl.set('#layer-compressor', { autoAlpha: 0 });
    tl.set('#layer-converter', { autoAlpha: 0 });
    tl.set('#layer-scanner', { autoAlpha: 0 });
    tl.set('#brand-climax', { autoAlpha: 0 });

    tl.set(mouse, { x: 964, y: 920, autoAlpha: 0, scale: 1 });
    tl.set('#drag-doc-stack', { x: 0, y: 0, scale: 1, autoAlpha: 1 });
    tl.set('#doc-payslip', { autoAlpha: 0, x: 0, y: -25, rotate: -2, scale: 0.85 });
    tl.set('#doc-contract', { autoAlpha: 0, x: 0, y: -25, rotate: 2.5, scale: 0.85 });
    tl.set('#doc-personal', { autoAlpha: 0, x: 0, y: -25, rotate: -0.5, scale: 0.85 });
    tl.set(searchInput, { textContent: '' });

    // Helper: Kinetic Reel Caption Animator (● Setup -> HERO PUNCH -> Resolving line)
    function enterCaption(id, tTop, tHero, tBottom = null) {
      tl.set(id, { autoAlpha: 1, y: 0, scale: 1 }, tTop);
      tl.to(`${id} .cap-top`, { autoAlpha: 1, y: 0, duration: 0.35, ease: 'power2.out' }, tTop);
      tl.fromTo(`${id} .cap-hero`, 
        { autoAlpha: 0, scale: 1.25, y: 15 },
        { autoAlpha: 1, scale: 1, y: 0, duration: 0.45, ease: 'back.out(1.8)' },
        tHero
      );
      if (tBottom !== null) {
        tl.fromTo(`${id} .cap-bottom`,
          { autoAlpha: 0, y: 10 },
          { autoAlpha: 0.9, y: 0, duration: 0.35, ease: 'power2.out' },
          tBottom
        );
      }
    }

    function exitCaption(id, tExit) {
      tl.to(id, { autoAlpha: 0, y: -16, scale: 0.94, duration: 0.3, ease: 'power2.in' }, tExit);
    }

    // ==========================================
    // SCENE 1: THE DILEMMA (0.3s - 4.8s)
    // VO: "Think about the last time you needed to compress a file or convert a document."
    // ==========================================
    enterCaption('#cg-1a', 0.3, 0.9);
    exitCaption('#cg-1a', 2.3);

    enterCaption('#cg-1b', 2.4, 2.9, 3.8);
    exitCaption('#cg-1b', 4.5);

    tl.set('#act-tag', { textContent: 'ACT 01 // UNVERIFIED UPLOAD' }, 0.2);
    tl.to(heroStage, { autoAlpha: 1, y: 0, rotateX: 4, rotateY: -3, z: 0, duration: 1.2, ease: 'power3.out' }, 0.4);
    tl.to('#layer-dilemma', { autoAlpha: 1, duration: 0.5 }, 0.6);

    tl.fromTo('#card-dilemma-1', 
      { autoAlpha: 0, y: 60, rotateX: 20 },
      { autoAlpha: 1, y: 0, rotateX: 0, duration: 0.7, ease: 'back.out(1.5)' },
      0.8
    );
    tl.fromTo('#card-dilemma-2', 
      { autoAlpha: 0, y: 60, rotateX: 20 },
      { autoAlpha: 1, y: 0, rotateX: 0, duration: 0.7, ease: 'back.out(1.5)' },
      2.5
    );

    // ==========================================
    // SCENE 2: GOOGLE SEARCH (4.8s - 8.8s)
    // VO: "You just... Googled it. Picked the first site. Uploaded your stuff."
    // ==========================================
    enterCaption('#cg-2a', 4.8, 5.4);
    exitCaption('#cg-2a', 6.5);

    enterCaption('#cg-2b', 6.6, 7.0);
    exitCaption('#cg-2b', 7.5);

    enterCaption('#cg-2c', 7.6, 8.0);
    exitCaption('#cg-2c', 8.7);

    tl.set('#act-tag', { textContent: 'ACT 02 // SEARCHING THE UNKNOWN WEB' }, 4.8);
    tl.to('#layer-dilemma', { autoAlpha: 0, y: 50, duration: 0.4, ease: 'power2.in' }, 4.6);
    tl.fromTo('#layer-google', 
      { autoAlpha: 0, y: 40 },
      { autoAlpha: 1, y: 0, duration: 0.6, ease: 'power3.out' }, 
      4.8
    );

    // Mouse cursor moves to search bar center
    tl.to(mouse, { autoAlpha: 1, x: 964, y: 713, duration: 0.6, ease: 'power2.out' }, 4.8);
    tl.to(searchBar, { className: 'search-bar-wrap active', duration: 0.1 }, 5.4);

    // Autocomplete dropdown pops down as VO says "picked the first site"
    tl.to(searchDropdown, { autoAlpha: 1, y: 0, duration: 0.35, ease: 'back.out(1.5)' }, 6.8);

    // Mouse moves down to first hit and clicks
    tl.to(mouse, { x: 964, y: 795, duration: 0.35, ease: 'power2.inOut' }, 7.0);
    tl.to(mouse, { scale: 0.8, duration: 0.08, yoyo: true, repeat: 1, ease: 'power1.inOut' }, 7.35);
    tl.to('#search-first-hit', { scale: 0.97, duration: 0.1, yoyo: true, repeat: 1 }, 7.35);

    // ==========================================
    // SCENE 3: SENSITIVE PERSONAL FILES PILE UP (8.8s - 13.0s)
    // VO: "Maybe it was a payslip. A contract. Something personal."
    // Cursor clicks: one document piles up, then another, till three of them right below dropbox!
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
    tl.to('#layer-google', { autoAlpha: 0, duration: 0.3 }, 8.5);
    tl.to('#layer-browser', { autoAlpha: 1, duration: 0.5 }, 8.7);

    // Mouse glides smoothly to staging zone right below dropbox
    tl.to(mouse, { x: 960, y: 775, duration: 0.6, ease: 'power2.out' }, 8.1);

    // 1st Document Click & Pile: "Maybe it was a payslip." (8.8s)
    tl.to(mouse, { scale: 0.78, duration: 0.08, yoyo: true, repeat: 1, ease: 'power1.inOut' }, 8.8);
    tl.to('#doc-payslip', { autoAlpha: 1, y: 0, rotate: -2, scale: 1, duration: 0.35, ease: 'back.out(1.8)' }, 8.85);

    // 2nd Document Click & Pile: "A contract." (10.2s)
    tl.to(mouse, { scale: 0.78, duration: 0.08, yoyo: true, repeat: 1, ease: 'power1.inOut' }, 10.2);
    tl.to('#doc-contract', { autoAlpha: 1, y: 4, rotate: 2.5, scale: 1, duration: 0.35, ease: 'back.out(1.8)' }, 10.25);

    // 3rd Document Click & Pile: "Something personal." (11.6s)
    tl.to(mouse, { scale: 0.78, duration: 0.08, yoyo: true, repeat: 1, ease: 'power1.inOut' }, 11.6);
    tl.to('#doc-personal', { autoAlpha: 1, y: 8, rotate: -0.5, scale: 1, duration: 0.35, ease: 'back.out(1.8)' }, 11.65);

    // Mouse prepares to drag the pile
    tl.to(mouse, { x: 960, y: 755, duration: 0.25, ease: 'power2.out' }, 12.6);
    tl.to(mouse, { scale: 0.88, duration: 0.1 }, 12.85);
    tl.to(['#doc-payslip', '#doc-contract', '#doc-personal'], { rotate: 0, scale: 0.98, duration: 0.2 }, 12.85);

    // ==========================================
    // SCENE 4: HANDED OVER TO UNKNOWN SERVER (13.0s - 18.2s)
    // VO: "and you just handed it over to a website you'd never even heard of before."
    // Cursor stays right on the pile, dragging it straight up into dead center of the dropbox!
    // ==========================================
    enterCaption('#cg-4a', 13.0, 13.6);
    exitCaption('#cg-4a', 14.9);

    enterCaption('#cg-4b', 15.0, 15.6, 16.5);
    exitCaption('#cg-4b', 18.0);

    // Cursor and pile drag straight up together in lockstep
    tl.to('#drag-doc-stack', { y: -192, duration: 1.3, ease: 'power2.inOut' }, 13.0);
    tl.to(mouse, { y: 563, duration: 1.3, ease: 'power2.inOut' }, 13.0);

    // Dropzone reacts as files enter
    tl.to(dropzone, { className: 'dropzone-box drag-over', duration: 0.3 }, 13.7);

    // Files drop into dropzone with suction vortex right in the center
    tl.to('#drag-doc-stack', { scale: 0.2, autoAlpha: 0, duration: 0.35, ease: 'power2.in' }, 14.3);
    tl.to(mouse, { autoAlpha: 0, scale: 1, duration: 0.25 }, 14.35);
    tl.to(dropzone, { className: 'dropzone-box danger-upload', duration: 0.3 }, 14.5);

    // Upload progress bar fills to 100%
    tl.to('#drop-cloud-icon', { autoAlpha: 0, duration: 0.2 }, 14.6);
    tl.to('#drop-text-main', { textContent: 'UPLOADING TO THIRD-PARTY CLOUD...', style: 'color: var(--red)', duration: 0.2 }, 14.6);
    tl.to('#drop-text-sub', { textContent: 'Destination: unverified storage cache', duration: 0.2 }, 14.6);
    tl.to('#upload-progress-box', { autoAlpha: 1, duration: 0.3 }, 14.7);

    tl.to(uploadBarFill, { width: '100%', duration: 2.2, ease: 'power1.inOut' }, 14.8);"""

content = re.sub(
    r'// Initial setups\s+tl\.set\(heroStage.*?' + re.escape('tl.to(uploadBarFill, { width: \'100%\', duration: 2.2, ease: \'power1.inOut\' }, 14.8);'),
    new_timeline_block,
    content,
    flags=re.DOTALL
)

with open('website/promo-english.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("website/promo-english.html updated successfully!")
