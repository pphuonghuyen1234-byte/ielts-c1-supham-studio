# Sơ đồ tự vẽ (SVG) cho bộ đề dự đoán Q1/2027 — vẽ lại từ thông tin đề, không dùng ảnh gốc.
T = 'font-family="Inter, sans-serif" fill="currentColor"'

def label(x, y, s, size=12, anchor='middle', w='600', op='1'):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{w}" {T} fill-opacity="{op}">{s}</text>'

SMOKERY = (
 '<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg">'
 '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#159C9A"/></marker>'
 '<marker id="ahg" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#8A97A8"/></marker></defs>'
 # ground
 '<line x1="10" y1="160" x2="590" y2="160" stroke="currentColor" stroke-width="2"/>'
 + label(560, 152, 'ground level', 11, 'end', '500', '.75') +
 # fresh air
 label(60, 92, 'fresh air', 12) +
 ''.join(f'<path d="M20,{y} q12,-6 24,0 t24,0 t24,0" fill="none" stroke="#159C9A" stroke-width="2.5" marker-end="url(#ah)"/>' for y in (108, 122, 136)) +
 # underground body
 '<path d="M110,160 L110,305 L430,305 L430,160" fill="var(--surface)" stroke="currentColor" stroke-width="2"/>'
 '<rect x="190" y="160" width="16" height="95" fill="currentColor" fill-opacity=".55"/>'
 '<rect x="300" y="160" width="14" height="145" fill="currentColor" fill-opacity=".55"/>'
 # lids
 '<line x1="190" y1="160" x2="150" y2="118" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>' + label(150, 108, 'lid (open)', 11) +
 '<line x1="206" y1="160" x2="300" y2="160" stroke="currentColor" stroke-width="7"/>' + label(253, 150, 'lid (closed)', 11) +
 # air arrows down & along
 ''.join(f'<path d="M{x},172 q-6,14 0,28 t0,28" fill="none" stroke="#159C9A" stroke-width="2.5" marker-end="url(#ah)"/>' for x in (130, 150, 170)) +
 '<path d="M135,282 q16,-6 32,0 t32,0" fill="none" stroke="#159C9A" stroke-width="2.5" marker-end="url(#ah)"/>'
 '<path d="M140,294 q16,-6 32,0 t32,0" fill="none" stroke="#159C9A" stroke-width="2.5" marker-end="url(#ah)"/>'
 # logs and fire
 '<g fill="#9A6236" stroke="#6E4122" stroke-width="1.5"><rect x="222" y="200" width="52" height="11" rx="5"/><rect x="230" y="211" width="52" height="11" rx="5"/><rect x="218" y="222" width="52" height="11" rx="5"/></g>'
 + label(250, 192, 'logs', 12) +
 '<path d="M236,298 q-8,-18 6,-30 q-2,12 8,14 q-2,-16 12,-24 q-4,18 10,26 q4,8 -4,14 z" fill="#F08A24"/>'
 '<path d="M246,298 q-2,-10 6,-16 q0,8 6,9 q2,-6 6,-8 q0,10 -2,15 z" fill="#FFD166"/>'
 + label(255, 322, 'fire', 11, 'middle', '500', '.75') +
 # pipe
 '<path d="M300,268 L340,238 L380,164" fill="none" stroke="currentColor" stroke-width="12" stroke-linejoin="round" stroke-opacity=".35"/>'
 '<path d="M300,268 L340,238 L376,170" fill="none" stroke="#8A97A8" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#ahg)"/>'
 + label(352, 268, 'pipe', 12) +
 # smoking box
 '<rect x="330" y="18" width="150" height="142" fill="var(--card)" stroke="currentColor" stroke-width="2"/>'
 '<line x1="330" y1="40" x2="480" y2="40" stroke="currentColor" stroke-width="2"/>'
 '<line x1="345" y1="52" x2="465" y2="52" stroke="#6E4122" stroke-width="4" stroke-linecap="round"/>'
 + ''.join(f'<line x1="{x}" y1="52" x2="{x}" y2="62" stroke="currentColor"/><ellipse cx="{x}" cy="86" rx="8" ry="24" fill="#C98A4B" stroke="#8A5A2B"/>' for x in (360, 380, 400)) +
 ''.join(f'<line x1="{x}" y1="52" x2="{x}" y2="62" stroke="currentColor"/><path d="M{x-10},64 q10,-4 20,0 q6,20 -10,40 q-16,-20 -10,-40 z" fill="#C0504D" stroke="#8C2F2C"/>' for x in (430, 452)) +
 ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#B8C2CF" fill-opacity=".8"/>' for x, y, r in ((372, 140, 8), (384, 128, 6), (396, 118, 5), (420, 142, 7), (432, 130, 5))) +
 label(405, 33, 'smoking box', 11) + label(510, 80, 'fish', 11, 'start', '500') + label(510, 96, '&amp; meat', 11, 'start', '500') +
 # chamber labels
 label(150, 330, '① air chamber', 11, 'middle', '700') + label(255, 338, '', 1) +
 label(372, 296, '③ smoke chamber', 11, 'middle', '700') +
 label(253, 250, '② fire chamber', 11, 'middle', '700') +
 '</svg>')

