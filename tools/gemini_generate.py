#!/usr/bin/env python3
"""Tự tạo nội dung mới bằng Gemini, dự phòng OpenRouter (chạy hằng ngày trên GitHub Actions).

Mỗi lần chạy: 1 bộ đề tổng (trọn 4 kỹ năng) + 1 đề lẻ một kỹ năng + 2 chương học phần.
Kỳ thi xoay vòng theo ngày: hôm nay bộ tổng IELTS + đề lẻ Cambridge, hôm sau ngược lại.
Đề lẻ xoay Nghe → Đọc → Viết → Nói theo loại đang thiếu nhiều nhất.
Mọi bài phải qua tools/validate_content.py với 0 lỗi; bài nào không qua sau MAX_TRIES lần sửa thì bỏ,
không đụng vào nội dung cũ. Chỉ dùng thư viện chuẩn của Python.

Biến môi trường:
  GEMINI_API_KEY      khóa Google AI Studio (GitHub Secrets)        — cần ít nhất một trong hai khóa
  OPENROUTER_API_KEY  khóa openrouter.ai (GitHub Secrets)           — dùng khi Gemini hết lượt/lỗi
  GEMINI_MODEL        (tùy chọn) ép một model Gemini; bỏ trống thì tự chọn bản mới nhất
  OPENROUTER_MODELS   (tùy chọn) danh sách model OpenRouter, cách nhau bằng dấu phẩy;
                      bỏ trống thì tự chọn các model MIỄN PHÍ (":free") có ngữ cảnh lớn
  FULL_SETS  mặc định 1   SINGLE_TESTS  mặc định 1   CHAPTERS  mặc định 2   MAX_TRIES  mặc định 3
"""
import json, os, re, subprocess, sys, time, datetime, urllib.request, urllib.error

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
C = os.path.join(ROOT, 'content')
API = 'https://generativelanguage.googleapis.com/v1beta'
KEY = os.environ.get('GEMINI_API_KEY', '').strip()
OR_KEY = os.environ.get('OPENROUTER_API_KEY', '').strip()
OR_API = 'https://openrouter.ai/api/v1'
FULL_SETS = int(os.environ.get('FULL_SETS') or '1')
SINGLE_TESTS = int(os.environ.get('SINGLE_TESTS') or '1')
CHAPTERS = int(os.environ.get('CHAPTERS') or '2')
EXAM_ONLY = (os.environ.get('EXAM_ONLY') or '').strip()  # 'ielts' | 'cambridge' | '' (cả hai)
MAX_TRIES = int(os.environ.get('MAX_TRIES', '3'))
TODAY = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime('%Y-%m-%d')
# Mục tiêu mỗi kỳ thi (IELTS, Cambridge): 30 bộ đề tổng + 30 đề lẻ cho MỖI kỹ năng
TARGET = {'full': 30, 'listening': 30, 'reading': 30, 'writing': 30, 'speaking': 30}
KIND_VI = {'full': 'trọn bộ', 'listening': 'Listening', 'reading': 'Reading', 'writing': 'Writing', 'speaking': 'Speaking'}

def rd(rel):
    with open(os.path.join(C, rel), encoding='utf-8') as f: return json.load(f)
