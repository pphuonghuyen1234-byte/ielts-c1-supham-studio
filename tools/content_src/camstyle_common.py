"""Tiện ích soạn bộ đề "sát đề Cambridge" (Claude tự soạn, nội dung gốc).
Mỗi đề nằm trong camstyle_tN_*.py; build bằng tools/content_src/camstyle_build.py."""

def gap(n, q, ans, ex):
    return {"n": n, "q": q, "answer": ans if isinstance(ans, list) else [ans], "explain": ex}

def mcq(n, q, opts, ans, ex):
    return {"n": n, "q": q, "options": opts, "answer": ans, "explain": ex}

def multi(ns, q, opts, ans, ex):
    return {"n": ns, "q": q, "options": opts, "answer": ans, "explain": ex}

def item(n, q, ans, ex):
    return {"n": n, "q": q, "answer": ans, "explain": ex}

def G(type_, tag, instruction, items, **kw):
    g = {"type": type_, "tag": tag, "instruction": instruction}
    g.update(kw)
    g["items"] = items
    return g

def opts(*pairs):
    return [{"key": k, "text": t} for k, t in pairs]

def S(sp, v, text):
    return {"sp": sp, "v": v, "text": text}

def P(label, text):
    return {"label": label, "text": text}

def outline(*pairs):
    return [{"en": e, "vi": v} for e, v in pairs]

def Q(q, model):
    return {"q": q, "model": model}
