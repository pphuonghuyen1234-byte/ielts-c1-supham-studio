"""Tiện ích chung cho đợt đề Claude soạn ngày 22/12/2026 (20 đề lẻ)."""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'tools', 'content_src', 'claude_b2_out')
os.makedirs(OUT, exist_ok=True)

def O(en, vi):
    return {'en': en, 'vi': vi}

def save(key, exam, kind, title, level, stage, body):
    """Lưu tạm theo khóa; id thật được gán khi đưa vào manifest (tránh trùng với đề Gemini)."""
    obj = {'exam': exam, 'kind': kind, 'title': title, 'level': level, 'stage': stage, 'body': body}
    with open(os.path.join(OUT, key + '.json'), 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    # đếm từ bài mẫu để kiểm tra nhanh
    if kind == 'writing':
        for t in body['tasks']:
            print(key, t['title'], len(t['model'].replace('*', '').split()), 'từ (tối thiểu', t['minWords'], ')')
    else:
        print(key, 'ok')

IELTS_W_MIN, CAM_W_MIN = 60, 90
