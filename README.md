# Objective PET
Weekly Cambridge **B1 Preliminary (PET)** training by Teacher Lalo (Eduardo García). Every student has **5 exercises a week (15–20 min each)**, Monday to Friday, and a teacher review every **Friday**.
- Static app (no build) → GitHub Pages: https://lalo0790.github.io/objective-pet/. Same architecture, look and security model as `objective-ket` / `objective-first`.
- Backend: the same Supabase project, own tables (`pet_profiles`, `pet_settings`, `pet_submissions`, `pet_item_feedback`, `pet_weekly_reviews`), private storage bucket (`pet-speaking`) and RLS. See `sql/schema.sql`.
- Logins: `/home/box/private/objective-pet.txt` (never commit). Usernames map to `<user>@objective-pet.app`. Teacher: `lalo` (same password as KET `eduardo`).
- New user: `python3 tools/mkuser.py <user> "<Name>" <student|teacher> [start_date] [--reuse-ket <ket_user>] [--no-placement]` (password never printed; students also get `/home/box/private/objective-pet-<user>.txt`).
- Placement test (`placement.js`): 40 original multiple-choice questions, A2 → B1+, four parts. `pet_profiles.placement_required = true` (default) blocks the exercises until it is finished; result saved in `pet_submissions` with `task_id = 'placement'` and shown on the teacher panel and in Progreso.
- Plan: `content/weekN.js` (weeks 1–4 written; `ROADMAP` in `plan.js` lists the rest). Slots a Reading & Writing · b Listening · c Speaking & Words · d Reading · e Writing & Words. All task types follow the real B1 Preliminary parts: Reading 1–6 (`signs`, `match`, `mcq`, `gapsent`, `cloze`, `open`), Writing 1 email (`write` + `mail`) and 2 article/story (`write`), Listening 1–4 (`lmcq`, `lgap`), Speaking 1–4 (`speak` with `qs`, `photo`, `options`). All texts are original.
- Listening audio: `python3 tools/gen_audio.py` (edge-tts neural voices, scripts live in the content files; each recording plays twice like the exam).
- Speaking photos: `img/` (generated illustrations, no real people).
- Checks: `node tools/validate.mjs` · `python3 tools/test_rls.py` · `python3 tools/test_e2e.py [url]` (uses a temporary test student, then removes it).