def wr(rel, obj):
    p = os.path.join(C, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f: json.dump(obj, f, ensure_ascii=False, indent=1)
def raw(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as f: return f.read()

# ---------------- Gemini ----------------
def http(method, url, body=None, timeout=900, headers=None):
    h = headers or {'x-goog-api-key': KEY}
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={'Content-Type': 'application/json', **h})
    with urllib.request.urlopen(req, timeout=timeout) as r: return json.loads(r.read())

def candidates():
    if not KEY: return []
    if os.environ.get('GEMINI_MODEL'): return [os.environ['GEMINI_MODEL'].strip()]
    names = []
    tok = ''
    while True:
        d = http('GET', f'{API}/models?pageSize=200' + (f'&pageToken={tok}' if tok else ''))
        for m in d.get('models', []):
            n = m['name'].split('/')[-1]
            if 'generateContent' not in m.get('supportedGenerationMethods', []): continue
            if not n.startswith('gemini-') or re.search(r'lite|tts|image|live|embed|audio|banana|vision|learnlm|robotics|computer', n): continue
            if m.get('outputTokenLimit', 0) < 30000: continue
            names.append(n)
        tok = d.get('nextPageToken')
        if not tok: break
    def score(n):
        v = re.search(r'gemini-(\d+(?:\.\d+)?)', n); v = float(v.group(1)) if v else 0
        return (v, 'pro' in n, 'preview' not in n and 'exp' not in n, -len(n))
    names = sorted(set(names), key=score, reverse=True)
    # ưu tiên bản ổn định mới nhất; giữ thêm vài lựa chọn dự phòng khi gặp giới hạn gói miễn phí
    return names[:6]

OR_HDR = lambda: {'Authorization': f'Bearer {OR_KEY}', 'HTTP-Referer': 'https://ielts-c1-supham-studio.vercel.app', 'X-Title': 'IELTS C1 Supham Studio'}
def or_candidates():
    if not OR_KEY: return []
    if os.environ.get('OPENROUTER_MODELS', '').strip():
        return ['or:' + m.strip() for m in os.environ['OPENROUTER_MODELS'].split(',') if m.strip()]
    d = http('GET', f'{OR_API}/models', headers=OR_HDR(), timeout=60)
    free = []
    for m in d.get('data', []):
        pr = m.get('pricing') or {}
        if not m['id'].endswith(':free') or str(pr.get('prompt', '1')) not in ('0', '0.0'): continue
        if (m.get('context_length') or 0) < 100000: continue
        if re.search(r'vision|-vl|coder|embed|guard|audio|image', m['id']): continue
        size = re.search(r'(\d+)b', m['id'].lower()); size = int(size.group(1)) if size else 0
        fav = bool(re.search(r'deepseek|qwen|gemini|llama-4|gpt-oss|kimi|glm', m['id']))
        free.append((fav, size, m.get('context_length') or 0, m['id']))
    free.sort(reverse=True)
    return ['or:' + x[3] for x in free[:5]]

def call(model, system, user):
    if model.startswith('or:'):
        d = http('POST', f'{OR_API}/chat/completions', {
            'model': model[3:], 'temperature': 0.7, 'max_tokens': 60000,
            'response_format': {'type': 'json_object'},
            'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]}, headers=OR_HDR())
        if 'error' in d: raise urllib.error.HTTPError(model, int(d['error'].get('code') or 500) if str(d['error'].get('code', '')).isdigit() else 500, str(d['error'])[:300], {}, None)
        return d['choices'][0]['message']['content'] or ''
    d = http('POST', f'{API}/models/{model}:generateContent', {
        'systemInstruction': {'parts': [{'text': system}]},
        'contents': [{'role': 'user', 'parts': [{'text': user}]}],
        'generationConfig': {'responseMimeType': 'application/json', 'temperature': 0.7, 'maxOutputTokens': 65536}})
    parts = d['candidates'][0]['content']['parts']
    return ''.join(p.get('text', '') for p in parts if not p.get('thought'))

def parse_json(txt):
    txt = re.sub(r'^```(?:json)?\s*|\s*```$', '', txt.strip())
    try: return json.loads(txt)
    except json.JSONDecodeError:
        i, j = txt.find('{'), txt.rfind('}')
        return json.loads(txt[i:j + 1])

MODELS = []
USED = set()
def ask(system, user):
    global MODELS
    last = None
    for model in list(MODELS):
        for attempt in range(3):
            try:
                txt = call(model, system, user)
                print(f'    model {model}: {len(txt)} ký tự')
                obj = parse_json(txt); USED.add(model); return obj
            except urllib.error.HTTPError as e:
                try: msg = e.read().decode(errors='ignore')[:300]
                except Exception: msg = str(e.msg)[:300]
                last = f'{model} HTTP {e.code}: {msg}'; print('   ', last)
                if e.code in (400, 401, 402, 403, 404): MODELS = [m for m in MODELS if m != model]; break  # không dùng được / hết tiền
                if e.code == 429 and attempt == 2: MODELS = [m for m in MODELS if m != model]  # hết lượt hôm nay → sang model sau
                time.sleep(30 * (attempt + 1))
            except (json.JSONDecodeError, KeyError, IndexError, TypeError, ValueError) as e:
                last = f'{model}: trả về không phải JSON hợp lệ ({e})'; print('   ', last); break
            except Exception as e:
                last = f'{model}: {e}'; print('   ', last); time.sleep(20)
    raise RuntimeError(last or 'Không gọi được model nào')

# ---------------- kiểm tra ----------------
def validate():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'validate_content.py')], capture_output=True, text=True)
    lines = r.stdout.splitlines()
    return [l for l in lines if l.startswith('LỖI:')], [l for l in lines if l.startswith('CẢNH BÁO:')]

