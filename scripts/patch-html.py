import re

# Read original
with open('website/promo-english.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Title and metadata
html = html.replace('<title>Paperweight - Cinematic Promo</title>', '<title>Paperweight - English Cinematic Reel Promo</title>')

# 2. Add Reel Caption & Dilemma CSS
reel_css = """
    /* Kinetic Reel Captions (Hierarchical Dynamic Flow) */
    .kinetic-caption-wrap {
      position: absolute;
      top: 92px; left: 0; width: 100%;
      height: 190px;
      display: flex;
      justify-content: center;
      align-items: center;
      pointer-events: none;
      z-index: 90;
    }
    .cap-group {
      position: absolute;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      opacity: 0;
      visibility: hidden;
      transform: translateY(22px) scale(0.92);
      transform-origin: center center;
    }
    .cap-top {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 32px;
      font-weight: 600;
      color: #ECEAE4;
      opacity: 0.92;
      display: flex;
      align-items: center;
      gap: 12px;
      letter-spacing: -0.01em;
      text-shadow: 0 4px 20px rgba(0,0,0,0.95);
      margin-bottom: 2px;
    }
    .cap-top .cap-dot {
      display: inline-block;
      width: 12px;
      height: 12px;
      border-radius: 50%;
      background: var(--gold);
      box-shadow: 0 0 14px var(--gold);
    }
    .cap-top .cap-dot.red {
      background: var(--red);
      box-shadow: 0 0 14px var(--red);
    }
    .cap-hero {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 88px;
      font-weight: 800;
      line-height: 0.95;
      letter-spacing: -0.04em;
      color: #FFFFFF;
      text-shadow: 0 10px 35px rgba(0,0,0,0.95);
      margin-top: 4px;
    }
    .cap-hero.gold {
      color: var(--gold);
      text-shadow: 0 0 50px rgba(242, 209, 75, 0.45), 0 10px 35px rgba(0,0,0,0.95);
    }
    .cap-hero.red {
      color: var(--red);
      text-shadow: 0 0 50px rgba(255, 82, 82, 0.45), 0 10px 35px rgba(0,0,0,0.95);
    }
    .cap-bottom {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 28px;
      font-weight: 600;
      color: #A9A79F;
      letter-spacing: -0.01em;
      text-shadow: 0 4px 18px rgba(0,0,0,0.95);
      margin-top: 8px;
    }

    /* Scene 1: The Dilemma (Stuck Document Cards) */
    .dilemma-stage {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 20px;
      padding: 44px 30px;
    }
    .dilemma-card {
      width: 640px;
      padding: 22px 28px;
      background: var(--surface-elevated);
      border: 1px solid var(--border);
      border-radius: 16px;
      display: flex;
      align-items: center;
      gap: 20px;
      box-shadow: 0 25px 60px rgba(0,0,0,0.65), 0 0 0 1px rgba(255,255,255,0.06);
    }
    .dilemma-card.warning {
      border-color: rgba(255, 82, 82, 0.4);
      background: linear-gradient(135deg, rgba(255, 82, 82, 0.08) 0%, var(--surface-elevated) 100%);
    }
    .dilemma-icon {
      width: 54px; height: 54px;
      border-radius: 14px;
      background: var(--red-bg);
      border: 1px solid var(--red-border);
      color: var(--red);
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }
    .dilemma-icon.amber {
      background: rgba(242, 209, 75, 0.12);
      border-color: rgba(242, 209, 75, 0.35);
      color: var(--gold);
    }
    .dilemma-meta {
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    .dilemma-title {
      font-family: 'Space Grotesk', sans-serif;
      font-size: 20px;
      font-weight: 700;
      color: #ECEAE4;
    }
    .dilemma-tags {
      display: flex;
      gap: 10px;
      align-items: center;
    }
    .d-tag {
      font-family: 'IBM Plex Mono', monospace;
      font-size: 13px;
      font-weight: 600;
      padding: 4px 10px;
      border-radius: 6px;
    }
    .d-tag.red {
      background: var(--red-bg);
      color: var(--red);
      border: 1px solid var(--red-border);
    }
    .d-tag.amber {
      background: rgba(242, 209, 75, 0.12);
      color: var(--gold);
      border: 1px solid rgba(242, 209, 75, 0.35);
    }
    .d-tag.muted {
      color: var(--muted);
      font-size: 12px;
    }

    /* Scene 3: Three Sensitive Document Cards Stack */
    .drag-doc-stack {
      position: absolute;
      top: 50%; right: 90px;
      transform: translateY(-50%);
      width: 440px; height: 180px;
      z-index: 50;
      pointer-events: none;
    }
    .doc-stack-item {
      position: absolute;
      top: 0; left: 0; width: 100%;
      padding: 16px 22px;
      background: var(--surface-elevated);
      border: 1px solid var(--border);
      border-radius: 14px;
      display: flex;
      align-items: center;
      gap: 16px;
      box-shadow: 0 20px 45px rgba(0,0,0,0.7), 0 0 0 1px rgba(255,255,255,0.06);
      opacity: 0;
      visibility: hidden;
      transform-origin: center right;
    }
    .doc-stack-item.sensitive {
      border-color: var(--red-border);
    }
"""

# Replace old opener-wrap css
old_opener_css_pattern = r'/\* Kinetic Text Overhead \*/.*?\.warn-word \{ color: var\(--red\); display: inline-block; \}'
html = re.sub(old_opener_css_pattern, reel_css, html, flags=re.DOTALL)

# 3. Replace HTML <div class="opener-wrap">...</div> with <div class="kinetic-caption-wrap">
reel_html = """
      <!-- Kinetic Reel Captions (Voiceover Synced) -->
      <div class="kinetic-caption-wrap" id="caption-wrap">
        <!-- 0.3s - 2.5s -->
        <div class="cap-group" id="cg-1a">
          <div class="cap-top"><span class="cap-dot"></span> Think about</div>
          <div class="cap-hero">THE LAST TIME</div>
        </div>

        <!-- 2.5s - 4.8s -->
        <div class="cap-group" id="cg-1b">
          <div class="cap-top">you needed to</div>
          <div class="cap-hero gold">COMPRESS</div>
          <div class="cap-bottom">or convert a document.</div>
        </div>

        <!-- 4.8s - 6.6s -->
        <div class="cap-group" id="cg-2a">
          <div class="cap-top"><span class="cap-dot red"></span> You just...</div>
          <div class="cap-hero">GOOGLED IT.</div>
        </div>

        <!-- 6.6s - 7.6s -->
        <div class="cap-group" id="cg-2b">
          <div class="cap-top">picked the</div>
          <div class="cap-hero">FIRST SITE.</div>
        </div>

        <!-- 7.6s - 8.8s -->
        <div class="cap-group" id="cg-2c">
          <div class="cap-top">and uploaded</div>
          <div class="cap-hero red">YOUR STUFF.</div>
        </div>

        <!-- 8.8s - 10.2s -->
        <div class="cap-group" id="cg-3a">
          <div class="cap-top"><span class="cap-dot red"></span> Maybe it was a</div>
          <div class="cap-hero red">PAYSLIP.</div>
        </div>

        <!-- 10.2s - 11.6s -->
        <div class="cap-group" id="cg-3b">
          <div class="cap-top">a sensitive</div>
          <div class="cap-hero">CONTRACT.</div>
        </div>

        <!-- 11.6s - 13.0s -->
        <div class="cap-group" id="cg-3c">
          <div class="cap-top">or something</div>
          <div class="cap-hero red">PERSONAL.</div>
        </div>

        <!-- 13.0s - 15.2s -->
        <div class="cap-group" id="cg-4a">
          <div class="cap-top"><span class="cap-dot red"></span> And you just</div>
          <div class="cap-hero">HANDED IT OVER</div>
        </div>

        <!-- 15.2s - 18.2s -->
        <div class="cap-group" id="cg-4b">
          <div class="cap-top">to a website you'd</div>
          <div class="cap-hero red">NEVER HEARD OF.</div>
          <div class="cap-bottom">before.</div>
        </div>

        <!-- 18.2s - 20.4s -->
        <div class="cap-group" id="cg-5a">
          <div class="cap-top"><span class="cap-dot"></span> What if you</div>
          <div class="cap-hero gold">NEVER</div>
        </div>

        <!-- 20.4s - 23.0s -->
        <div class="cap-group" id="cg-5b">
          <div class="cap-top">had to do that</div>
          <div class="cap-hero gold">AGAIN?</div>
        </div>

        <!-- 23.0s - 25.4s -->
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
        </div>

        <!-- 34.0s - 37.7s -->
        <div class="cap-group" id="cg-7a">
          <div class="cap-top"><span class="cap-dot"></span> Meet</div>
          <div class="cap-hero gold">PAPERWEIGHT.</div>
          <div class="cap-bottom">For Windows & Android · Free.</div>
        </div>
      </div>
"""

old_opener_html_pattern = r'<div class="opener-wrap">.*?</div>\s+<!-- 3D Central Hero Stage -->'
html = re.sub(old_opener_html_pattern, reel_html + '\n      <!-- 3D Central Hero Stage -->', html, flags=re.DOTALL)

# 4. Add Scene 1 Dilemma layer in vault-content
dilemma_layer_html = """
          <div class="vault-content">
            <!-- SCENE 1: THE DILEMMA (0.3s - 4.8s) -->
            <div class="vault-layer" id="layer-dilemma">
              <div class="dilemma-stage">
                <div class="dilemma-card warning" id="card-dilemma-1">
                  <div class="dilemma-icon">
                    <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>
                  </div>
                  <div class="dilemma-meta">
                    <span class="dilemma-title">ANNUAL_AUDIT_REPORT_2026.PDF</span>
                    <div class="dilemma-tags">
                      <span class="d-tag red">148.4 MB · FILE TOO LARGE</span>
                      <span class="d-tag muted">FAILED TO SEND VIA EMAIL</span>
                    </div>
                  </div>
                </div>

                <div class="dilemma-card" id="card-dilemma-2">
                  <div class="dilemma-icon amber">
                    <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line></svg>
                  </div>
                  <div class="dilemma-meta">
                    <span class="dilemma-title">CONTRACT_CLIENT_SIGNED.DOCX</span>
                    <div class="dilemma-tags">
                      <span class="d-tag amber">CONVERSION TO .PDF REQUIRED</span>
                      <span class="d-tag muted">PORTAL REJECTS .DOCX</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
"""
html = html.replace('<div class="vault-content">', dilemma_layer_html)

# 5. Replace single drag-doc-card with 3-doc stack
doc_stack_html = """
        <!-- Scene 3: Three Sensitive Document Cards Stack -->
        <div class="drag-doc-stack" id="drag-doc-stack">
          <!-- Payslip -->
          <div class="doc-stack-item sensitive" id="doc-payslip">
            <div class="drag-icon-box">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line></svg>
            </div>
            <div class="drag-info">
              <span class="drag-title">PAYSLIP_OCTOBER_CONFIDENTIAL.PDF</span>
              <span class="drag-sub">CONFIDENTIAL · NET PAY & BANK DETAILS</span>
            </div>
          </div>

          <!-- Contract -->
          <div class="doc-stack-item sensitive" id="doc-contract">
            <div class="drag-icon-box">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="12" y1="18" x2="12" y2="12"></line><line x1="9" y1="15" x2="15" y2="15"></line></svg>
            </div>
            <div class="drag-info">
              <span class="drag-title">EMPLOYMENT_AGREEMENT_NDA.PDF</span>
              <span class="drag-sub">LEGAL BINDING · STRICT NON-DISCLOSURE</span>
            </div>
          </div>

          <!-- Personal Tax ID -->
          <div class="doc-stack-item sensitive" id="doc-personal">
            <div class="drag-icon-box">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="16" rx="2"></rect><circle cx="9" cy="10" r="2"></circle><line x1="15" y1="8" x2="17" y2="8"></line><line x1="15" y1="12" x2="17" y2="12"></line><line x1="7" y1="16" x2="17" y2="16"></line></svg>
            </div>
            <div class="drag-info">
              <span class="drag-title">TAX_RETURN_PASSPORT_ID.PDF</span>
              <span class="drag-sub">GOVERNMENT ID · SENSITIVE BIOMETRICS</span>
            </div>
          </div>
        </div>
"""
old_doc_pattern = r'<!-- Draggable Sensitive File Capsule.*?</div>\s+</div>\s+</div>'
html = re.sub(r'<!-- Draggable Sensitive File Capsule \(Over Vault\) -->.*?</div>\s+</div>\s+</div>', doc_stack_html, html, flags=re.DOTALL)

with open('website/promo-english.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('HTML updated with Reel Captions, Dilemma Scene, and 3-Doc Stack!')
