# Creates one Objective PET user (Supabase admin API + pet_profiles row) and records the login in
# /home/box/private/objective-pet.txt (chmod 600). The password is never printed.
# Usage: python3 tools/mkuser.py <username> "<Display name>" <student|teacher> [start_date YYYY-MM-DD] [--reuse-ket <ket_username>] [--no-placement]
import json, os, re, secrets, subprocess, sys, urllib.request, datetime
args = sys.argv[1:]
u, name, role = args[0].lower(), args[1], args[2]
start = args[3] if len(args) > 3 and re.match(r'\d{4}-\d{2}-\d{2}$', args[3]) else None
reuse = args[args.index('--reuse-ket')+1] if '--reuse-ket' in args else None
placement = role == 'student' and '--no-placement' not in args
env = dict(l.strip().split('=',1) for l in open('/home/box/private/objective-ielts.env') if '=' in l)
URL, SVC = env['SB_URL'].rstrip('/'), env['SB_SERVICE']
if reuse:
    pw = None
    for line in open('/home/box/private/objective-ket.txt'):
        m = re.search(rf'user: {re.escape(reuse)}\s+password: (\S+)', line)
        if m: pw = m.group(1)
    if not pw: raise SystemExit('no KET password for ' + reuse)
else:
    words = ['luna','tigre','pizza','nube','gato','rayo','mango','cohete','koala','robot','fuego','pato','sol','fresa','panda']
    pw = f"{secrets.choice(words)}-{secrets.choice(words)}-{''.join(secrets.choice('23456789') for _ in range(3))}"
email = f'{u}@objective-pet.app'
req = urllib.request.Request(URL+'/auth/v1/admin/users', data=json.dumps({'email': email, 'password': pw, 'email_confirm': True}).encode(), headers={'apikey':SVC,'Authorization':'Bearer '+SVC,'Content-Type':'application/json'})
try: uid = json.load(urllib.request.urlopen(req))['id']
except urllib.error.HTTPError as e: raise SystemExit(e.read().decode())
q = lambda v: 'null' if v is None else "'" + str(v).replace("'", "''") + "'"
sql = f"insert into pet_profiles(id,role,display_name,exercises_per_week,start_date,placement_required) values ('{uid}','{role}',{q(name)},5,{q(start)},{'true' if placement else 'false'});"
if role == 'student': sql += f" update pet_settings set student_id = coalesce(student_id, '{uid}') where id = 1;"
open('/tmp/mku.sql','w').write(sql); out = subprocess.run(['./tools/sbq.sh','/tmp/mku.sql'],capture_output=True,text=True).stdout; os.remove('/tmp/mku.sql')
if 'error' in out.lower(): raise SystemExit('profile insert failed: ' + out)
path = '/home/box/private/objective-pet.txt'
new = not os.path.exists(path)
with open(path,'a') as f:
    if new: f.write("Objective PET - app logins\nApp: https://lalo0790.github.io/objective-pet/\n(Usernames map to <user>@objective-pet.app in Supabase Auth, same project as objective-ielts / objective-ket / objective-first; tables prefixed pet_; signups disabled.)\n")
    label = 'Teacher login ' if role == 'teacher' else 'Student login '
    extra = '; same password as KET user ' + reuse if reuse else ''
    if role == 'student': extra += f"; start_date {start or 'default'}; placement test {'required on first login' if placement else 'off'}"
    f.write(f"\n{name} (alta {datetime.date.today().isoformat()})\n{label} -> user: {u}     password: {pw}\n(Email: {email}{extra}.)\n")
os.chmod(path, 0o600)
if role == 'student':
    p2 = f'/home/box/private/objective-pet-{u}.txt'
    with open(p2,'w') as f:
        f.write(f"Objective PET - acceso de {name}\nApp: https://lalo0790.github.io/objective-pet/\nStudent login  -> user: {u}     password: {pw}\n(Email: {email}; start_date {start or 'default'}, 5 ejercicios lun–vie; placement test {'required on first login' if placement else 'off'}.)\n")
    os.chmod(p2, 0o600)
print('ok', u, role)
