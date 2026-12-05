# End-to-end test against the real Supabase backend. Creates a TEMPORARY student (pettest), runs placement test,
# submits exercises, the teacher (lalo) leaves feedback + weekly review, the student sees it. Then deletes the temp user
# (cascade removes its rows) and its recordings. Passwords are read from /home/box/private and never printed.
import json, re, secrets, sys, time, urllib.request
from playwright.sync_api import sync_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8767/'
SHOTS = '/workspace/objective-pet/shots/'
import os; os.makedirs(SHOTS, exist_ok=True)
env = dict(l.strip().split('=',1) for l in open('/home/box/private/objective-ielts.env') if '=' in l)
URL, SVC = env['SB_URL'].rstrip('/'), env['SB_SERVICE']
pw = {}
for line in open('/home/box/private/objective-pet.txt'):
    m = re.search(r'user: (\S+)\s+password: (\S+)', line)
    if m: pw[m.group(1)] = m.group(2)
def adm(method, path, body=None):
    r = urllib.request.Request(URL+path, data=json.dumps(body).encode() if body is not None else None, method=method, headers={'apikey':SVC,'Authorization':'Bearer '+SVC,'Content-Type':'application/json','Prefer':'return=representation'})
    t = urllib.request.urlopen(r).read().decode(); return json.loads(t) if t else None
TU = 'pettest'; pw[TU] = 'T-' + secrets.token_urlsafe(12)
uid = adm('POST', '/auth/v1/admin/users', {'email': f'{TU}@objective-pet.app', 'password': pw[TU], 'email_confirm': True})['id']
adm('POST', '/rest/v1/pet_profiles', {'id': uid, 'role':'student', 'display_name':'Test Student', 'exercises_per_week':5, 'start_date':'2026-12-07', 'placement_required': True})
errors = []; results = []
ok = lambda name, cond: (results.append((name, bool(cond))), print(('PASS ' if cond else 'FAIL ') + name, flush=True))
def mk(b, when, mobile=True):
    ctx = b.new_context(viewport={'width':390,'height':844} if mobile else {'width':1366,'height':900}, device_scale_factor=2 if mobile else 1, permissions=['microphone'], locale='es-MX')
    ctx.clock.set_fixed_time(when)
    p = ctx.new_page(); p.on('pageerror', lambda e: errors.append(str(e))); p.on('console', lambda m: m.type == 'error' and errors.append(m.text)); return p
def login(p, u):
    p.goto(BASE); p.wait_for_selector('#lf'); p.fill('input[name=u]', u); p.fill('input[name=p]', pw[u]); p.click('button[type=submit]'); p.wait_for_selector('.topbar', timeout=20000); time.sleep(1)
def answer_all(p):
    for q in p.query_selector_all('#task .q'):
        btns = q.query_selector_all('.pill, .opt, .pic')
        if btns: btns[0].click(); continue
        sel = q.query_selector('select')
        if sel: sel.select_option(index=1); continue
        inp = q.query_selector('input.input')
        if inp: inp.fill('for')
    for s in p.query_selector_all('select.gapsel'): s.select_option(index=1)
    for g in p.query_selector_all('input.gap'): g.fill('18')
    for t in p.query_selector_all('textarea.writing'): t.fill('Hi Alex, thanks for your email! I would prefer the climbing centre because I have never tried it and it sounds exciting. I eat almost everything but my favourite food is pasta. My train arrives at six fifteen on Friday evening. Can you meet me at the station? Do I need to bring special clothes? See you soon, Test')
    rb = p.query_selector('#recbtn')
    if rb: rb.click(); time.sleep(3); rb.click(); time.sleep(1)
