#!/usr/bin/env python3
"""Đội AI agent của C1 Studio (chạy trên GitHub Actions, workflow ai-team.yml).

  1. Điều phối  — xem web còn thiếu gì (chương học phần đang "planned", cấp học ít tình huống),
                  tránh trùng với hàng chờ, giao việc.
  2. Tìm kiếm   — Gemini + Google Search: ghi chú nghiên cứu ngắn kèm nguồn thật (đường link).
  3. Soạn       — Gemini viết chương học phần song ngữ / tình huống lớp học theo đúng khuôn của web.
  4. Thẩm định  — máy kiểm định dạng (validate_content.py / luật tình huống) + một model KHÁC qua OpenRouter
                  chấm chéo (độ chính xác, sư phạm, ngôn ngữ, phù hợp Việt Nam, nguồn). Chưa đạt → Soạn sửa, tối đa 2 vòng.
  5. Hàng chờ   — mục đạt được gửi vào Supabase (spa_content_queue, trạng thái pending) qua hàm spa-queue-ingest,
                  xác thực bằng mã OIDC của GitHub. Admin duyệt trong Quản trị › Hàng chờ AI rồi mới hiện cho học viên.

Không commit gì vào kho. Chỉ dùng thư viện chuẩn của Python.
Biến môi trường: GEMINI_API_KEY, OPENROUTER_API_KEY, OPENROUTER_MODELS (tùy chọn), GEMINI_MODEL (tùy chọn),
                 CHAPTERS (mặc định 1), SCENARIOS (mặc định 3), DRY_RUN=1 (không gửi vào hàng chờ).
"""
import json, os, re, sys, time, urllib.request, urllib.error, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import gemini_generate as G  # dùng lại: gọi model, chọn model, đọc/ghi nội dung, chạy validator

INGEST = 'https://bwjfiricclbioomatlsx.supabase.co/functions/v1/spa-queue-ingest'
N_CH = int(os.environ.get('CHAPTERS') or '1')
N_SC = int(os.environ.get('SCENARIOS') or '3')
DRY = os.environ.get('DRY_RUN') == '1'
LEVELS = {'c1': 'Tiểu học (lớp 3–5)', 'c2': 'THCS (lớp 6–9)', 'c3': 'THPT (lớp 10–12)', 'uni': 'Đại học / lớp C1 học thuật'}
LOG = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s); LOG.append(s[:300])

# ---------- Hàng chờ (OIDC) ----------
def oidc():
    """Mã OIDC chỉ sống vài phút — xin mã mới cho mỗi lần gọi hàng chờ."""
    url, bearer = os.environ.get('ACTIONS_ID_TOKEN_REQUEST_URL'), os.environ.get('ACTIONS_ID_TOKEN_REQUEST_TOKEN')
    if not url: raise RuntimeError('Không có mã OIDC (workflow cần "permissions: id-token: write").')
    req = urllib.request.Request(url + '&audience=c1-studio-queue', headers={'Authorization': f'Bearer {bearer}'})
    with urllib.request.urlopen(req, timeout=30) as r: return json.loads(r.read())['value']
