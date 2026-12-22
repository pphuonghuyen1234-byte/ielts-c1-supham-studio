"""Đưa 20 đề trong claude_b2_out/ vào content/: gán id tiếp theo (không trùng đề Gemini), cập nhật manifest."""
import json, os, glob, datetime
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
C = os.path.join(ROOT, 'content')
man_p = os.path.join(C, 'manifest.json')
man = json.load(open(man_p, encoding='utf-8'))
today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime('%Y-%m-%d')
done = {m.get('src_key') for m in man['tests'] if m.get('src_key')}
added = []
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'claude_b2_out', '*.json'))):
    key = os.path.basename(f)[:-5]
    if key in done: continue
    d = json.load(open(f, encoding='utf-8'))
    prefix = 'ielts' if d['exam'] == 'ielts' else 'cam'
    n = 1
    ids = {m['id'] for m in man['tests']}
    while f'{prefix}-{d["kind"]}-{n:02d}' in ids or os.path.exists(os.path.join(C, 'tests', f'{prefix}-{d["kind"]}-{n:02d}.json')): n += 1
    tid = f'{prefix}-{d["kind"]}-{n:02d}'
    test = {'id': tid, 'exam': d['exam'], 'title': d['title'], d['kind']: d['body']}
    json.dump(test, open(os.path.join(C, 'tests', tid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    man['tests'].append({'id': tid, 'exam': d['exam'], 'kind': d['kind'], 'title': d['title'], 'level': d['level'], 'stage': d['stage'],
                         'file': f'tests/{tid}.json', 'added': today, 'status': 'new', 'source': 'claude', 'src_key': key})
    added.append(tid)
man['updated'] = today
json.dump(man, open(man_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(added), 'đề:', ', '.join(added))