try:
  with sync_playwright() as pl:
    b = pl.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True, args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--autoplay-policy=no-user-gesture-required'])
    st = mk(b, '2026-12-11T10:00:00'); login(st, TU)
    st.wait_for_selector('.plc', timeout=15000); ok('placement test shown on first login', st.query_selector('.plc') is not None)
    st.screenshot(path=SHOTS+'01-placement-intro.png')
    if st.query_selector('#plc-start'): st.click('#plc-start'); time.sleep(.6)
    for i in range(40):
        st.wait_for_selector('.plc .opt'); opts = st.query_selector_all('.plc .opt'); opts[i % len(opts)].click()
        if i == 20: st.screenshot(path=SHOTS+'02-placement-reading.png')
        st.click('#plc-next'); time.sleep(.35)
    st.wait_for_selector('.scorebanner', timeout=20000); time.sleep(.5); st.screenshot(path=SHOTS+'03-placement-result.png')
    ok('placement result saved', 'Tu nivel' in st.inner_text('.scorebanner'))
    st.goto(BASE + '#/'); st.wait_for_selector('.daycard', timeout=15000); time.sleep(.6); st.screenshot(path=SHOTS+'04-home.png')
    ok('home shows week 1 exercises', len(st.query_selector_all('.daycard .task')) == 5)
    for tid in ['w1-a', 'w1-c']:
        st.goto(BASE + '#/task/' + tid); st.wait_for_selector('#task'); time.sleep(.8)
        st.screenshot(path=SHOTS+f'05-{tid}-before.png', full_page=True)
        answer_all(st); st.click('#submit'); st.wait_for_selector('.scorebanner', timeout=30000); time.sleep(.8)
        st.screenshot(path=SHOTS+f'06-{tid}-done.png', full_page=True)
        ok(f'{tid} submitted', st.query_selector('.scorebanner') is not None)
    for tid in ['w1-b','w1-d','w1-e','w2-a','w2-d','w3-c','w3-d','w4-a','w4-b']:
        st.goto(BASE + '#/task/' + tid); time.sleep(.8)
    te = mk(b, '2026-12-11T18:00:00', mobile=False); login(te, 'lalo')
    te.select_option('#stusel', uid); time.sleep(1.5); te.goto(BASE + '#/t/week/1'); te.wait_for_selector('.sub-card[data-sub]', timeout=15000); time.sleep(.8)
    cards = te.query_selector_all('.sub-card[data-sub]'); ok('teacher sees the 2 submissions', len(cards) == 2)
    ok('teacher sees placement result', te.query_selector('.plc-card') is not None)
    c = cards[0]; c.query_selector('.fbc').fill('Buen email, Test. Cuida los conectores.'); c.query_selector('.fbb').select_option('8'); c.query_selector('.savefb').click(); time.sleep(1.5)
    te.select_option('select[name=grade_reading]', '8'); te.fill('textarea[name=summary]', 'Muy buena primera semana.'); te.click('#rf button[type=submit]'); time.sleep(2)
    te.screenshot(path=SHOTS+'07-teacher-week1.png', full_page=True)
    st2 = mk(b, '2026-12-11T19:00:00'); login(st2, TU); st2.goto(BASE + '#/task/w1-a'); st2.wait_for_selector('#task'); time.sleep(1)
    ok('student sees teacher feedback on the exercise', 'Cuida los conectores' in st2.inner_text('main'))
    st2.goto(BASE + '#/feedback'); time.sleep(1.2); st2.screenshot(path=SHOTS+'08-student-feedback.png', full_page=True)
    ok('student sees weekly review', 'Muy buena primera semana' in st2.inner_text('main'))
    st2.goto(BASE + '#/plan'); time.sleep(1); st2.screenshot(path=SHOTS+'09-plan.png', full_page=True)
    st2.goto(BASE + '#/progress'); time.sleep(1); st2.screenshot(path=SHOTS+'10-progress.png', full_page=True)
    b.close()
finally:
    subs = adm('GET', f'/rest/v1/pet_submissions?select=id,audio_path&student_id=eq.{uid}') or []
    paths = [s['audio_path'] for s in subs if s.get('audio_path')]
    ok('speaking recording uploaded', len(paths) >= 1)
    if paths: adm('DELETE', '/storage/v1/object/pet-speaking', {'prefixes': paths})
    adm('DELETE', f'/auth/v1/admin/users/{uid}')
    left = adm('GET', f'/rest/v1/pet_submissions?select=id&student_id=eq.{uid}')
    ok('temp user and its rows removed', left == [])
print('JS errors:', [e for e in errors if 'favicon' not in e][:10])
print(f"{sum(1 for _,c in results if c)}/{len(results)} passed")
