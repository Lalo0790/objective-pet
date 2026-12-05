# Security checks on the live backend (prints only PASS/FAIL; reads passwords from /home/box/private). Uses student salvador + teacher lalo,
# plus a KET student to prove that KET users cannot reach PET data. Test rows are removed at the end.
import json, re, urllib.request, urllib.error
env = dict(l.strip().split('=',1) for l in open('/home/box/private/objective-ielts.env') if '=' in l)
URL, ANON = env['SB_URL'].rstrip('/'), env['SB_ANON']
pw = {}; ketpw = {}
for line in open('/home/box/private/objective-pet.txt'):
    m = re.search(r'user: (\S+)\s+password: (\S+)', line)
    if m: pw[m.group(1)] = m.group(2)
for line in open('/home/box/private/objective-ket.txt'):
    m = re.search(r'user: (\S+)\s+password: (\S+)', line)
    if m: ketpw[m.group(1)] = m.group(2)
def call(method, path, token=None, body=None, extra=None):
    h = {'apikey':ANON,'Authorization':'Bearer '+(token or ANON),'Content-Type':'application/json','Prefer':'return=representation'}
    r = urllib.request.Request(URL+path, data=json.dumps(body).encode() if body is not None else None, method=method, headers=h)
    try: resp = urllib.request.urlopen(r); t = resp.read().decode(); return resp.status, (json.loads(t) if t else None)
    except urllib.error.HTTPError as e: t = e.read().decode(); return e.code, t
def login(u, dom='objective-pet.app', table=None):
    s, d = call('POST', '/auth/v1/token?grant_type=password', body={'email': f'{u}@{dom}', 'password': (table or pw)[u]}); assert s == 200, 'login failed for ' + u; return d['access_token'], d['user']['id']
ok = lambda name, cond: print(('PASS ' if cond else 'FAIL ') + name)
ta, aid = login('salvador'); ok('salvador logs in with Supabase Auth', bool(ta)); tt, tid = login('lalo'); tk, kid = login('agustin', 'objective-ket.app', ketpw)
# anonymous
for t in ['pet_settings','pet_submissions','pet_profiles','pet_weekly_reviews','pet_item_feedback']:
    s, d = call('GET', f'/rest/v1/{t}?select=*'); ok(f'anon cannot read {t}', s in (401,403) or d == [])
# student
s, d = call('GET', '/rest/v1/pet_settings?select=*', ta); ok('student reads settings', s == 200 and len(d) == 1)
s, d = call('PATCH', '/rest/v1/pet_settings?id=eq.1', ta, {'exam_date':'2027-07-01'}); ok('student cannot change settings', s in (401,403) or d == [])
s, d = call('POST', '/rest/v1/pet_weekly_reviews', ta, {'student_id':aid,'week_start':'2026-11-30','summary':'x'}); ok('student cannot write weekly review', s >= 400)
s, d = call('POST', '/rest/v1/pet_submissions', ta, {'student_id':tid,'week_start':'2026-11-30','task_id':'rls-test','skill':'reading'}); ok('student cannot write as another user', s >= 400)
s, d = call('POST', '/rest/v1/pet_submissions', ta, {'student_id':aid,'week_start':'2026-11-30','task_id':'rls-test','skill':'reading'}); ok('student can write own submission', s in (200,201))
sid = d[0]['id'] if s in (200,201) else None
s, d = call('POST', '/rest/v1/pet_item_feedback', ta, {'submission_id':sid,'comment':'x','grade':10}); ok('student cannot grade own work', s >= 400)
s, d = call('GET', '/rest/v1/pet_profiles?select=role', ta); ok('student sees only own profile', s == 200 and len(d) == 1)
# teacher
s, d = call('POST', '/rest/v1/pet_item_feedback', tt, {'submission_id':sid,'comment':'rls','grade':8}); ok('teacher can give feedback', s in (200,201))
s, d = call('GET', '/rest/v1/pet_submissions?select=id', tt); ok('teacher reads submissions', s == 200 and len(d) >= 1)
s, d = call('PATCH', '/rest/v1/pet_settings?id=eq.1', tt, {'exam_tentative':True}); ok('teacher can update settings', s == 200 and len(d) == 1)
# KET student must not see PET data
s, d = call('GET', '/rest/v1/pet_submissions?select=id', tk); ok('KET student sees no PET submissions', s == 200 and d == [])
s, d = call('GET', '/rest/v1/pet_settings?select=*', tk); ok('KET student cannot read PET settings', s == 200 and d == [])
s, d = call('POST', '/rest/v1/pet_submissions', tk, {'student_id':kid,'week_start':'2026-12-07','task_id':'rls-test','skill':'reading'}); ok('KET student cannot write PET submissions', s >= 400)
# Sofi's tables untouched / not reachable by the new student
s, d = call('GET', '/rest/v1/ket_submissions?select=id', ta); ok("PET student sees no KET submissions", s == 200 and d == [])
s, d = call('GET', '/rest/v1/fce_submissions?select=id', ta); ok("PET student sees no First submissions", s == 200 and d == [])
call('DELETE', f'/rest/v1/pet_submissions?id=eq.{sid}', tt)