def queue(method, body=None):
    req = urllib.request.Request(INGEST, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={'Authorization': f'Bearer {oidc()}', 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'Hàng chờ báo lỗi HTTP {e.code}: {e.read().decode(errors="ignore")[:300]}')

# ---------- Agent 2: Tìm kiếm (Gemini + Google Search) ----------
def resolve(u):
    try:
        req = urllib.request.Request(u, method='HEAD', headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as r: return r.geturl()
    except Exception:
        return u
def research(topic, brief):
    if not G.KEY: return '', []
    models = [m for m in G.MODELS if not m.startswith('or:')] or ['gemini-flash-latest']
    prompt = f"""You are the RESEARCH agent of a team that builds a study website for Vietnamese pre-service English teachers.
Topic: {topic}
Brief: {brief}
Use Google Search. Prefer authoritative or openly published sources: peer-reviewed articles, university pages, British Council TeachingEnglish,
Cambridge English, Council of Europe (CEFR), Vietnam's Ministry of Education and Training (2018 general education programme for English), ERIC.
Write concise research notes in English (500–800 words): key concepts and definitions with who proposed them, current evidence,
typical classroom practice, issues specific to Vietnamese schools (class size, exams, textbooks such as Global Success), and common misconceptions.
Attribute claims to their sources in the text. Do NOT copy long passages; paraphrase. No JSON."""
    tries = [(m, k) for k in range(3) for m in models[:4]]  # 3 vòng qua tối đa 4 model, nghỉ dần khi quá tải
    for i, (m, k) in enumerate(tries):
        if k and i % min(4, len(models)) == 0: time.sleep(60 * k)
        try:
            d = G.http('POST', f'{G.API}/models/{m}:generateContent', {
                'contents': [{'role': 'user', 'parts': [{'text': prompt}]}],
                'tools': [{'google_search': {}}], 'generationConfig': {'temperature': 0.3}}, timeout=300)
            cand = d['candidates'][0]
            notes = ''.join(p.get('text', '') for p in cand['content']['parts'] if not p.get('thought'))
            chunks = (cand.get('groundingMetadata') or {}).get('groundingChunks') or []
            srcs, seen = [], set()
            for c in chunks:
                w = c.get('web') or {}
                if not w.get('uri'): continue
                u = resolve(w['uri'])
                if u in seen: continue
                seen.add(u); srcs.append({'title': (w.get('title') or u)[:200], 'url': u})
            log(f'  [tìm kiếm] {m}: {len(notes)} ký tự, {len(srcs)} nguồn')
            if notes: return notes, srcs[:12]
        except Exception as e:
            log(f'  [tìm kiếm] {m} lỗi: {str(e)[:120]}')
            if '404' in str(e): models = [x for x in models if x != m] or models
    return '', []

# ---------- Agent 4: Thẩm định chéo ----------
REVIEW_SYS = """You are the REVIEW agent: a strict academic reviewer in English Language Teacher Education (TESOL) who also checks Vietnamese translation quality.
You did NOT write the material. Judge it honestly; do not rewrite it. Output ONLY JSON:
{"scores":{"accuracy":1-5,"pedagogy":1-5,"language":1-5,"vietnam_fit":1-5,"sources":1-5},"verdict":"pass"|"revise",
 "issues":["specific, actionable problems in English"],"summary_vi":"2–3 câu nhận xét tiếng Việt cho admin"}
accuracy = factual/theoretical correctness and correct attribution; pedagogy = usefulness for future teachers; language = English and Vietnamese quality;
vietnam_fit = realistic for Vietnamese schools; sources = claims supported by real, relevant sources (penalise invented references).
verdict "pass" only if every score is at least 4 and there are no factual errors."""
def reviewers():
    rs = [m for m in G.or_candidates() if not re.search(r'gemini|google/', m)] if G.OR_KEY else []  # khác họ model với người soạn
    if not rs: rs = [m for m in G.MODELS if not m.startswith('or:')][1:2]  # dự phòng: một model Gemini khác người soạn
    return rs
def review(kind, obj, sources, notes):
    msg = f"""Material type: {kind}
Research notes the writer received (may be incomplete): {notes[:5000]}
Sources found by the research agent: {json.dumps(sources, ensure_ascii=False)}
MATERIAL (JSON):
{json.dumps(obj, ensure_ascii=False)[:60000]}"""
    for m in REVIEWERS:
        try:
            r = G.parse_json(G.call(m, REVIEW_SYS, msg))
            sc = r.get('scores') or {}
            ok = r.get('verdict') == 'pass' and all(int(sc.get(k, 0)) >= 4 for k in ('accuracy', 'pedagogy', 'language', 'vietnam_fit', 'sources'))
            r['model'] = m; r['passed'] = ok
            log(f'  [thẩm định] {m}: {"ĐẠT" if ok else "CHƯA ĐẠT"} {sc}')
            return r
        except Exception as e:
            log(f'  [thẩm định] {m} lỗi: {str(e)[:160]}')
    return None

# ---------- Chương học phần ----------
def chapter_tasks(taken):
    cat = G.rd('courses/catalog.json'); out = []
    for c in sorted(cat['courses'], key=lambda c: sum(1 for ch in c['chapters'] if ch.get('status') != 'planned')):
        for ch in c['chapters']:
            if ch.get('status') == 'planned' and (c['id'], ch['id']) not in taken:
                out.append((c, ch)); break
    return out
def check_chapter(course, chm, obj):
    """Ghi tạm vào kho để chạy validator rồi trả lại nguyên trạng."""
    rel = f"courses/{course['id']}/{chm['id']}.json"; p = os.path.join(G.C, rel)
    cat_p = os.path.join(G.C, 'courses', 'catalog.json'); bak = cat_p + '.bak'
    shutil.copy(cat_p, bak); existed = os.path.exists(p)
    try:
        G.wr(rel, obj)
        cat = G.rd('courses/catalog.json')
        for c in cat['courses']:
            for ch in c['chapters']:
                if c['id'] == course['id'] and ch['id'] == chm['id']: ch['status'] = 'new'
        G.wr('courses/catalog.json', cat)
        errs, warns = G.validate()
        return G.mine(errs, rel) + G.mine(warns, rel)
    finally:
        shutil.move(bak, cat_p)
        if not existed and os.path.exists(p): os.remove(p)
def make_chapter(course, chm):
    log(f"- Chương: {course['id']}/{chm['id']} {chm['title_en']}")
    notes, srcs = research(f"{chm['title_en']} (course: {course['title_en']})", 'University chapter for pre-service EFL teachers in Vietnam.')
    if len(srcs) < 2:
        log('  BỎ: chưa tìm được đủ nguồn (cần ít nhất 2) — để lần chạy sau'); return None
    ex_c = next(c for c in G.rd('courses/catalog.json')['courses'] for ch in c['chapters'] if ch.get('status') != 'planned')
    ex_ch = next(ch for ch in ex_c['chapters'] if ch.get('status') != 'planned')
    example = G.rd(f"courses/{ex_c['id']}/{ex_ch['id']}.json")
    outline = [f"{ch['id']}: {ch['title_en']}" for ch in course['chapters']]
    base = f"""You are the WRITING agent. Write chapter "{chm['id']}" of the university course "{course['title_en']}" ({course['title_vi']}) for Vietnamese pre-service English teachers.
Chapter title: "{chm['title_en']}" / "{chm['title_vi']}". Course outline (stay within this chapter's scope): {json.dumps(outline, ensure_ascii=False)}
RESEARCH NOTES from the research agent (use them; attribute ideas; paraphrase, never copy):
{notes or '(none — rely on standard, verifiable textbooks only)'}
WEB SOURCES found (you may cite them in "refs" as "Title. URL"): {json.dumps(srcs, ensure_ascii=False)}
Course textbooks (cite only real works you are certain exist): {json.dumps(course.get('sources', []), ensure_ascii=False)}
Fully bilingual: every section complete in English AND Vietnamese. Include vn_notes (classroom applications in Vietnam), key terms,
at least 8 quiz questions with EN+VI explanations and balanced answer positions. Set "title_en" and "title_vi" exactly as given.
EXAMPLE CHAPTER (schema reference — copy the structure, never the content):
{json.dumps(example, ensure_ascii=False)}
VALIDATOR SOURCE (zero errors and zero warnings required):
{G.raw('tools/validate_content.py')}"""
    fix, obj, rv = None, None, None
    for rnd in range(1, 4):
        msg = base if not fix else base + "\n\nRevise your previous chapter. Return the FULL corrected JSON. Problems to fix:\n- " + '\n- '.join(fix[:30]) + "\n\nPrevious version:\n" + json.dumps(obj, ensure_ascii=False)[:60000]
        try: obj = G.ask(G.SYSTEM, msg)
        except Exception as e: log('  [soạn] bỏ:', str(e)[:200]); return None
        obj['title_en'], obj['title_vi'] = chm['title_en'], chm['title_vi']
        bad = check_chapter(course, chm, obj)
        if bad: log(f'  [máy kiểm] vòng {rnd}: {len(bad)} lỗi, ví dụ {bad[0][:140]}'); fix = bad; continue
        rv = review('university course chapter (bilingual EN/VI)', obj, srcs, notes)
        if rv is None: log('  [thẩm định] không gọi được model chấm chéo — bỏ để an toàn'); return None
        if rv['passed']: break
        fix = rv.get('issues') or ['Reviewer asked for revision.']
    if not rv or not rv.get('passed'): log('  BỎ: chưa qua thẩm định sau 3 vòng'); return None
    return {'kind': 'chapter', 'title': f"{course['title_vi']} · {chm['title_vi']}", 'target': {'course': course['id'], 'chapter': chm['id']},
            'payload': obj, 'sources': srcs, 'review': rv}

# ---------- Tình huống lớp học (Phòng giả lập) ----------
SC_KEYS = ['level', 'skill', 'model', 'title', 'desc', 'student', 'keywords', 'tip', 'sample', 'rubric']
def check_scenario(s):
    bad = []
    for k in SC_KEYS:
        if not s.get(k): bad.append(f'missing field "{k}"')
    if s.get('level') not in LEVELS: bad.append('level must be one of c1, c2, c3, uni')
    kw = s.get('keywords') or []
    if not (6 <= len(kw) <= 14): bad.append('keywords: 6–14 items')
    if any((not isinstance(k, str)) or len(k.split()) > 2 or k != k.lower() for k in kw): bad.append('keywords: lowercase English, 1–2 words each')
    sample = str(s.get('sample', ''))
    if not (30 <= len(sample.split()) <= 120): bad.append('sample: 30–120 English words of teacher talk')
    if re.search(r'[ăâđêôơưạảãáàặẳẵắằậẩẫấầẹẻẽéèệểễếềịỉĩíìọỏõóòộổỗốồợởỡớờụủũúùựửữứừỵỷỹýỳ]', sample.lower()): bad.append('sample must be English teacher talk (no Vietnamese)')
    if len(str(s.get('desc', '')).split()) < 25: bad.append('desc: at least 25 words (class, problem, objective)')
    rb = s.get('rubric') or []
    if not (3 <= len(rb) <= 5) or any(not (isinstance(r, dict) and r.get('vi') and r.get('en')) for r in rb): bad.append('rubric: 3–5 items with "en" and "vi"')
    if re.search(r'<[^>]+>', json.dumps(s, ensure_ascii=False)): bad.append('no HTML tags; use **bold** for emphasis')
    return bad
def existing_scenario_titles():
    src = open(os.path.join(G.ROOT, 'index.html'), encoding='utf-8').read()
    block = src[src.find('const MT_SCENARIOS'):src.find('let mtLvl')]
    pos = sorted((m.start(), m.group(1)) for m in re.finditer(r'\n\s{6}(c1|c2|c3|uni): \[', block))
    counts = {k: 0 for k in LEVELS}
    for i, (a, k) in enumerate(pos):
        b = pos[i + 1][0] if i + 1 < len(pos) else len(block)
        counts[k] = len(re.findall(r'\btitle:', block[a:b]))
    return re.findall(r"title: '([^']+)'", block), counts
SC_SYS = """You are the WRITING agent for realistic classroom scenarios used by Vietnamese pre-service English teachers in a teaching simulator.
Output ONLY one JSON object with keys: level, skill, model, title, desc, student, keywords, tip, sample, rubric.
- title, desc, student, tip and rubric[].vi in Vietnamese; sample, keywords and rubric[].en in English.
- desc: the class (grade, size, level, textbook unit if relevant), the concrete problem happening now, and the lesson objective (2–4 sentences).
- student: what one student says or does, as a short quote, starting with **Học sinh:**
- model: the teaching technique the trainee should use (e.g. TPR & Modeling, CCQs, ICQs, Think-Pair-Share, Recast, Scaffolding, PPP, TBLT).
- keywords: 6–14 lowercase English classroom-language words/short phrases a good response would contain.
- sample: model teacher talk in English, 30–120 words, exactly what the teacher would say.
- tip: one pedagogical tip in Vietnamese, citing the principle behind it.
- rubric: 3–5 criteria {"en": "...", "vi": "..."} to judge the trainee's answer.
Use **bold** for emphasis; no HTML. The scenario must be realistic for Vietnamese public schools or universities and grounded in the research notes."""
def make_scenario(level, taken_titles):
    log(f'- Tình huống: {LEVELS[level]}')
    try:
        plan = G.ask('You are the COORDINATOR agent. Output only JSON {"topic": "...", "skill": "...", "why": "..."}.',
                     f"Propose ONE new, realistic classroom-management or teaching problem for an English class at level {LEVELS[level]} in Vietnam "
                     f"that is NOT similar to these existing scenario titles: {json.dumps(taken_titles[-80:], ensure_ascii=False)}. "
                     "Choose from varied skills: vocabulary, grammar, speaking, listening, reading, writing, pronunciation, classroom management, mixed-ability, assessment.")
    except Exception as e: log('  [điều phối] lỗi:', str(e)[:200]); return None
    topic = plan.get('topic', '')
    notes, srcs = research(topic, f'Classroom scenario for {LEVELS[level]} in Vietnam; find evidence-based techniques and typical student behaviour.')
    base = f"Level: {level} ({LEVELS[level]}). Topic chosen by the coordinator: {topic} (skill: {plan.get('skill', '')}).\nRESEARCH NOTES:\n{notes or '(none)'}\nSOURCES: {json.dumps(srcs, ensure_ascii=False)}"
    fix, obj, rv = None, None, None
    for rnd in range(1, 4):
        msg = base if not fix else base + "\n\nRevise. Return the FULL corrected JSON. Problems:\n- " + '\n- '.join(fix[:20]) + "\nPrevious:\n" + json.dumps(obj, ensure_ascii=False)
        try: obj = G.ask(SC_SYS, msg)
        except Exception as e: log('  [soạn] bỏ:', str(e)[:200]); return None
        obj['level'] = level
        if isinstance(obj.get('keywords'), list):
            kws = [re.sub(r"[^a-z' -]", '', str(k).strip().lower()).strip() for k in obj['keywords']]
            short = [k for k in kws if k and len(k.split()) <= 2]
            obj['keywords'] = list(dict.fromkeys(short if len(short) >= 6 else kws))[:14]
        bad = check_scenario(obj)
        if obj.get('title') in taken_titles: bad.append('title duplicates an existing scenario')
        if bad: log(f'  [máy kiểm] vòng {rnd}: {bad[:3]}'); fix = bad; continue
        rv = review('classroom teaching scenario for a simulator', obj, srcs, notes)
        if rv is None: log('  [thẩm định] không gọi được model chấm chéo — bỏ để an toàn'); return None
        if rv['passed']: break
        fix = rv.get('issues') or ['Reviewer asked for revision.']
    if not rv or not rv.get('passed'): log('  BỎ: chưa qua thẩm định'); return None
    if not srcs: rv['no_sources'] = True
    return {'kind': 'scenario', 'title': obj['title'], 'target': {'level': level}, 'payload': obj, 'sources': srcs, 'review': rv}

# ---------- Agent 1: Điều phối ----------
def main():
    global REVIEWERS
    if not G.KEY and not G.OR_KEY: sys.exit('Thiếu GEMINI_API_KEY / OPENROUTER_API_KEY trong GitHub Secrets.')
    G.MODELS = G.candidates() + G.or_candidates()
    REVIEWERS = reviewers()
    log(f'Người soạn: {G.MODELS[:3]} · Người thẩm định: {REVIEWERS[:3]}')
    have = [] if DRY else queue('GET').get('items', [])
    taken_ch = {(i['target'].get('course'), i['target'].get('chapter')) for i in have if i['kind'] == 'chapter' and i['status'] != 'rejected'}
    sc_titles, sc_counts = existing_scenario_titles()
    for i in have:
        if i['kind'] == 'scenario' and i['status'] != 'rejected':
            sc_titles.append(i['title']); lv = (i.get('target') or {}).get('level')
            if lv in sc_counts: sc_counts[lv] += 1
    done = []
    for course, chm in chapter_tasks(taken_ch)[:N_CH]:
        item = make_chapter(course, chm)
        if item: done.append(item)
    for _ in range(N_SC):
        lv = min(sc_counts, key=sc_counts.get)
        item = make_scenario(lv, sc_titles)
        sc_counts[lv] += 1
        if item: done.append(item); sc_titles.append(item['title'])
    summary = []
    for item in done:
        item['agent_log'] = LOG[-40:]
        if DRY:
            summary.append(f"- (thử) {item['kind']}: {item['title']}"); continue
        try:
            r = queue('POST', item); summary.append(f"- {item['kind']}: {item['title']} → hàng chờ ({r.get('id')})")
        except Exception as e:
            summary.append(f"- LỖI gửi {item['title']}: {str(e)[:300]}")
    with open(os.path.join(G.ROOT, '.ai_team_out.json'), 'w', encoding='utf-8') as f: json.dump(done, f, ensure_ascii=False)
    text = '\n'.join(summary) or '- Không có mục nào qua thẩm định lần này.'
    print('\nKẾT QUẢ:\n' + text)
    with open(os.path.join(G.ROOT, '.ai_team_summary.txt'), 'w', encoding='utf-8') as f: f.write(text)

REVIEWERS = []
if __name__ == '__main__':
    main()
