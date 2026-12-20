#!/usr/bin/env python3
"""Kiểm tra nội dung trong content/ trước khi đẩy lên.

Chạy:  python3 tools/validate_content.py
Thoát với mã 1 nếu có LỖI (error). CẢNH BÁO (warning) không chặn nhưng cần đọc.

Các kiểm tra chính:
  * manifest: file tồn tại, id khớp, id không trùng, chặng 1–3, ngày dạng YYYY-MM-DD
  * đánh số câu liền mạch (IELTS L/R 1–40, Cambridge Reading 1–56, Listening 1–30)
  * mỗi câu có đáp án hợp lệ với dạng câu và có giải thích
  * đáp án điền từ: phải xuất hiện trong bản ghi (Listening) hoặc bài đọc (Reading, khi đề yêu cầu lấy từ bài),
    và không vượt giới hạn số từ
  * Cambridge Part 4: có từ khóa, 3–6 từ
  * bài mẫu Writing đủ số từ tối thiểu
  * học phần: chương có nội dung đủ hai ngôn ngữ, câu ôn hợp lệ, có tài liệu tham khảo
"""
import json, os, re, sys
from collections import Counter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content')
errors, warnings = [], []
def err(m): errors.append(m)
def warn(m): warnings.append(m)

def load(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as f:
        return json.load(f)

def norm(s):
    s = str(s).lower().replace('’', "'")
    s = re.sub(r'[*_`]', '', s)
    s = re.sub(r"[.,!?;:\"()\[\]—–-]", ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def words(s):
    w = str(s).strip().split()
    return len(w) + sum(1 for x in w if "'" in x or '’' in x)  # contractions count as two words

NUMBER_RE = re.compile(r'^[£$€]?\d[\d.,:/]*%?$')
def limit_ok(ans, limit):
    lim = (limit or '').upper()
    if not lim: return True
    m = re.search(r'(ONE|TWO|THREE|FOUR)\s+WORDS?', lim)
    if not m: return True
    n = {'ONE': 1, 'TWO': 2, 'THREE': 3, 'FOUR': 4}[m.group(1)]
    toks = str(ans).split()
    nums = [t for t in toks if NUMBER_RE.match(t)]
    wordtoks = [t for t in toks if not NUMBER_RE.match(t)]
    allow_num = 'NUMBER' in lim
    if allow_num:
        return len(wordtoks) <= n and len(nums) <= 1 or (len(toks) <= n)
    return len(toks) <= n

VALID = {'tfng': {'TRUE', 'FALSE', 'NOT GIVEN'}, 'ynng': {'YES', 'NO', 'NOT GIVEN'}}

def check_group(ctx, g, evidence, numbers, letters):
    t = g.get('type')
    if t not in {'mcq', 'multi', 'tfng', 'ynng', 'match', 'gap'}:
        err(f'{ctx}: dạng câu không hợp lệ "{t}"'); return
    for it in g.get('items', []):
        n = it.get('n'); ns = n if isinstance(n, list) else [n]
        here = f'{ctx} câu {n}'
        numbers.extend(ns)
        if not it.get('explain'): err(f'{here}: thiếu giải thích')
        a = it.get('answer')
        if t in ('mcq', 'multi'):
            opts = it.get('options') or []
            if len(opts) < 3: err(f'{here}: cần ít nhất 3 phương án')
            valid = {chr(65 + i) for i in range(len(opts))}
            if t == 'mcq':
                if a not in valid: err(f'{here}: đáp án "{a}" không nằm trong phương án')
                else: letters.append(a)
            else:
                if not isinstance(a, list) or not set(a) <= valid or len(a) != len(ns): err(f'{here}: đáp án chọn nhiều không hợp lệ')
                if len(set(opts)) != len(opts): err(f'{here}: phương án bị trùng')
            if t == 'mcq' and len(set(map(norm, opts))) != len(opts): err(f'{here}: phương án bị trùng')
        elif t in VALID:
            if a not in VALID[t]: err(f'{here}: đáp án "{a}" phải là một trong {sorted(VALID[t])}')
        elif t == 'match':
            keys = {o['key'] for o in g.get('options', [])}
            if a not in keys: err(f'{here}: đáp án "{a}" không có trong danh sách lựa chọn')
        elif t == 'gap':
            if not isinstance(a, list) or not a or not all(str(x).strip() for x in a): err(f'{here}: đáp án điền từ phải là danh sách không rỗng'); continue
            tag = g.get('tag', '')
            if tag == 'c-p4':
                key = norm(it.get('key', ''))
                if not key: err(f'{here}: Part 4 thiếu từ khóa')
                for x in a:
                    if key and key not in norm(x).split(): err(f'{here}: đáp án "{x}" không chứa từ khóa {key.upper()}')
                    if not 3 <= words(x) <= 6: err(f'{here}: đáp án "{x}" có {words(x)} từ (Part 4 yêu cầu 3–6)')
                continue
            if tag in ('c-p2', 'c-p3'):
                for x in a:
                    if len(str(x).split()) != 1: err(f'{here}: Part 2/3 chỉ được một từ, gặp "{x}"')
                if tag == 'c-p3' and not it.get('root'): err(f'{here}: Part 3 thiếu từ gốc (root)')
                continue
            for x in a:
                if not limit_ok(x, g.get('wordLimit')): err(f'{here}: đáp án "{x}" vượt giới hạn "{g.get("wordLimit")}"')
            if evidence is not None:
                ev = norm(evidence)
                if not any(norm(x) in ev for x in a):
                    err(f'{here}: không tìm thấy đáp án {a} trong bản ghi/bài đọc')

def check_seq(ctx, nums, expected):
    c = Counter(nums)
    d = [k for k, v in c.items() if v > 1]
    if d: err(f'{ctx}: số câu bị trùng {sorted(d)}')
    if expected and sorted(nums) != list(range(1, expected + 1)):
        err(f'{ctx}: đánh số câu phải là 1–{expected}, hiện có {len(nums)} số (thiếu {sorted(set(range(1, expected + 1)) - set(nums))[:8]})')

def check_letters(ctx, letters):
    if len(letters) >= 5:
        top, cnt = Counter(letters).most_common(1)[0]
        if cnt / len(letters) > 0.5: warn(f'{ctx}: {cnt}/{len(letters)} câu trắc nghiệm có cùng đáp án {top} — nên đảo vị trí')

def check_test(meta):
    ctx = meta['id']
    try: t = load(meta['file'])
    except Exception as e: err(f'{ctx}: không đọc được {meta["file"]}: {e}'); return
    if t.get('id') != meta['id']: err(f'{ctx}: id trong file ({t.get("id")}) khác manifest')
    if t.get('exam') != meta['exam']: err(f'{ctx}: exam trong file khác manifest')
    secs = ['listening', 'reading', 'writing', 'speaking'] if meta['kind'] == 'full' else [meta['kind']]
    exp = {'ielts': {'listening': 40, 'reading': 40}, 'cambridge': {'listening': 30, 'reading': 56}}[meta['exam']]
    for s in secs:
        sec = t.get(s)
        if not sec: err(f'{ctx}: thiếu phần {s}'); continue
        if s in ('listening', 'reading'):
            nums, letters = [], []
            blocks = sec.get('parts' if s == 'listening' else 'passages') or []
            if not blocks: err(f'{ctx}/{s}: không có phần/bài đọc nào')
            for i, b in enumerate(blocks):
                if s == 'listening':
                    if not b.get('script'): err(f'{ctx}/{s} phần {i+1}: thiếu bản ghi')
                    evidence = ' '.join(l.get('text', '') for l in b.get('script', []))
                else:
                    evidence = ' '.join(p.get('text', '') for p in b.get('paragraphs', []))
                for g in b.get('groups', []):
                    from_text = s == 'listening' or 'passage' in (g.get('wordLimit') or '').lower()
                    check_group(f'{ctx}/{s}', g, evidence if from_text else None, nums, letters)
            # bài lẻ một kỹ năng có thể ngắn hơn đề trọn bộ
            check_seq(f'{ctx}/{s}', nums, exp[s] if meta['kind'] == 'full' else 0)
            check_letters(f'{ctx}/{s}', letters)
        elif s == 'writing':
            for task in sec.get('tasks', []):
                wc = len(re.sub(r'[*#]', '', task.get('model', '')).split())
                if not task.get('prompt'): err(f'{ctx}/writing: thiếu đề')
                if wc < task.get('minWords', 0): err(f'{ctx}/writing "{task.get("title")}": bài mẫu {wc} từ < tối thiểu {task.get("minWords")}')
                if meta['exam'] == 'cambridge' and wc > 290: warn(f'{ctx}/writing "{task.get("title")}": bài mẫu {wc} từ, vượt xa 260')
        elif s == 'speaking':
            if not sec.get('parts'): err(f'{ctx}/speaking: không có phần nào')

def check_courses():
    cat = load('courses/catalog.json')
    gids = {g['id'] for g in cat['groups']}
    seen = set()
    for c in cat['courses']:
        if c['id'] in seen: err(f'catalog: trùng id học phần {c["id"]}')
        seen.add(c['id'])
        if c['group'] not in gids: err(f'catalog/{c["id"]}: nhóm không tồn tại')
        if not c.get('sources'): err(f'catalog/{c["id"]}: thiếu nguồn tham khảo')
        for chm in c['chapters']:
            if chm.get('status') == 'planned': continue
            rel = f'courses/{c["id"]}/{chm["id"]}.json'
            ctx = rel
            try: ch = load(rel)
            except Exception as e: err(f'{ctx}: không đọc được ({e})'); continue
            for k in ('title_en', 'title_vi', 'sections', 'quiz', 'refs'):
                if not ch.get(k): err(f'{ctx}: thiếu {k}')
            for i, s in enumerate(ch.get('sections', [])):
                for k in ('h_en', 'h_vi', 'en', 'vi'):
                    if not s.get(k): err(f'{ctx} mục {i+1}: thiếu {k}')
                if s.get('en') and s.get('vi') and len(s['vi']) < 0.6 * len(s['en']): warn(f'{ctx} mục {i+1}: bản tiếng Việt ngắn bất thường so với bản tiếng Anh')
            for i, q in enumerate(ch.get('quiz', [])):
                if not 0 <= q.get('answer', -1) < len(q.get('options', [])): err(f'{ctx} câu ôn {i+1}: đáp án ngoài phạm vi')
                ex = q.get('explain') or {}
                if not (ex.get('en') and ex.get('vi')): err(f'{ctx} câu ôn {i+1}: giải thích phải có cả EN và VI')
            if len(ch.get('quiz', [])) < 6: warn(f'{ctx}: chỉ có {len(ch.get("quiz", []))} câu ôn (nên ≥ 8)')
            check_letters(ctx, [chr(65 + q['answer']) for q in ch.get('quiz', []) if isinstance(q.get('answer'), int)])

def main():
    man = load('manifest.json')
    ids = [t['id'] for t in man['tests']]
    for d in {x for x in ids if ids.count(x) > 1}: err(f'manifest: trùng id {d}')
    for m in man['tests']:
        for k in ('id', 'exam', 'kind', 'title', 'level', 'stage', 'file', 'added', 'status'):
            if k not in m: err(f'manifest/{m.get("id")}: thiếu trường {k}')
        if m.get('exam') not in ('ielts', 'cambridge'): err(f'manifest/{m.get("id")}: exam không hợp lệ')
        if m.get('kind') not in ('full', 'listening', 'reading', 'writing', 'speaking'): err(f'manifest/{m.get("id")}: kind không hợp lệ')
        if m.get('stage') not in (1, 2, 3): err(f'manifest/{m.get("id")}: stage phải là 1, 2 hoặc 3')
        if not re.match(r'^\d{4}-\d{2}-\d{2}$', str(m.get('added', ''))): err(f'manifest/{m.get("id")}: ngày added sai định dạng')
        if m.get('status') not in ('new', 'reviewed'): err(f'manifest/{m.get("id")}: status phải là new hoặc reviewed')
        if not errors or True: check_test(m)
    for f in ('skills/ielts.json', 'skills/cambridge.json'):
        try: load(f)
        except Exception as e: err(f'{f}: {e}')
    check_courses()
    k = Counter((t['exam'], t['kind']) for t in man['tests'])
    print('Ngân hàng đề:', ', '.join(f'{e}/{kd}: {n}' for (e, kd), n in sorted(k.items())))
    for w in warnings: print('CẢNH BÁO:', w)
    for e in errors: print('LỖI:', e)
    print(f'=> {len(errors)} lỗi, {len(warnings)} cảnh báo')
    sys.exit(1 if errors else 0)

if __name__ == '__main__':
    main()