def tree(x, y):
    return f'<g><path d="M{x},{y-14} l-8,14 h16 z" fill="#3A8F5C"/><rect x="{x-1.5}" y="{y}" width="3" height="5" fill="#6E4122"/></g>'

def oval(x, y, s, w=110):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="15" fill="var(--surface)" stroke="currentColor" stroke-opacity=".55"/>' + label(x, y + 4, s, 11, 'middle', '600')

def zoo_panel(oy, now):
    g = f'<g transform="translate(0,{oy})">'
    g += '<rect x="2" y="2" width="596" height="206" rx="10" fill="var(--card)" stroke="currentColor" stroke-opacity=".5"/>'
    g += '<rect x="3" y="3" width="594" height="34" rx="9" fill="#BFE3F2"/>'
    g += label(570, 26, '1960' if not now else 'Now', 13, 'end', '800')
    if not now:
        g += label(470, 25, '⚓ Harbour', 12)
        g += '<path d="M245,206 C260,170 280,140 280,120 C282,95 300,70 318,38" fill="none" stroke="currentColor" stroke-dasharray="5 4" stroke-width="1.6"/>'
        g += '<path d="M60,140 C140,148 220,140 300,132 C330,128 360,126 380,122" fill="none" stroke="currentColor" stroke-dasharray="5 4" stroke-width="1.6"/>'
        g += '<path d="M282,108 C330,104 400,104 430,96" fill="none" stroke="currentColor" stroke-dasharray="5 4" stroke-width="1.6"/>'
        g += oval(110, 72, 'African animals', 130) + oval(110, 118, 'Australian animals', 140)
        g += oval(345, 68, 'Birds', 80) + oval(440, 68, 'Seal Show', 90) + oval(370, 152, 'Chimpanzees', 120)
        g += '<rect x="292" y="168" width="34" height="26" fill="var(--surface)" stroke="currentColor" stroke-opacity=".7"/>' + label(352, 186, 'Gift Shop', 11, 'start')
        g += tree(520, 70) + tree(540, 72) + tree(505, 150) + tree(525, 152) + tree(550, 150) + label(530, 115, 'Picnic Area', 11)
    else:
        g += label(55, 25, '⚓ Harbour', 12, 'start')
        g += '<path d="M300,30 h40 l6,-8 h-52 z" fill="#102B50"/>' + label(320, 18, 'Ferry', 10)
        g += '<path d="M410,40 v-14 q14,-14 28,0 v14" fill="none" stroke="currentColor" stroke-width="3"/>' + label(470, 30, 'Entrance', 11, 'start')
        g += '<path d="M205,206 C230,170 250,140 262,110 C272,85 290,62 318,38" fill="none" stroke="currentColor" stroke-dasharray="5 4" stroke-width="1.6"/>'
        g += '<path d="M60,142 C150,150 230,138 300,124 C360,112 420,98 455,62" fill="none" stroke="currentColor" stroke-dasharray="5 4" stroke-width="1.6"/>'
        g += oval(110, 72, 'Wild animals', 120) + oval(110, 120, 'Australian animals', 140)
        g += oval(295, 98, 'African Animals', 110) + oval(400, 98, 'Seal Show', 90)
        g += '<rect x="290" y="158" width="44" height="36" fill="var(--surface)" stroke="currentColor" stroke-opacity=".8"/>' + label(360, 186, 'Gift Shop', 11, 'start')
        g += '<rect x="450" y="44" width="36" height="16" fill="var(--card)" stroke="currentColor"/><rect x="415" y="182" width="36" height="16" fill="var(--card)" stroke="currentColor"/>'
        g += '<line x1="468" y1="60" x2="433" y2="182" stroke="currentColor" stroke-width="1.5"/><rect x="452" y="100" width="14" height="14" rx="3" fill="#159C9A"/><rect x="440" y="140" width="14" height="14" rx="3" fill="#159C9A"/>' + label(446, 172, 'Cable Car', 11, 'start')
        g += '<path d="M180,206 v-16 q14,-16 28,0 v16" fill="none" stroke="currentColor" stroke-width="3"/>' + label(150, 200, 'Entrance', 11, 'end')
        g += tree(530, 80) + tree(552, 82) + tree(520, 160) + tree(545, 162) + tree(568, 160) + label(548, 125, 'Picnic Area', 11)
    return g + '</g>'

