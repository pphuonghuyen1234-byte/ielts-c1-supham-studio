"""Đảo vị trí đáp án đúng trong câu trắc nghiệm để phân bố đều A/B/C/D (giữ nguyên thứ tự tương đối của phương án sai)."""
PATTERN = [1, 3, 0, 2, 2, 0, 3, 1, 0, 2, 1, 3]
def _move(opts, ans_idx, target):
    correct = opts[ans_idx]
    rest = [o for i, o in enumerate(opts) if i != ans_idx]
    rest.insert(target, correct)
    return rest
def balance_items(items, seed=0):
    k = seed
    for it in items:
        if 'options' not in it or isinstance(it.get('answer'), list): continue
        n = len(it['options'])
        if isinstance(it['answer'], int):  # course quiz
            target = PATTERN[k % len(PATTERN)] % n
            it['options'] = _move(it['options'], it['answer'], target); it['answer'] = target
        else:
            idx = ord(it['answer']) - 65
            target = PATTERN[k % len(PATTERN)] % n
            it['options'] = _move(it['options'], idx, target); it['answer'] = chr(65 + target)
        k += 1
def balance_test(test):
    seed = 0
    for sec in ('listening', 'reading'):
        s = test.get(sec)
        if not s: continue
        for b in s.get('parts') or s.get('passages') or []:
            for g in b.get('groups', []):
                if g['type'] == 'mcq':
                    balance_items(g['items'], seed); seed += len(g['items'])
