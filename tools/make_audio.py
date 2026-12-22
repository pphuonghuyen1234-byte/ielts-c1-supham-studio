"""Tạo bản ghi mp3 cho mọi phần Listening (chạy trên GitHub Actions).

- Mỗi phần nghe (block có "script") -> audio/listening/<hash>.mp3, hash = FNV-1a 32-bit
  của "v|text" từng dòng nối bằng "\n" (khớp với scriptHash() trong index.html).
- Mặc định dùng giọng thần kinh Microsoft (edge-tts, miễn phí), mỗi người nói một giọng.
- Nếu có ELEVENLABS_API_KEY và TTS_ENGINE=elevenlabs thì dùng ElevenLabs (tốn credit).
- Chỉ tạo phần còn thiếu; xóa file không còn đề nào dùng.
"""
import asyncio, glob, json, os, subprocess, sys, tempfile, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'audio', 'listening')
VOICES = {  # Anh–Anh và Anh–Úc như đề thật
    'f1': 'en-GB-SoniaNeural', 'm1': 'en-GB-RyanNeural',
    'f2': 'en-AU-NatashaNeural', 'm2': 'en-GB-ThomasNeural',
    'f3': 'en-GB-LibbyNeural', 'm3': 'en-AU-WilliamNeural',
}
FALLBACK = {'f': 'en-GB-SoniaNeural', 'm': 'en-GB-RyanNeural'}
EL_VOICES = {k: v for k, v in (x.split('=') for x in os.environ.get('ELEVEN_VOICES', '').split(',') if '=' in x)}
LIMIT = int(os.environ.get('MAX_BLOCKS', '200'))


def fnv(s: str) -> str:
    h = 0x811c9dc5
    for b in s.encode('utf-8'):
        h ^= b
        h = (h * 0x01000193) & 0xffffffff
    return f'{h:08x}'


def script_hash(lines):
    return fnv('\n'.join(f"{l.get('v') or 'f1'}|{l.get('text', '')}" for l in lines))


def find_scripts():
    found = {}
    def walk(o, src):
        if isinstance(o, dict):
            if isinstance(o.get('script'), list) and o['script']:
                found.setdefault(script_hash(o['script']), (o['script'], src))
            for v in o.values():
                walk(v, src)
        elif isinstance(o, list):
            for v in o:
                walk(v, src)
    for f in sorted(glob.glob(os.path.join(ROOT, 'content', '**', '*.json'), recursive=True)):
        try:
            walk(json.load(open(f, encoding='utf-8')), os.path.relpath(f, ROOT))
        except Exception as e:
            print('skip', f, e)
    return found


async def edge_line(text, voice, path):
    import edge_tts
    try:
        await edge_tts.Communicate(text, voice, rate='-4%').save(path)
    except Exception:
        alt = FALLBACK['m' if any(x in voice for x in ('Ryan', 'Thomas', 'William')) else 'f']
        await edge_tts.Communicate(text, alt, rate='-4%').save(path)


def eleven_line(text, vid, path):
    req = urllib.request.Request(
        f'https://api.elevenlabs.io/v1/text-to-speech/{EL_VOICES[vid]}?output_format=mp3_44100_64',
        data=json.dumps({'text': text, 'model_id': os.environ.get('ELEVEN_MODEL', 'eleven_multilingual_v2')}).encode(),
        headers={'xi-api-key': os.environ['ELEVENLABS_API_KEY'], 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=120) as r, open(path, 'wb') as f:
        f.write(r.read())


def build(lines, dest):
    engine = 'elevenlabs' if os.environ.get('TTS_ENGINE') == 'elevenlabs' and os.environ.get('ELEVENLABS_API_KEY') else 'edge'
    with tempfile.TemporaryDirectory() as tmp:
        sil = os.path.join(tmp, 'sil.mp3')
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '0.45', '-q:a', '9', sil], check=True)
        parts = []
        for i, l in enumerate(lines):
            v = l.get('v') or 'f1'
            p = os.path.join(tmp, f'{i:03d}.mp3')
            if engine == 'elevenlabs' and v in EL_VOICES:
                eleven_line(l['text'], v, p)
            else:
                asyncio.run(edge_line(l['text'], VOICES.get(v, FALLBACK['m' if v.startswith('m') else 'f']), p))
            parts += [p, sil]
        lst = os.path.join(tmp, 'list.txt')
        with open(lst, 'w') as f:
            f.write(''.join(f"file '{x}'\n" for x in parts))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst,
                        '-ac', '1', '-ar', '24000', '-b:a', '48k', dest], check=True)
    dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dest],
                         capture_output=True, text=True).stdout.strip()
    return engine, round(float(dur or 0))


def main():
    os.makedirs(OUT, exist_ok=True)
    idx_path = os.path.join(OUT, 'index.json')
    idx = json.load(open(idx_path)) if os.path.exists(idx_path) else {}
    scripts = find_scripts()
    made = fails = 0
    for h, (lines, src) in scripts.items():
        mp3 = os.path.join(OUT, h + '.mp3')
        if h in idx and os.path.exists(mp3):
            continue
        if made >= LIMIT:
            break
        try:
            engine, secs = build(lines, mp3)
            idx[h] = {'src': src, 'seconds': secs, 'engine': engine}
            made += 1
            print('made', h, src, secs, 's')
        except Exception as e:
            fails += 1
            print('FAIL', h, src, e)
    for h in list(idx):
        if h not in scripts:
            idx.pop(h)
            try: os.remove(os.path.join(OUT, h + '.mp3'))
            except FileNotFoundError: pass
    json.dump(idx, open(idx_path, 'w'), indent=1, sort_keys=True)
    print(f'done: {made} new, {fails} failed, {len(idx)} total')
    if fails and not made:
        sys.exit(1)


if __name__ == '__main__':
    main()
