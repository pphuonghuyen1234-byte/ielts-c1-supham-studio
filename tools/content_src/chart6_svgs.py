# Bản đồ khu nhà ở (hiện tại và quy hoạch) vẽ lại từ thông tin đề, không dùng ảnh gốc.
T = 'font-family="Inter, sans-serif" fill="currentColor"'
def label(x, y, s, size=11, anchor='middle', w='600', op='1'):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{w}" {T} fill-opacity="{op}">{s}</text>'
def tree(x, y):
    return f'<path d="M{x},{y-7} L{x+5},{y+3} L{x-5},{y+3} z" fill="#2E8B57"/>'
def house4(x, y):
    return f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="#fff" stroke="#334" stroke-width="1"/>'
def house_s(x, y):
    return f'<rect x="{x-6}" y="{y-6}" width="12" height="12" fill="#9AA3AE" stroke="#556" stroke-width=".8"/>'
def tuft(x, y):
    return f'<path d="M{x-4},{y} l2,-6 M{x},{y} l0,-7 M{x+4},{y} l-2,-6" stroke="#5DAA3A" stroke-width="1.3" fill="none"/>'
def panel(ox, title):
    return (f'<rect x="{ox}" y="34" width="280" height="250" rx="8" fill="#EEF7E6" stroke="currentColor" stroke-opacity=".5"/>'
            + label(ox + 140, 24, title, 12) +
            f'<path d="M{ox},52 Q{ox+70},40 {ox+140},50 T{ox+280},48" stroke="#8A97A8" stroke-width="7" fill="none"/>'
            + label(ox + 245, 68, 'Main road', 9.5, 'middle', '600', '.8') +
            f'<path d="M{ox+20},270 l0,-18 M{ox+20},252 l-3,6 M{ox+20},252 l3,6" stroke="currentColor" stroke-width="1.2" fill="none"/>' + label(ox + 20, 247, 'N', 9))
import random
random.seed(7)
L = 10; R = 10
now = panel(L, 'Housing estate now')
now += f'<path d="M{L+75},55 L{L+75},200 Q{L+140},250 {L+205},200 L{L+205},55" stroke="#555" stroke-width="2" stroke-dasharray="5 4" fill="none"/>'
now += label(L + 140, 70, 'Private road', 9.5, 'middle', '600', '.8')
pts = [(L + random.randint(18, 262), random.randint(78, 262)) for _ in range(70)]
now += ''.join(tree(x, y) for x, y in pts if not (L+60 < x < L+220 and 125 < y < 150))
now += label(L + 140, 135, 'Woodland', 10) + label(L + 140, 148, '(6,000 trees)', 9.5, 'middle', '500')
for x, y in [(L+40,110),(L+45,150),(L+40,190),(L+110,100),(L+100,170),(L+150,180),(L+175,105),(L+180,160),(L+235,100),(L+240,145),(L+235,195),(L+120,225),(L+165,228),(L+215,230)]:
    now += house4(x, y)
plan = panel(R, 'Plan for development')
plan += ''.join(tree(R + x, y) for x, y in [(25,75),(45,68),(70,78),(95,66),(120,72),(160,70),(185,76),(210,66),(235,74),(258,70)])
plan += label(R + 140, 92, 'Woodland (250 trees)', 9.5, 'middle', '600')
plan += f'<path d="M{R+140},55 L{R+140},175" stroke="#555" stroke-width="2" stroke-dasharray="5 4" fill="none"/>' + label(R + 205, 112, 'New private road', 9.5, 'middle', '600', '.8')
plan += f'<ellipse cx="{R+70}" cy="135" rx="45" ry="24" fill="#9CC9EE" stroke="#5B8FBF"/>' + label(R + 70, 139, 'Lake', 10)
plan += f'<rect x="{R+175}" y="122" width="72" height="34" rx="6" fill="#FBE7B5" stroke="#C49A3A"/>' + label(R + 211, 136, 'Tennis', 9.5) + label(R + 211, 148, 'courts', 9.5)
plan += f'<rect x="{R+95}" y="200" width="90" height="38" rx="10" fill="#FDECF1" stroke="#D27C98" stroke-dasharray="3 3"/>' + label(R + 140, 223, 'Flower garden', 9.5)
for x in range(60, 236, 16): plan += house_s(R + x, 258)
for y in range(182, 256, 16): plan += house_s(R + 52, y) + house_s(R + 230, y)
for x, y in [(30,190),(28,230),(262,190),(265,232),(110,180),(170,182),(40,265),(250,268)]: plan += tuft(R + x, y)
legend_now = '<g transform="translate(20,302)">' + house4(6, 6) + label(18, 10, 'Four-bedroom houses', 10, 'start', '500') + tree(166, 8) + label(176, 10, 'Woodland', 10, 'start', '500') + '</g>'
legend_plan = ('<g transform="translate(14,302)">' + house_s(6, 6) + label(17, 10, '1, 2, 3-bedroom houses', 10, 'start', '500') +
               tree(150, 8) + label(159, 10, 'Woodland', 10, 'start', '500') + tuft(222, 12) + label(231, 10, 'Parkland', 10, 'start', '500') + '</g>')
ESTATE_NOW = '<svg viewBox="0 0 300 320" xmlns="http://www.w3.org/2000/svg">' + now + legend_now + '</svg>'
ESTATE_PLAN = '<svg viewBox="0 0 300 320" xmlns="http://www.w3.org/2000/svg">' + plan + legend_plan + '</svg>'
