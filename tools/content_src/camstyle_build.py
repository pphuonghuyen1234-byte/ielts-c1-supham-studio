"""Ghép các đề "Bộ sát đề Cambridge" (Claude soạn) vào content/tests + manifest.
Chạy: python3 tools/content_src/camstyle_build.py"""
import importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.join(HERE, '..', '..', 'content')
META = {1: ("Band 5.5–7.0", 2), 2: ("Band 6.0–7.5", 2), 3: ("Band 6.5–8.0", 3), 4: ("Band 6.5–8.0", 3)}
ADDED = "2026-12-24"
man_p = os.path.join(ROOT, 'manifest.json'); man = json.load(open(man_p, encoding='utf-8'))
for n in range(1, 5):
    try:
        L = importlib.import_module(f'camstyle_t{n}_l'); R = importlib.import_module(f'camstyle_t{n}_r'); WS = importlib.import_module(f'camstyle_t{n}_ws')
    except ModuleNotFoundError:
        continue
    tid = f'ielts-cs-{n:02d}'
    test = {"id": tid, "exam": "ielts", "title": f"Bộ sát đề Cambridge · Test {n}", "listening": L.LISTENING, "reading": R.READING, "writing": WS.WRITING, "speaking": WS.SPEAKING}
    json.dump(test, open(os.path.join(ROOT, 'tests', tid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    man['tests'] = [t for t in man['tests'] if t['id'] != tid]
    lv, st = META[n]
    man['tests'].append({"id": tid, "exam": "ielts", "kind": "full", "title": test['title'], "level": lv, "stage": st, "file": f"tests/{tid}.json", "added": ADDED, "status": "new", "source": "claude"})
    print('built', tid)
json.dump(man, open(man_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
