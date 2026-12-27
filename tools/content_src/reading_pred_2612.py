"""Reading dự đoán thi máy 12/2026 đến 1/2027: bài đọc tự viết theo chủ đề trong ảnh người dùng gửi (voi giao tiếp qua rung động mặt đất).
Không chép bài đọc, sơ đồ hay câu hỏi của đề gốc. Không dùng dấu gạch dài trong văn bản hiển thị."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from camstyle_common import *
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COL, LABEL, ADDED = 'reading-pred-2612', 'Dự đoán Reading thi máy 12/2026 đến 1/2027', '2026-12-27'

def lab(x, y, n, before, after='', anchor='start'):
    t = f'<text x="{x}" y="{y}" font-size="16" fill="currentColor" text-anchor="{anchor}">{before} <tspan font-weight="700">{n}</tspan> ________{(" " + after) if after else ""}</text>'
    return t
def line(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="1.2"/><circle cx="{x2}" cy="{y2}" r="3" fill="currentColor"/>'

BODY = ('<g fill="#9aa3ad" stroke="#4b5563" stroke-width="2" stroke-linejoin="round">'
        '<ellipse cx="330" cy="215" rx="125" ry="82"/>'
        '<rect x="232" y="250" width="40" height="110" rx="12"/><rect x="290" y="258" width="38" height="104" rx="12"/>'
        '<rect x="352" y="258" width="38" height="104" rx="12"/><rect x="405" y="250" width="40" height="110" rx="12"/>'
        '<path d="M210 150 C175 150 160 185 165 225 C168 260 175 300 172 340 C171 360 190 362 192 345 C196 305 198 265 205 235 Z"/>'
        '<circle cx="225" cy="165" r="55"/>'
        '<path d="M245 115 C300 100 315 150 305 205 C298 240 270 245 255 225 C245 205 240 160 245 115 Z" fill="#b3bac2"/>'
        '</g>'
        '<path d="M192 205 C178 212 170 228 176 236" fill="none" stroke="#f8fafc" stroke-width="6" stroke-linecap="round"/>'
        '<circle cx="205" cy="152" r="4" fill="#1f2937"/>'
        '<g fill="#e5e7eb" stroke="#4b5563" stroke-width="1.5"><ellipse cx="252" cy="361" rx="22" ry="6"/><ellipse cx="425" cy="361" rx="22" ry="6"/></g>'
        '<path d="M160 370 H500" stroke="#8b6b4a" stroke-width="3"/>'
        '<path d="M170 380 q15 -8 30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0" fill="none" stroke="#8b6b4a" stroke-width="1.5" stroke-dasharray="4 3"/>')
LABELS = (lab(10, 30, '6', 'Enlarged', 'in the middle ear') + line(150, 38, 262, 160) +
          lab(10, 405, '7', 'Sensitive receptors in tip of') + line(90, 390, 178, 348) +
          lab(250, 435, '8', 'A fatty', 'beneath toe bones') + line(275, 420, 252, 364) +
          lab(10, 80, '9', 'Large air-filled', 'in the skull') + line(120, 88, 200, 122) +
          lab(470, 120, '10', 'Heavy', '') + f'<text x="470" y="140" font-size="16" fill="currentColor">presses feet firmly</text><text x="470" y="160" font-size="16" fill="currentColor">onto the ground</text>' +
          '<path d="M462 112 q10 0 10 12 v70 q0 12 10 12 q-10 0 -10 12 v70 q0 12 -10 12" fill="none" stroke="currentColor" stroke-width="1.2" transform="translate(-6,10)"/>')
ELEPHANT = f'<svg viewBox="0 0 640 445" xmlns="http://www.w3.org/2000/svg" font-family="inherit">{BODY}{LABELS}</svg>'

READING = {
 "minutes": 20,
 "instructions": "You should spend about 20 minutes on Questions 1 to 13, which are based on the reading passage below.",
 "passages": [{
  "title": "Reading Passage · Questions 1 to 13",
  "subtitle": "Listening with their feet: how elephants communicate through the ground",
  "paragraphs": [
   P("A", "Anyone who has spent time near a herd of elephants will have heard their trumpeting, but most of the conversation goes unnoticed. Elephants also produce long, deep rumbles, and much of the energy in these calls lies below the range of human hearing. Biologists have known since the 1980s that such low sounds can travel several kilometres through the air. More recently, however, researchers have found that the same rumbles also send vibrations through the ground, and that elephants appear to be able to detect them."),
   P("B", "The idea first arose from observations in the field. Scientists watching elephants at waterholes noticed that the animals sometimes stopped what they were doing and stood completely still, as if listening. Some leaned forward, putting more weight on their front legs, while others lifted one foot off the ground or pressed the tip of their trunk against the earth. These postures made little sense if the elephants were listening for sounds in the air, but they would be useful for picking up signals travelling underground."),
   P("C", "Vibrations in the ground have certain advantages over airborne sound. A rumble travelling through the air spreads out in all directions and is weakened by wind and changes in temperature. Seismic waves, by contrast, are guided along the surface of the earth, and some researchers estimate that under the right conditions they could be detected at greater distances than the airborne call. The conditions matter, though: soft sand and loose soil absorb vibrations quickly, so the ground signal does not always outperform the sound in the air."),
   P("D", "To test whether elephants actually respond to ground vibrations, a team working in a national park in Namibia buried small devices called shakers close to a waterhole. These played back the vibrations of alarm calls that the researchers had previously recorded from local elephants when lions were nearby. The results were striking. When the vibrations were played, the herds stopped drinking, gathered into tight groups with the young in the middle, and often left the area. When the team played alarm calls recorded from elephants in Kenya, which the Namibian animals had never met, the reaction was much weaker. This suggested that elephants could not only feel the vibrations but also recognise who was calling."),
   P("E", "How elephants manage to detect such faint signals is explained partly by their anatomy. Their feet contain a thick, fatty cushion beneath the toe bones, which spreads the animal's weight but may also carry vibrations upwards towards the bones of the leg. Both the soles of the feet and the tip of the trunk are packed with receptors that are highly sensitive to vibration, similar to those found in human fingertips. An elephant's great body weight also helps, because it presses the feet firmly onto the ground and improves contact with the surface."),
   P("F", "There may be a second route by which vibrations reach the brain. Elephants have an unusually large malleus, one of the tiny bones of the middle ear, and scientists believe that vibrations could travel up through the skeleton to the ear in a process known as bone conduction. The skull itself contains large air-filled sinuses, which lighten the head and may also influence how vibrations are transmitted. A similar ability to 'hear' through bone has been described in some burrowing animals, such as the golden mole."),
   P("G", "Understanding seismic communication could have practical benefits. In parts of Africa and Asia, elephants come into conflict with farmers when they raid crops. Some conservationists hope that playing warning vibrations through the ground might one day encourage herds to stay away from fields without harming them. Others point out that much remains unknown, including how far the signals really travel in different soils. What is clear is that elephants live in a world of information that humans have only just begun to notice."),
  ],
  "groups": [
   G("tfng", "tfng", "Questions 1 to 5. Do the following statements agree with the information given in the reading passage? Write TRUE, FALSE or NOT GIVEN.", [
     item(1, "Humans are unable to hear all of the sound produced in an elephant rumble.", "TRUE", "Paragraph A: 'much of the energy in these calls lies below the range of human hearing'."),
     item(2, "Ground vibrations from elephant calls always travel further than the sound in the air.", "FALSE", "Paragraph C: soft sand and loose soil absorb vibrations, 'so the ground signal does not always outperform the sound in the air'."),
     item(3, "Elephants were seen raising a foot while they appeared to be listening.", "TRUE", "Paragraph B: 'others lifted one foot off the ground'."),
     item(4, "The Namibian research team had earlier studied communication in whales.", "NOT GIVEN", "The passage says nothing about the team's earlier research."),
     item(5, "The Namibian elephants responded just as strongly to alarm calls from Kenyan elephants.", "FALSE", "Paragraph D: with the Kenyan calls 'the reaction was much weaker'."),
   ]),
   G("gap", "diagram-label", "Questions 6 to 10. Label the diagram below. Choose NO MORE THAN TWO WORDS from the passage for each answer.", [
     gap(6, "Enlarged ________ in the middle ear", "malleus", "Paragraph F: 'Elephants have an unusually large malleus, one of the tiny bones of the middle ear'."),
     gap(7, "Sensitive receptors in tip of ________", "trunk", "Paragraph E: 'the tip of the trunk are packed with receptors that are highly sensitive to vibration'."),
     gap(8, "A fatty ________ beneath toe bones", "cushion", "Paragraph E: 'a thick, fatty cushion beneath the toe bones'."),
     gap(9, "Large air-filled ________ in the skull", "sinuses", "Paragraph F: 'The skull itself contains large air-filled sinuses'."),
     gap(10, "Heavy ________ presses feet firmly onto the ground", "body weight", "Paragraph E: 'great body weight also helps, because it presses the feet firmly onto the ground'."),
   ], wordLimit="NO MORE THAN TWO WORDS from the passage for each answer.",
     charts=[{"type": "svg", "title": "How an elephant detects vibrations in the ground", "svg": ELEPHANT}]),
   G("mcq", "mcq", "Questions 11 to 13. Choose the correct letter, A, B, C or D.", [
     mcq(11, "The writer mentions the elephants' postures in paragraph B in order to", ["describe how elephants rest at waterholes.", "show what first suggested that elephants sense ground vibrations.", "compare the behaviour of young and adult elephants.", "explain why elephants are hard to observe."], "B", "Paragraph B: 'The idea first arose from observations in the field' and the postures 'would be useful for picking up signals travelling underground'."),
     mcq(12, "What did the playback experiment in Namibia suggest?", ["Elephants prefer to drink when no other herds are present.", "Lions can also detect elephant vibrations.", "Shakers frighten elephants more than real calls do.", "Elephants can identify familiar callers from vibrations."], "D", "Paragraph D: 'elephants could not only feel the vibrations but also recognise who was calling'."),
     mcq(13, "What is the writer's view in the final paragraph?", ["Elephants receive more information than people have realised.", "Warning vibrations have already solved conflicts with farmers.", "Seismic signals travel the same distance in all soils.", "Research on elephant communication should stop."], "A", "Paragraph G: 'elephants live in a world of information that humans have only just begun to notice'."),
   ]),
  ],
 }],
}

PARAS = READING["passages"][0]["paragraphs"]
SECS = opts(*[(k, f"Paragraph {k}") for k in "ABCDEFG"])
CAM_READING = {
 "minutes": 30,
 "instructions": "Reading and Use of English, Parts 5 and 8 in C1 Advanced style. Read the article and answer Questions 1 to 16.",
 "passages": [{
  "title": "Part 5 · Questions 1 to 6",
  "subtitle": "Listening with their feet: how elephants communicate through the ground",
  "paragraphs": PARAS,
  "groups": [
   G("mcq", "mcq", "You are going to read an article about elephant communication. For questions 1 to 6, choose the answer (A, B, C or D) which you think fits best according to the text.", [
     mcq(1, "What point does the writer make in paragraph A?", ["People near elephants miss much of what the animals communicate.", "Trumpeting is the most important way elephants communicate.", "Elephant rumbles were unknown to scientists before the 1980s.", "Ground vibrations travel further than any airborne call."], "A", "Paragraph A: 'most of the conversation goes unnoticed', because much of the rumble is below human hearing."),
     mcq(2, "Why did the elephants' postures in paragraph B interest the scientists?", ["They showed that elephants were frightened at waterholes.", "They were only seen in older members of the herd.", "They seemed unsuited to listening for sounds in the air.", "They happened every time the elephants drank."], "C", "Paragraph B: the postures 'made little sense if the elephants were listening for sounds in the air'."),
     mcq(3, "What is the writer's attitude in paragraph C to the claim that seismic signals travel further?", ["enthusiastic, because it has been proved in every habitat", "cautious, because it depends on the type of ground", "dismissive, because wind weakens all signals", "uncertain, because no estimates have been made"], "B", "Paragraph C: 'The conditions matter, though': in soft sand the ground signal 'does not always outperform' airborne sound."),
     mcq(4, "The weaker reaction to the Kenyan calls in paragraph D suggests that elephants", ["are less afraid of lions in Kenya.", "cannot feel vibrations from distant shakers.", "only respond to calls made by adults.", "can tell familiar callers from unfamiliar ones."], "D", "Paragraph D: 'elephants could not only feel the vibrations but also recognise who was calling'."),
     mcq(5, "According to paragraph E, the fatty cushion in an elephant's foot", ["is the only part of the body that senses vibration.", "may serve more than one purpose.", "is similar to the human fingertip.", "makes the feet less sensitive."], "B", "Paragraph E: it 'spreads the animal's weight but may also carry vibrations upwards'."),
     mcq(6, "In the final paragraph, the writer emphasises that", ["much about elephant communication is still to be discovered.", "farmers have accepted the use of warning vibrations.", "conflict between elephants and people has ended.", "seismic research is more useful in Asia than in Africa."], "A", "Paragraph G: 'much remains unknown' and humans 'have only just begun to notice' this world."),
   ]),
  ],
 }, {
  "title": "Part 8 · Questions 7 to 16",
  "subtitle": "The same article, paragraphs A to G",
  "paragraphs": [],
  "groups": [
   G("match", "matching-information", "For questions 7 to 16, choose from the paragraphs (A to G) of the article above. The paragraphs may be chosen more than once. In which paragraph does the writer mention", [
     item(7, "a comparison with a part of the human body?", "E", "Paragraph E: receptors 'similar to those found in human fingertips'."),
     item(8, "a possible practical use of the research?", "G", "Paragraph G: warning vibrations might keep herds away from fields."),
     item(9, "a reason why the type of ground affects a signal?", "C", "Paragraph C: 'soft sand and loose soil absorb vibrations quickly'."),
     item(10, "when scientists first learned how far low sounds travel through the air?", "A", "Paragraph A: 'Biologists have known since the 1980s'."),
     item(11, "how the youngest animals were protected?", "D", "Paragraph D: the herds 'gathered into tight groups with the young in the middle'."),
     item(12, "another animal with a similar ability?", "F", "Paragraph F: 'some burrowing animals, such as the golden mole'."),
     item(13, "an admission that some questions remain unanswered?", "G", "Paragraph G: 'much remains unknown, including how far the signals really travel'."),
     item(14, "behaviour that seemed to show the animals were concentrating?", "B", "Paragraph B: they 'stood completely still, as if listening'."),
     item(15, "a feature that makes the head lighter?", "F", "Paragraph F: the sinuses 'lighten the head'."),
     item(16, "an experiment comparing reactions to known and unknown animals?", "D", "Paragraph D: local alarm calls versus calls from elephants in Kenya."),
   ], options=SECS),
  ],
 }],
}

def build():
    tid = 'ielts-reading-pred-2612-01'
    title = f'{LABEL} · Listening with their feet'
    json.dump({'id': tid, 'exam': 'ielts', 'title': title, 'reading': READING}, open(os.path.join(ROOT, 'content', 'tests', tid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    man_p = os.path.join(ROOT, 'content', 'manifest.json'); man = json.load(open(man_p, encoding='utf-8'))
    man['tests'] = [m for m in man['tests'] if m.get('collection') != COL]
    man['tests'].append({'id': tid, 'exam': 'ielts', 'kind': 'reading', 'title': title, 'level': LABEL, 'stage': 2, 'file': f'tests/{tid}.json', 'added': ADDED, 'status': 'new', 'source': 'claude', 'collection': COL, 'collectionLabel': LABEL})
    cid = 'cam-reading-pred-2612-01'; ctitle = f'{LABEL} · C1 Part 5 và 8 · Listening with their feet'
    json.dump({'id': cid, 'exam': 'cambridge', 'title': ctitle, 'reading': CAM_READING}, open(os.path.join(ROOT, 'content', 'tests', cid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    man['tests'].append({'id': cid, 'exam': 'cambridge', 'kind': 'reading', 'title': ctitle, 'level': LABEL, 'stage': 3, 'file': f'tests/{cid}.json', 'added': ADDED, 'status': 'new', 'source': 'claude', 'collection': COL, 'collectionLabel': LABEL})
    json.dump(man, open(man_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(tid, sum(len(p['text'].split()) for p in READING['passages'][0]['paragraphs']), 'words')

if __name__ == '__main__':
    build()