def mine(lines, needle): return [l for l in lines if needle in l]

SYSTEM = """You are a senior item writer for IELTS Academic and Cambridge C1 Advanced, and a university lecturer in English Language Teacher Education in Vietnam.
You write ORIGINAL exam-quality material (never copy published tests), with accurate answer keys and clear explanations.
Output ONLY one JSON object, exactly following the schema of the example you are given (same keys, same nesting, same item types).
All content must pass the validator source code you are given: continuous question numbering, valid answers for each item type,
gap-fill answers that appear verbatim in the script/passage and respect the word limit, Cambridge Part 4 key-word answers of 3–6 words
containing the key word, writing models above minWords, balanced answer letters (no letter used for more than half of a group),
explanations for every item. Bilingual fields must have full Vietnamese, not summaries."""

def used_titles(exam):
    out = []
    for m in rd('manifest.json')['tests']:
        if m['exam'] != exam: continue
        try: t = rd(m['file'])
        except Exception: continue
        for k in ('listening', 'reading'):
            for blk in (t.get(k, {}).get('parts') or t.get(k, {}).get('passages') or []):
                if blk.get('title'): out.append(blk['title'])
        for task in t.get('writing', {}).get('tasks', []):
            out.append(re.sub(r'\s+', ' ', str(task.get('prompt', '')))[:90])
    return out

def next_test(exam, taken, kinds):
    man = rd('manifest.json')['tests']
    have = {k: sum(1 for m in man if m['exam'] == exam and m['kind'] == k and not m.get('collection')) for k in TARGET}
    for k in taken: have[k] += 1
    kind = min(kinds, key=lambda k: (have[k] / TARGET[k], list(TARGET).index(k)))
    prefix = 'ielts' if exam == 'ielts' else 'cam'
    n = 1
    ids = {m['id'] for m in man}
    while f'{prefix}-{kind}-{n:02d}' in ids or os.path.exists(os.path.join(C, 'tests', f'{prefix}-{kind}-{n:02d}.json')): n += 1
    tid = f'{prefix}-{kind}-{n:02d}'
    ex = next((m for m in man if m['exam'] == exam and m['kind'] == kind and not m.get('collection')), None) or next(m for m in man if m['exam'] == exam and m['kind'] == 'full')
    stages = [m['stage'] for m in man if m['exam'] == exam]
    stage = min((1, 2, 3), key=lambda s: stages.count(s))
    return kind, tid, ex, stage

