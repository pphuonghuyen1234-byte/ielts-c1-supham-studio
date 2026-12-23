"""Tạo bộ icon Lucide nội tuyến (sprite <symbol>) cho index.html.
Chạy: npm i lucide-static (trong thư mục tạm), rồi python tools/build_icons.py <thư mục icons>.
Kết quả được chèn giữa <!--ICONS:START--> và <!--ICONS:END--> trong index.html."""
import os, re, sys
SRC = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = """layout-dashboard headphones book-open graduation-cap timer clipboard-check presentation user shield search bell moon sun
play target layers mic pen-line file-text circle-check circle circle-dot chevron-right chevron-down chevron-left arrow-right calendar flame star
clock trophy map flag list-checks sparkles circle-alert book-marked notebook-pen history settings x log-out cloud cloud-off refresh-cw
book-text message-square languages brain compass users globe scroll-text repeat puzzle git-branch audio-lines message-circle microscope
square-check library baby award chart-column lightbulb rotate-ccw volume-2 bot zap menu panel-left-close panel-left-open plus
square-pen gauge goal milestone school mic-vocal notebook check pause square list file-check-2 shapes route landmark
upload trash-2 zoom-in zoom-out hard-drive lock music""".split()
out = []
miss = []
for n in NAMES:
    f = os.path.join(SRC, n + '.svg')
    if not os.path.exists(f):
        miss.append(n); continue
    body = open(f).read()
    inner = re.search(r'<svg[^>]*>(.*)</svg>', body, re.S).group(1)
    inner = re.sub(r'\s+', ' ', inner).strip()
    out.append(f'<symbol id="i-{n}" viewBox="0 0 24 24">{inner}</symbol>')
sprite = ('<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">'
          '<defs><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></g></defs>'
          + ''.join(out) + '</svg>')
p = os.path.join(ROOT, 'index.html'); s = open(p, encoding='utf-8').read()
block = f'<!--ICONS:START-->{sprite}<!--ICONS:END-->'
if '<!--ICONS:START-->' in s:
    s = re.sub(r'<!--ICONS:START-->.*?<!--ICONS:END-->', lambda m: block, s, flags=re.S)
else:
    s = s.replace('<body>', '<body>\n' + block, 1)
open(p, 'w', encoding='utf-8').write(s)
print(len(out), 'icons; missing:', miss)
