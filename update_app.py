import re

with open('ai-workshop-v2.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Add Certificate Verification Button to navbar
if 'id="certLookupBtn"' not in html:
    nav_old = '<button id="orgBtn" type="button">Organizer view</button>'
    nav_new = '<button id="certLookupBtn" type="button" style="margin-right:6px;background:var(--card);border:1px solid var(--line);border-radius:20px;padding:6px 14px;cursor:pointer;font:inherit;font-size:14px;color:var(--ink)">Verify Certificate</button><button id="orgBtn" type="button">Organizer view</button>'
    html = html.replace(nav_old, nav_new)

# 2. Add Project Card, Progress Ladder, and Project Submission to donePanel
if 'id="cardCanvas"' not in html:
    done_insert_target = '<div class="bar"><i id="myBar"></i></div>'
    done_addition = '''<div class="bar"><i id="myBar"></i></div>

    <!-- MY AI PROJECT CARD GENERATOR -->
    <div style="margin-top:20px;padding:16px;background:var(--bg);border:1px solid var(--line);border-radius:14px">
      <h3 style="margin:0 0 10px;font-size:18px">My AI Project Card</h3>
      <canvas id="cardCanvas" width="600" height="315" style="width:100%;max-width:600px;height:auto;border-radius:10px;box-shadow:0 4px 12px rgba(0,0,0,0.15)"></canvas>
      <div style="display:flex;gap:10px;margin-top:12px;flex-wrap:wrap">
        <button class="btn alt" id="dlCard" type="button" style="flex:1;margin-top:0">Download Project Card</button>
        <button class="btn ghost" id="shareCardWa" type="button" style="flex:1;margin-top:0">Share Card on WhatsApp</button>
      </div>
    </div>

    <!-- 5-STAGE PROGRESS LADDER -->
    <div style="margin-top:20px;padding:16px;background:var(--bg);border:1px solid var(--line);border-radius:14px">
      <h3 style="margin:0 0 12px;font-size:18px">Your Progress Ladder</h3>
      <div class="ladder" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:8px;text-align:center">
        <div id="lad-1" style="padding:10px;border-radius:10px;background:var(--card);border:2px solid var(--ok);font-size:12px"><b style="display:block;color:var(--ok)">✓ 1. Registered</b><span style="color:var(--mute)">Seat Reserved</span></div>
        <div id="lad-2" style="padding:10px;border-radius:10px;background:var(--card);border:1px solid var(--line);font-size:12px"><b style="display:block;color:var(--brand)">2. Attended</b><span style="color:var(--mute)">1 Nov, 7 PM</span></div>
        <div id="lad-3" style="padding:10px;border-radius:10px;background:var(--card);border:1px solid var(--line);font-size:12px"><b id="txtLad3" style="display:block">3. Submitted</b><span style="color:var(--mute)">Project Link</span></div>
        <div id="lad-4" style="padding:10px;border-radius:10px;background:var(--card);border:1px solid var(--line);font-size:12px"><b id="txtLad4" style="display:block">4. Certified</b><span style="color:var(--mute)">Unique ID</span></div>
        <div id="lad-5" style="padding:10px;border-radius:10px;background:var(--card);border:1px solid var(--line);font-size:12px"><b id="txtLad5" style="display:block">5. Hackathon</b><span style="color:var(--mute)">Top Performers</span></div>
      </div>
    </div>

    <!-- PROJECT SUBMISSION & CERTIFICATE CLAIM -->
    <div style="margin-top:20px;padding:16px;background:var(--bg);border:1px solid var(--line);border-radius:14px">
      <h3 style="margin:0 0 8px;font-size:18px">Submit Your Workshop Project</h3>
      <p class="small" style="margin-bottom:10px">Finished building? Submit your live app and GitHub links below to issue your verified certificate.</p>
      <label for="subApp" style="margin-top:6px">Live App URL</label>
      <input id="subApp" placeholder="https://my-ai-project.vercel.app">
      <label for="subGit" style="margin-top:6px">GitHub Repo URL</label>
      <input id="subGit" placeholder="https://github.com/username/my-ai-project">
      <div id="errSub" class="fe" style="margin-top:6px"></div>
      <button class="btn alt" id="btnSubmitProj" type="button" style="margin-top:12px">Submit & Get Certificate</button>
      <div id="certBox" class="hide" style="margin-top:14px;padding:14px;background:var(--card);border:2px dashed var(--ok);border-radius:10px;text-align:center">
        <h4 style="margin:0 0 4px;color:var(--ok);font-size:18px">🎉 Certificate Issued & Verified!</h4>
        <p class="small" style="margin:4px 0">Certificate ID: <b id="subCertId" style="font-family:monospace;font-size:16px"></b></p>
        <button class="btn ghost" id="btnViewCertModal" type="button" style="margin-top:8px">View & Print Certificate</button>
      </div>
    </div>'''
    html = html.replace(done_insert_target, done_addition)

# 3. Add College Challenge Banner
if 'College vs College Challenge' not in html:
    lb_sec = '<section>\n  <h2 data-i="secLb">Leaderboards</h2>'
    col_sec = '''<section>
  <h2>College vs College Challenge</h2>
  <div class="panel" style="background:linear-gradient(135deg,var(--brand),#0A47E8);color:#fff">
    <h3 style="font-size:24px;margin-bottom:6px;color:#FFD23F">Rally your college to the top of the leaderboard!</h3>
    <p style="opacity:.9;margin-bottom:14px">Top 3 colleges receive exclusive campus workshop certificates & priority hackathon slots.</p>
    <div id="collegeLadder" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px"></div>
  </div>
</section>

<section>
  <h2 data-i="secLb">Leaderboards</h2>'''
    html = html.replace(lb_sec, col_sec)

# 4. Add Certificate Modal and Verification Modal
if 'id="modalCert"' not in html:
    modals = '''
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
<div id="modalVerify" class="hide" style="position:fixed;inset:0;background:rgba(0,0,0,0.75);z-index:99;display:flex;align-items:center;justify-content:center;padding:20px">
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
    html = html.replace('</body>', modals + '\n</body>')

# 5. Add Organizer View Tabs & Submission Pack
if 'Submission Pack' not in html:
    org_old = '<h2 style="margin-bottom:14px">Campaign tracker</h2>'
    org_new = '''<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px">
    <h2 style="margin:0">Organizer Dashboard</h2>
    <div style="display:flex;gap:8px">
      <button id="tabTrack" class="btn" style="width:auto;margin:0;padding:6px 14px;font-size:14px">Campaign Tracker</button>
      <button id="tabPack" class="btn ghost" style="width:auto;margin:0;padding:6px 14px;font-size:14px">Submission Pack (Slides, Script, Notes)</button>
    </div>
  </div>
  <div id="orgTrackView">'''
    html = html.replace(org_old, org_new)

    # Close orgTrackView and add orgPackView before footer/closing div
    org_close_target = '<footer class="small">'
    org_pack = '''</div><!-- end orgTrackView -->

  <div id="orgPackView" class="hide">
    <!-- SUBMISSION PACK -->
    <div class="panel" style="margin-bottom:16px">
      <h3 style="font-size:22px;margin-bottom:12px;color:var(--brand)">Item 1: Growth Plan (5 Slides Summary)</h3>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px">
        <div style="background:var(--bg);padding:14px;border-radius:10px;border:1px solid var(--line)">
          <b style="color:var(--brand);display:block;margin-bottom:4px">Slide 1: Target Audience & Pain Point</b>
          <p class="small" style="margin:0">Final-year engineering students (2027 batch) in tier-2/3 colleges. Core pain: No AI project on resume for placement interviews.</p>
        </div>
        <div style="background:var(--bg);padding:14px;border-radius:10px;border:1px solid var(--line)">
          <b style="color:var(--brand);display:block;margin-bottom:4px">Slide 2: 4-Channel Distribution Mix</b>
          <p class="small" style="margin:0">College Clubs (200) + Student Ambassadors (150) + WhatsApp Referral Loop (100) + Targeted Social Posts (50) = 500 registrants.</p>
        </div>
        <div style="background:var(--bg);padding:14px;border-radius:10px;border:1px solid var(--line)">
          <b style="color:var(--brand);display:block;margin-bottom:4px">Slide 3: 7-Day Growth Sprint</b>
          <p class="small" style="margin:0">Day 1: Setup & Ambassadors -> Day 2: Club Push -> Day 3-4: Video & WhatsApp -> Day 5-6: Referral Scarcity -> Day 7: Final Push (500+).</p>
        </div>
        <div style="background:var(--bg);padding:14px;border-radius:10px;border:1px solid var(--line)">
          <b style="color:var(--brand);display:block;margin-bottom:4px">Slide 4: Rs 2,000 Budget Allocation</b>
          <p class="small" style="margin:0">Rs 1,100 (Top 3 Ambassador Rewards: 600/300/200) + Rs 500 (Boost Top Social Video) + Rs 400 (WhatsApp tooling reserve).</p>
        </div>
        <div style="background:var(--bg);padding:14px;border-radius:10px;border:1px solid var(--line)">
          <b style="color:var(--brand);display:block;margin-bottom:4px">Slide 5: Metrics & Growth Engine</b>
          <p class="small" style="margin:0">K-factor: 1.4 referrals/user. Strict seat cap (500), language localization (4 languages), zero-spam trust model.</p>
        </div>
      </div>
    </div>

    <div class="panel" style="margin-bottom:16px">
      <h3 style="font-size:22px;margin-bottom:12px;color:var(--brand)">Item 2: 3-Minute Video Screenplay</h3>
      <div style="background:var(--bg);padding:14px;border-radius:10px;border:1px solid var(--line);font-size:14px;line-height:1.6">
        <p><b>0:00 - 0:30 (Hook):</b> Screen recording of the landing page hero banner & seat countdown. "Placement season is here. 80% of recruiters ask for AI project experience. Here is how 500 students build their first AI app in 60 minutes."</p>
        <p><b>0:30 - 1:30 (Walkthrough & Demo):</b> Demo Asha & Bolt explainer video, language switcher (Hindi, Tamil, Telugu), validation checks, and instant referral generator code (AI60-NAME42).</p>
        <p><b>1:30 - 2:30 (Growth Loop & Organizer View):</b> Show Campaign Tracker (?src= channel sign-ups, college leaderboard, language counts), WhatsApp n8n integration, and progress ladder.</p>
        <p><b>2:30 - 3:00 (Call to Action & Proof):</b> Generate "My AI Project Card", showcase verified certificate lookup, and urge students to register before Oct 31st 6 PM IST.</p>
      </div>
    </div>

    <div class="panel">
      <h3 style="font-size:22px;margin-bottom:12px;color:var(--brand)">Item 3: AI Learning & Reflection Notes</h3>
      <div style="background:var(--bg);padding:14px;border-radius:10px;border:1px solid var(--line);font-size:14px;line-height:1.6">
        <p><b>What AI Suggested & What Was Rejected:</b> AI suggested running Meta Ads & cash giveaways. <i>Rejected because:</i> Rs 2,000 is too small for paid ads; giveaways bring low-intent leads. Focused on college ambassador referrals instead.</p>
        <p><b>What Changed v1 to Final:</b> Started as a plain registration form; evolved into a 4-language localized growth engine with custom video narration, automated WhatsApp webhook, project card generator, and certificate verification.</p>
        <p><b>With 24 More Hours:</b> Integrate direct GitHub API deployment check, ElevenLabs voice narration pre-rendered MP3 audio streams, and live SMS OTP verification.</p>
      </div>
    </div>
  </div><!-- end orgPackView -->
  <footer class="small">'''
    html = html.replace(org_close_target, org_pack + org_close_target)

with open('ai-workshop-v2.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Updated HTML file with UI components successfully.')