def make_test(exam, taken, kinds):
    kind, tid, ex, stage = next_test(exam, taken, kinds)
    example = rd(ex['file'])
    if ex['kind'] != kind:  # chưa có mẫu riêng cho kỹ năng này: lấy phần tương ứng của đề trọn bộ
        example = {'id': example['id'], 'exam': example['exam'], 'title': example['title'], kind: example[kind]}
    exam_name = 'IELTS Academic' if exam == 'ielts' else 'Cambridge C1 Advanced'
    title = f"{'IELTS' if exam == 'ielts' else 'C1 Advanced'} {KIND_VI[kind] if kind != 'full' else 'Practice'} Test {tid[-2:]}".replace('trọn bộ ', '')
    level = {1: 'Band 5.5–6.5' if exam == 'ielts' else 'B2 → B2+', 2: 'Band 6.5–7.0' if exam == 'ielts' else 'B2+ → C1', 3: 'Band 7.0–8.0' if exam == 'ielts' else 'C1'}[stage]
    meta = {'id': tid, 'exam': exam, 'kind': kind, 'title': title, 'level': level, 'stage': stage,
            'file': f'tests/{tid}.json', 'added': TODAY, 'status': 'new', 'source': 'gemini'}
    print(f'- {tid} ({exam_name}, {kind}, chặng {stage})')
    user = f"""Write a NEW {exam_name} {'full test (all four papers)' if kind == 'full' else kind + ' test (only the "' + kind + '" section)'}.
Difficulty: roadmap stage {stage} ({level}). Set "id": "{tid}", "exam": "{exam}", "title": "{title}".
Use fresh topics; do NOT reuse these existing topics/titles: {json.dumps(used_titles(exam), ensure_ascii=False)}

EXAMPLE (schema and quality reference — copy the structure, never the content):
{json.dumps(example, ensure_ascii=False)}

VALIDATOR SOURCE (your JSON must produce zero errors and zero warnings):
{raw('tools/validate_content.py')}"""
    prev_bad = None
    for attempt in range(1, MAX_TRIES + 1):
        msg = user if not prev_bad else user + f"\n\nYour previous attempt failed these checks; return the corrected FULL JSON:\n" + '\n'.join(prev_bad[:40])
        try: obj = ask(SYSTEM, msg)
        except Exception as e: print('    bỏ:', e); return None
        obj['id'], obj['exam'], obj['title'] = tid, exam, title
        wr(meta['file'], obj)
        man = rd('manifest.json'); man['tests'] = [m for m in man['tests'] if m['id'] != tid] + [meta]; man['updated'] = TODAY; wr('manifest.json', man)
        errs, warns = validate()
        bad = mine(errs, tid) + mine(warns, tid)
        other = [e for e in errs if tid not in e]
        if not bad and not other:
            print(f'    ĐẠT (lần {attempt})'); return meta
        prev_bad = bad + other; print(f'    lần {attempt}: {len(prev_bad)} lỗi/cảnh báo, ví dụ: {prev_bad[0][:150]}')
    # không đạt: gỡ hẳn
    man = rd('manifest.json'); man['tests'] = [m for m in man['tests'] if m['id'] != tid]; wr('manifest.json', man)
    os.remove(os.path.join(C, meta['file'])); print('    BỎ (không qua kiểm tra)'); return None

def next_chapter(skip):
    cat = rd('courses/catalog.json')
    best = None
    for c in cat['courses']:
        done = sum(1 for ch in c['chapters'] if ch.get('status') != 'planned')
        pend = [ch for ch in c['chapters'] if ch.get('status') == 'planned' and (c['id'], ch['id']) not in skip]
        if pend and (best is None or done < best[0]): best = (done, c, pend[0])
    return best and (best[1], best[2])

def make_chapter(skip):
    nx = next_chapter(skip)
    if not nx: return None
    course, chm = nx
    skip.add((course['id'], chm['id']))
    cat = rd('courses/catalog.json')
    ex_c = next(c for c in cat['courses'] for ch in c['chapters'] if ch.get('status') != 'planned')
    ex_ch = next(ch for ch in ex_c['chapters'] if ch.get('status') != 'planned')
    example = rd(f"courses/{ex_c['id']}/{ex_ch['id']}.json")
    outline = [f"{ch['id']}: {ch['title_en']}" for ch in course['chapters']]
    rel = f"courses/{course['id']}/{chm['id']}.json"
    print(f"- {course['id']}/{chm['id']} {chm['title_en']}")
    user = f"""Write chapter "{chm['id']}" of the university course "{course['title_en']}" ({course['title_vi']}) for Vietnamese pre-service English teachers.
Chapter title: "{chm['title_en']}" / "{chm['title_vi']}". Full course outline (stay within this chapter's scope): {json.dumps(outline, ensure_ascii=False)}
Course sources (cite only real, verifiable works; you may add other standard textbooks you are certain exist): {json.dumps(course.get('sources', []), ensure_ascii=False)}
Fully bilingual: every section has complete English AND complete Vietnamese (Vietnamese at least as detailed as English).
Include classroom applications for Vietnamese schools (vn_notes), key terms, at least 8 quiz questions with EN+VI explanations, balanced answer positions.
Set "title_en": "{chm['title_en']}", "title_vi": "{chm['title_vi']}".

EXAMPLE CHAPTER (schema and quality reference — copy the structure, never the content):
{json.dumps(example, ensure_ascii=False)}

VALIDATOR SOURCE (must produce zero errors and zero warnings for this chapter):
{raw('tools/validate_content.py')}"""
    prev_bad = None
    for attempt in range(1, MAX_TRIES + 1):
        msg = user if not prev_bad else user + "\n\nYour previous attempt failed these checks; return the corrected FULL JSON:\n" + '\n'.join(prev_bad[:40])
        try: obj = ask(SYSTEM, msg)
        except Exception as e: print('    bỏ:', e); return None
        obj['title_en'], obj['title_vi'] = chm['title_en'], chm['title_vi']
        wr(rel, obj)
        cat = rd('courses/catalog.json')
        for c in cat['courses']:
            if c['id'] == course['id']:
                for ch in c['chapters']:
                    if ch['id'] == chm['id']: ch['status'] = 'new'; ch['added'] = TODAY; ch['source'] = 'gemini'
        wr('courses/catalog.json', cat)
        errs, warns = validate()
        bad = mine(errs, rel) + mine(warns, rel)
        other = [e for e in errs if rel not in e]
        if not bad and not other:
            print(f'    ĐẠT (lần {attempt})'); return f"{course['title_vi']} – {chm['title_vi']}"
        prev_bad = bad + other; print(f'    lần {attempt}: {len(prev_bad)} lỗi/cảnh báo, ví dụ: {prev_bad[0][:150]}')
    cat = rd('courses/catalog.json')
    for c in cat['courses']:
        for ch in c['chapters']:
            if c['id'] == course['id'] and ch['id'] == chm['id']:
                ch['status'] = 'planned'; ch.pop('added', None); ch.pop('source', None)
    wr('courses/catalog.json', cat)
    os.remove(os.path.join(C, rel)); print('    BỎ (không qua kiểm tra)'); return None