ZOO = '<svg viewBox="0 0 600 432" xmlns="http://www.w3.org/2000/svg">' + zoo_panel(0, False) + zoo_panel(222, True) + label(588, 428, 'N ↑ (top of each map)', 10, 'end', '500', '.7') + '</svg>'

def mtn(x, y, s=1):
    return f'<path d="M{x-16*s},{y} L{x-4*s},{y-20*s} L{x+3*s},{y-10*s} L{x+8*s},{y-16*s} L{x+18*s},{y} z" fill="none" stroke="currentColor" stroke-width="1.6"/>'

def dam_panel(ox, now):
    g = f'<g transform="translate({ox},0)">'
    g += '<rect x="2" y="2" width="292" height="296" rx="10" fill="var(--card)" stroke="currentColor" stroke-opacity=".5"/>'
    g += label(275, 288, '2010' if now else '1990', 18, 'end', '800')
    if not now:
        g += '<path d="M140,6 C130,60 156,110 140,160 C126,210 150,250 140,296" fill="none" stroke="#3D8FD1" stroke-width="10" stroke-opacity=".75"/>' + label(122, 150, 'River', 11, 'middle', '700')
        g += mtn(200, 60) + mtn(70, 250) + mtn(215, 240) + label(212, 32, 'Mountains', 10)
        g += tree(36, 44) + tree(52, 46) + tree(68, 44) + label(54, 22, 'Forest', 11)
        g += '<g fill="none" stroke="currentColor" stroke-width="1.5"><path d="M28,98 h50 l-25,-12 z"/><path d="M32,98 v20 M44,98 v20 M60,98 v20 M72,98 v20 M26,120 h54"/></g>' + label(54, 134, 'Ancient structure', 10)
        g += '<path d="M30,178 q8,-12 16,0" fill="none" stroke="#3A8F5C" stroke-width="2"/><circle cx="66" cy="174" r="7" fill="none" stroke="currentColor"/>' + label(56, 200, 'Rare plants', 10) + label(56, 212, 'and animals', 10)
        g += '<path d="M168,70 C200,60 218,80 214,110 C212,140 220,170 190,176 C168,180 162,150 166,120 C170,100 160,80 168,70 z" fill="#7BC47F" fill-opacity=".85"/>' + label(191, 128, 'Irrigated', 10, 'middle', '700') + label(191, 140, 'farmland', 10, 'middle', '700')
        g += '<path d="M232,130 l8,-8 l8,8 v10 h-16 z M252,130 l8,-8 l8,8 v10 h-16 z" fill="none" stroke="currentColor" stroke-width="1.5"/>' + label(250, 160, 'Village', 11)
    else:
        g += '<path d="M90,24 C130,6 200,14 212,44 C224,72 200,104 160,106 C120,108 96,96 84,74 C76,56 72,34 90,24 z" fill="#3D8FD1" fill-opacity=".75"/>' + label(150, 50, 'Lake', 12, 'middle', '700')
        g += '<path d="M138,78 h22 l-4,6 h-14 z M149,78 v-14 l8,12" fill="none" stroke="#fff" stroke-width="1.5"/>' + label(150, 98, 'boats · fish', 9, 'middle', '600')
        g += '<rect x="122" y="112" width="56" height="10" fill="currentColor" fill-opacity=".7"/>' + label(150, 136, 'Hydroelectric dam', 10, 'middle', '700')
        g += '<path d="M150,140 C140,180 162,220 150,296" fill="none" stroke="#3D8FD1" stroke-width="10" stroke-opacity=".75"/>' + label(132, 250, 'River', 11, 'middle', '700')
        for px, py in ((70, 170), (98, 170), (70, 210), (98, 210), (70, 250), (98, 250)):
            g += f'<path d="M{px},{py} l-7,18 M{px},{py} l7,18 M{px-6},{py+6} h12" stroke="currentColor" stroke-width="1.4" fill="none"/>'
        g += label(42, 230, 'Pylons', 10, 'middle', '700')
        g += '<path d="M182,230 l8,-8 l8,8 v10 h-16 z M202,230 l8,-8 l8,8 v10 h-16 z" fill="none" stroke="currentColor" stroke-width="1.5"/>' + label(200, 260, 'Village', 11)
        g += '<rect x="232" y="44" width="40" height="44" fill="var(--surface)" stroke="currentColor"/>' + ''.join(f'<rect x="{x}" y="{y}" width="7" height="7" fill="currentColor" fill-opacity=".45"/>' for x in (238, 248, 258) for y in (58, 72)) + label(252, 40, 'HOTEL', 9, 'middle', '800')
        g += mtn(40, 40) + mtn(250, 160) + mtn(38, 140)
    return g + '</g>'

DAM = ('<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg">' + dam_panel(0, False) + dam_panel(304, True)
       + label(300, 296, 'N ↑', 10, 'middle', '700', '.7') + '</svg>')
