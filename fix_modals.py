with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Extract modal HTML string if present after script
modal_html = '''
<!-- CERTIFICATE VIEW MODAL -->
<div id="modalCert" class="hide" style="position:fixed;inset:0;background:rgba(0,0,0,0.75);z-index:99;display:flex;align-items:center;justify-content:center;padding:20px">
  <div style="background:var(--card);border-radius:16px;max-width:700px;width:100%;padding:24px;position:relative;border:3px solid var(--hot);box-shadow:0 10px 30px rgba(0,0,0,0.5)">
    <button id="closeCertModal" type="button" style="position:absolute;top:14px;right:14px;background:none;border:none;font-size:24px;cursor:pointer;color:var(--ink)">&times;</button>
    <div id="certPrintArea" style="text-align:center;padding:20px;border:4px double var(--brand);border-radius:12px;background:var(--bg)">
      <div style="font-family:'Bricolage Grotesque',sans-serif;font-size:22px;color:var(--brand);letter-spacing:1px">NXTWAVE WORKSHOPS</div>
      <h2 style="font-size:32px;margin:12px 0 6px;color:var(--ink)">Certificate of Completion</h2>
      <p class="small" style="color:var(--mute)">This is to certify that</p>
      <h3 id="certStudentName" style="font-size:28px;margin:8px 0;color:var(--brand)">[Student Name]</h3>
      <p class="small" style="color:var(--mute)">from <b id="certStudentCol">[College]</b> has successfully built and deployed</p>
      <h4 id="certProjectTitle" style="font-size:20px;margin:8px 0;color:var(--ok)">[AI Project Title]</h4>
      <p class="small" style="margin-top:12px">in the 60-Minute Live AI Workshop held on <b>1 Nov 2026</b>.</p>
      <div style="display:flex;justify-content:space-between;align-items:center;margin-top:24px;border-top:1px solid var(--line);padding-top:12px;font-size:13px">
        <div>Certificate ID: <b id="certModalId" style="font-family:monospace">NW-2026-0000</b></div>
        <div>Verified Status: <b style="color:var(--ok)">VALID & AUTHENTIC</b></div>
      </div>
    </div>
    <div style="display:flex;gap:12px;margin-top:16px">
      <button class="btn alt" id="btnPrintCert" type="button" style="margin-top:0">Print / Save as PDF</button>
      <button class="btn ghost" id="btnShareCertWa" type="button" style="margin-top:0">Share Certificate on WhatsApp</button>
    </div>
  </div>
</div>

<!-- CERTIFICATE VERIFY LOOKUP MODAL -->
<div id="modalVerify" class="hide" style="position:fixed;inset:0;background:rgba(0,0,0,0.75);z-index:100;display:flex;align-items:center;justify-content:center;padding:20px">
  <div style="background:var(--card);border-radius:16px;max-width:480px;width:100%;padding:24px;position:relative">
    <button id="closeVerifyModal" type="button" style="position:absolute;top:14px;right:14px;background:none;border:none;font-size:24px;cursor:pointer;color:var(--ink)">&times;</button>
    <h2 style="font-size:22px;margin-bottom:12px">Verify Certificate</h2>
    <p class="small" style="margin-bottom:14px">Enter a Certificate ID (e.g. NW-0001-AB or NW-2026-NAME) to check its authenticity.</p>
    <label for="inpVerifyId">Certificate ID</label>
    <input id="inpVerifyId" placeholder="e.g. NW-0001-AB">
    <button class="btn alt" id="btnDoVerify" type="button" style="margin-top:12px">Verify Now</button>
    <div id="verifyResult" class="hide" style="margin-top:14px;padding:12px;border-radius:10px"></div>
  </div>
</div>
'''

# Remove modals from bottom of HTML if present after </script>
html = html.replace(modal_html, '')
html = html.replace('</body>', '')
html = html.replace('</html>', '')

# Place modal HTML right before <script> so elements exist in DOM when script parses
script_idx = html.find('<script>')
if script_idx != -1:
    html = html[:script_idx] + modal_html + '\n' + html[script_idx:]

html += '\n</body>\n</html>'

# Ensure modal initialization script runs reliably
with open('ai-workshop-v2.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Moved modals above script tag in HTML successfully.')