def main():
    global MODELS
    if not KEY and not OR_KEY: sys.exit('Thiếu khóa: thêm GEMINI_API_KEY và/hoặc OPENROUTER_API_KEY trong Settings › Secrets and variables › Actions của kho GitHub.')
    errs, _ = validate()
    if errs: print('\n'.join(errs)); sys.exit('Nội dung hiện có đang lỗi — dừng để không chồng thêm lỗi.')
    MODELS = []
    for f in (candidates, or_candidates):
        try: MODELS += f()
        except Exception as e: print('Không lấy được danh sách model:', f.__name__, e)
    if not MODELS: sys.exit('Không tìm thấy model phù hợp với các khóa đã cấu hình.')
    print('Model dự kiến:', ', '.join(MODELS))
    done = []
    # Chọn việc theo chỗ còn thiếu nhiều nhất (so với mục tiêu) trên cả hai kỳ thi
    man = rd('manifest.json')['tests']
    have = {(e, k): sum(1 for m in man if m['exam'] == e and m['kind'] == k and not m.get('collection')) for e in ('ielts', 'cambridge') for k in TARGET}
    plan = []
    for _ in range(FULL_SETS):
        e = EXAM_ONLY if EXAM_ONLY in ('ielts', 'cambridge') else min(('ielts', 'cambridge'), key=lambda e: have[(e, 'full')])
        if have[(e, 'full')] >= TARGET['full']: break
        plan.append((e, ['full'])); have[(e, 'full')] += 1
    for _ in range(SINGLE_TESTS):
        e, k = min(((e, k) for e in ('ielts', 'cambridge') for k in ('listening', 'reading', 'writing', 'speaking')), key=lambda x: (have[x], x[1] != 'listening'))
        if have[(e, k)] >= TARGET[k]: break
        plan.append((e, [k])); have[(e, k)] += 1
    if not plan: print('Đã đủ mục tiêu đề cho cả hai kỳ thi — chỉ thêm chương học phần.')
    taken = {'ielts': [], 'cambridge': []}
    for exam, kinds in plan:
        m = make_test(exam, taken[exam], kinds)
        if m:
            taken[exam].append(m['kind'])
            done.append(f"{'Bộ đề tổng' if m['kind'] == 'full' else 'Đề lẻ'} {m['title']} (chặng {m['stage']})")
    skip = set()
    for _ in range(CHAPTERS):
        t = make_chapter(skip)
        if t: done.append(f'Chương {t}')
    summary = '\n'.join(f'- {x}' for x in done) or '- (hôm nay không có bài nào qua kiểm tra)'
    if USED: summary += '\n- Model đã dùng: ' + ', '.join(sorted(USED))
    print('\nĐÃ THÊM:\n' + summary)
    with open(os.path.join(ROOT, '.gemini_summary.txt'), 'w', encoding='utf-8') as f: f.write(summary)

if __name__ == '__main__':
    main()
