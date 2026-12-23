"""Bộ Focus Speaking 21.12–28.12 (8 đề nói đủ 3 phần). Đề lấy theo danh sách chủ đề người dùng cung cấp;
câu hỏi Part 1, gợi ý Part 2 và mọi câu trả lời mẫu do Claude soạn."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from speaking_focus_2612_p1 import P1
from speaking_focus_2612_p23 import P2, P3
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COL, LABEL = 'speaking-focus-2612', 'Dự đoán 21–28/12'
PAIRS = [('Work and Study', 'The area you live in'), ('Old Buildings', 'Home'), ('Science', 'Hometown'), ('Machine', 'Recycling and rubbish'),
         ('Headphones', 'Social Media'), ("Saying 'Thank you'", 'Teachers'), ('Making lists', 'Praising'), ('Talents', 'Websites')]
SHORT = ['A holiday place', 'A person you are happy to know', 'Someone who wears unusual clothes', 'A book you enjoyed',
         'A family member to work with', 'An interesting video', 'An activity that wastes your time', 'An interesting conversation']

def build():
    man_p = os.path.join(ROOT, 'content', 'manifest.json'); man = json.load(open(man_p, encoding='utf-8'))
    man['tests'] = [m for m in man['tests'] if m.get('collection') != COL]
    for i in range(8):
        a, b = PAIRS[i]; cue = P2[i]; t3, q3 = P3[i]
        tid = f'ielts-speaking-focus-2612-{i + 1:02d}'
        test = {'id': tid, 'exam': 'ielts', 'title': f'Focus Speaking 21–28/12 · {SHORT[i]}', 'speaking': {'minutes': 14, 'parts': [
            {'title': f'Part 1 · {a} · {b} (4–5 minutes)', 'intro': 'Trả lời 2–3 câu cho mỗi câu hỏi: trả lời thẳng → lý do → ví dụ ngắn. *Answer directly, then add a reason or example.*',
             'questions': [{'q': q, 'model': m} for q, m in P1[a] + P1[b]]},
            {'title': 'Part 2 · Long turn (3–4 minutes)', 'intro': 'Có 1 phút chuẩn bị (ghi từ khóa cho từng gợi ý), sau đó nói 1–2 phút. *Use the bullet points as your structure.*',
             'cue': {'topic': cue['topic'], 'points': cue['points'], 'final': cue['final'], 'model': cue['model']}},
            {'title': f'Part 3 · {t3} (4–5 minutes)', 'intro': 'Câu hỏi thảo luận: nêu quan điểm → giải thích → ví dụ hoặc so sánh. *Speak about people in general, not only yourself.*',
             'questions': [{'q': q, 'model': m} for q, m in q3]}]}}
        json.dump(test, open(os.path.join(ROOT, 'content', 'tests', tid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        man['tests'].append({'id': tid, 'exam': 'ielts', 'kind': 'speaking', 'title': test['title'], 'level': LABEL, 'stage': 2,
                             'file': f'tests/{tid}.json', 'added': '2026-12-23', 'status': 'new', 'source': 'claude',
                             'collection': COL, 'collectionLabel': LABEL, 'vis': 'speaking', 'topics': [a, b, t3]})
        print(tid, len(P1[a]) + len(P1[b]), len(q3))
    json.dump(man, open(man_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    build()
