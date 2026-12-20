"""C1 Advanced Listening Test 1 (đề riêng kỹ năng Nghe) — chặng 3, C1.
Chạy từ thư mục tools/content_src:  python3 cam_listening_01.py"""
import json, os
from balance import balance_test
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'content', 'tests', 'cam-listening-01.json')
L = lambda sp, v, t: {"sp": sp, "v": v, "text": t}
L1 = "Choose the answer (A, B or C) which fits best according to what you hear."

# ------------------------------------------------------------------ PART 1
e1 = [
 L("Woman", "f1", "So, are you going to stick with the book club? You didn't look too happy after the first meeting."),
 L("Man", "m1", "I nearly didn't go back, to be honest. I'd ploughed through all six hundred pages, and then half the group cheerfully admitted they hadn't got past chapter three. I felt a bit of a fool."),
 L("Woman", "f1", "That didn't bother me. What I found odd was how little time we actually spent on the book — it was mostly people talking about their own lives."),
 L("Man", "m1", "Well, I've come round to that, actually. I'd assumed we'd be dissecting the plot, but those tangents turn out to be the best bit of the evening. I learned more about Maria in one meeting than in ten years of living next door to her."),
 L("Woman", "f1", "Maybe. I'd still like us to choose something a bit more demanding now and then."),
 L("Man", "m1", "Well, the choice rotates, so you'll get your turn."),
]
e1_items = [
 {"n": 1, "q": "What almost made the man leave the book club?", "options": ["Many members had not read the book.", "The discussion moved away from the book.", "The book was too long to finish."], "answer": "A",
  "explain": "'half the group cheerfully admitted they hadn't got past chapter three. I felt a bit of a fool.' He did finish the book, and the off-topic talk is something he now enjoys."},
 {"n": 2, "q": "How does the man now feel about the off-topic conversations?", "options": ["He thinks they should be limited.", "He finds them a distraction from the book.", "He enjoys them more than discussing the book."], "answer": "C",
  "explain": "'those tangents turn out to be the best bit of the evening'. 'I've come round to that' signals a change of opinion."},
]
e2 = [
 L("Man", "m2", "How's the co-working space working out? You were so excited about it when you joined."),
 L("Woman", "f2", "It's been a mixed bag. I thought the big draw would be meeting other freelancers and picking up work through them, and that simply hasn't happened — everyone sits there with headphones on. But what I hadn't appreciated was how much the journey there would help. Having to get dressed and leave the house draws a line under the working day in a way the kitchen table never did."),
 L("Man", "m2", "So you'll keep the membership going?"),
 L("Woman", "f2", "For now. It's not cheap, mind you. But if my hours at the agency go up after Christmas, I'll be expected to work from their office most of the week anyway, so it all hinges on that. I'll know in January."),
]
e2_items = [
 {"n": 3, "q": "What benefit of the co-working space does the woman mention?", "options": ["It has helped her find new clients.", "It separates her working life from her home life.", "It is cheaper than renting an office."], "answer": "B",
  "explain": "'Having to get dressed and leave the house draws a line under the working day'. Meeting other freelancers 'simply hasn't happened', and she says it is 'not cheap'."},
 {"n": 4, "q": "Whether she keeps her membership depends on", "options": ["how much work she gets from one particular employer.", "whether the membership fee increases.", "whether she starts to meet other freelancers."], "answer": "A",
  "explain": "'if my hours at the agency go up… it all hinges on that'. She mentions the cost but not a price rise."},
]
e3 = [
 L("Presenter", "f1", "Owen, your new exhibition has a note beside every photograph explaining exactly how it was taken. Why did you decide to do that?"),
 L("Owen", "m2", "Because audiences have become understandably suspicious. There have been well-publicised cases where a 'wild' animal turned out to be a captive one, or where a scene had been set up with bait. I don't think the answer is to ban editing software. Adjusting the brightness or contrast of a picture is no different from what photographers always did in the darkroom. But viewers deserve to know whether what they're looking at actually happened."),
 L("Presenter", "f1", "And has it changed how people respond to the work?"),
 L("Owen", "m2", "Interestingly, yes. I fully expected the notes to be ignored — people don't usually read the labels in galleries. Instead, they spend longer in front of each picture. Knowing that I sat in a hide for six days to get one shot seems to make them look more carefully."),
]
e3_items = [
 {"n": 5, "q": "What is Owen's view of editing photographs?", "options": ["It should not be allowed in wildlife photography.", "Basic adjustments to an image are acceptable.", "It does more harm to trust than staged scenes do."], "answer": "B",
  "explain": "'I don't think the answer is to ban editing software. Adjusting the brightness or contrast… is no different from… the darkroom.' The loss of trust is linked to captive animals and bait."},
 {"n": 6, "q": "What has surprised Owen about the notes?", "options": ["Visitors look at the photographs more closely.", "Visitors ignore them, as they do most labels.", "Visitors ask him more about his equipment."], "answer": "A",
  "explain": "'I fully expected the notes to be ignored… Instead, they spend longer in front of each picture… look more carefully.'"},
]

# ------------------------------------------------------------------ PART 2
p2 = [
 L("Lena", "f2", "Hi everyone. I'm Lena Marsh, and I've been a sound designer for video games for about twelve years. Before that I trained as a cellist, and people often assume it was classical music that led me into this work. Really, though, it was the two years I spent working in a theatre that did it. I was the person backstage making the thunder and the footsteps, and I absolutely loved it."),
 L("Lena", "f2", "A lot of what you hear in games isn't recorded from the real thing at all. The sound of a sword being drawn might actually be a kitchen knife scraped along a baking tray. One of my favourite tricks: for a scene where a character trudges through deep snow, I recorded myself squeezing a bag of cornflour. It gives that crunchy, compressed sound far better than real snow, which is surprisingly quiet."),
 L("Lena", "f2", "Every game needs an enormous library of sounds, and people imagine the hard part is recording them. It isn't. The biggest challenge is organising them. On my last project we had over forty thousand files, and if they aren't named consistently, you simply can't find anything when you need it."),
 L("Lena", "f2", "Something players rarely think about is that game sound is interactive. In a film, a door creaks in exactly the same way every time you watch it. In a game, a player might open the same door two hundred times, and an identical noise quickly becomes irritating. So we record perhaps eight versions, and the game picks one at random and makes slight changes to its pitch."),
 L("Lena", "f2", "I also spend a lot of time on what we call ambience — the background sound of a scene. In a forest level, for instance, I'll build up layers of wind, distant birds and insects. Players tell us they never notice it, until it's removed, and then the world suddenly feels empty and artificial."),
 L("Lena", "f2", "The part of the job I find most rewarding, though, is accessibility. We now design visual indicators to go with important sounds, so that players who are deaf or hard of hearing can see, for example, which direction a footstep is coming from. Hearing from those players is the best feedback I get."),
 L("Lena", "f2", "The tools have changed enormously. When I started, I carried a heavy recorder and a bag full of cables everywhere. Now I often record on my phone with a small microphone attached, which means I can capture something interesting the moment I hear it. Last summer, on holiday, I recorded a creaking gate, and it ended up in a castle scene."),
 L("Lena", "f2", "If you're thinking of getting into this field, my advice is not to worry too much about expensive equipment. What studios want to see is a portfolio. Take a short clip from a game, strip out the sound, and redesign it yourself. That shows them how you think."),
]
p2_items = [
 {"n": 7, "q": "Lena says that working in a ________ led her into sound design.", "answer": ["theatre"], "explain": "'it was the two years I spent working in a theatre that did it'. Classical music is what people wrongly assume."},
 {"n": 8, "q": "To create the sound of footsteps in snow, she squeezed a bag of ________.", "answer": ["cornflour"], "explain": "'I recorded myself squeezing a bag of cornflour'. Real snow is 'surprisingly quiet'."},
 {"n": 9, "q": "According to Lena, the hardest part of building a sound library is ________ the files.", "answer": ["organising"], "explain": "'people imagine the hard part is recording them. It isn't. The biggest challenge is organising them.'"},
 {"n": 10, "q": "To avoid repetition, the game selects one of several recordings and slightly alters its ________.", "answer": ["pitch"], "explain": "'the game picks one at random and makes slight changes to its pitch'."},
 {"n": 11, "q": "Players only notice the background sound of a scene when it has been ________.", "answer": ["removed"], "explain": "'Players tell us they never notice it, until it's removed'."},
 {"n": 12, "q": "Lena finds working on ________ the most rewarding part of her job.", "answer": ["accessibility"], "explain": "'The part of the job I find most rewarding, though, is accessibility.' Ambience is something she spends time on, not what she finds most rewarding."},
 {"n": 13, "q": "A creaking ________ that she recorded on holiday was used in a castle scene.", "answer": ["gate"], "explain": "'I recorded a creaking gate, and it ended up in a castle scene'."},
 {"n": 14, "q": "Lena advises people who want to work in the field to put together a ________.", "answer": ["portfolio"], "explain": "'What studios want to see is a portfolio.' Expensive equipment is not necessary."},
]

# ------------------------------------------------------------------ PART 3
p3 = [
 L("Interviewer", "f1", "My guest today is Hannah Cole, who set up a repair café in her town four years ago. Hannah, for listeners who haven't come across one, what exactly is a repair café?"),
 L("Hannah", "f2", "It's a free event — once a month, in our case, in the community hall — where people bring along things that are broken: toasters, lamps, clothes, bikes. Volunteers then help them to fix them. The key word there is 'help'. We're not a free repair service where you drop something off and collect it later. The owner sits beside the volunteer and gets involved. That's partly practical — we couldn't cope otherwise — but mostly it's the whole point. People leave knowing a bit more than when they arrived."),
 L("Interviewer", "f1", "How did it all start?"),
 L("Hannah", "f2", "I'd love to tell you it was environmental principle, and those things do matter to me. But honestly, it began with a vacuum cleaner. Mine stopped working, and the shop told me it would cost more to repair than to replace. That made me furious, because, as it turned out, it was a tiny fault. My neighbour, who's a retired electrician, sorted it out in ten minutes, and I thought: there must be lots of people like him whose skills are going to waste."),
 L("Interviewer", "f1", "So who are your volunteers?"),
 L("Hannah", "f2", "A real mixture. I assumed it would be mostly retired engineers, and we do have a few. But some of our best fixers are teenagers who've taught themselves from online videos. And some of our most important volunteers can't repair anything at all. They run the welcome desk and make the tea. People sometimes wait an hour to be seen, and if the atmosphere isn't friendly, they simply won't come back."),
 L("Interviewer", "f1", "What's your success rate?"),
 L("Hannah", "f2", "About two thirds of the items leave in working order. People sometimes ask whether the other third counts as failure. I'd say not, because even when we can't fix something, the owner usually understands why — perhaps a part is no longer made — and that in itself is useful. What does frustrate me are products that are glued shut, so that you can't open them without breaking them. That's not bad luck; that's a design decision."),
 L("Interviewer", "f1", "There's been a lot of talk recently about 'right to repair' laws. Do they matter to you?"),
 L("Hannah", "f2", "They could. If manufacturers have to make spare parts and repair manuals available, our volunteers will be able to fix far more. But I'm wary of the idea that legislation will solve everything. The bigger shift has to be cultural. Two generations ago, mending things was normal. We've lost that habit, and laws on their own won't bring it back."),
 L("Interviewer", "f1", "And what's next for the café?"),
 L("Hannah", "f2", "The local secondary school has asked us to run sessions for students, which I'm thrilled about. Some people have suggested we should open every week, but I think that would wear the volunteers out. Besides, meeting once a month is what makes it special. It's an occasion, not a service."),
]
p3_items = [
 {"n": 15, "q": "What does Hannah emphasise about the repair café?", "options": ["It is cheaper than using a professional repairer.", "Owners take part in repairing their own items.", "It deals mainly with electrical goods.", "It depends on donations from local businesses."], "answer": "B",
  "explain": "'The key word there is \"help\"… The owner sits beside the volunteer and gets involved… it's the whole point.' Electrical items are only some of the examples."},
 {"n": 16, "q": "What led Hannah to set up the café?", "options": ["her concern about the amount of waste going to landfill", "a wish to find work for her neighbour", "her annoyance at being told to replace a faulty item", "a similar project she had read about"], "answer": "C",
  "explain": "'the shop told me it would cost more to repair than to replace. That made me furious'. She says environmental principle was NOT the real start, and her neighbour simply fixed the machine."},
 {"n": 17, "q": "What point does Hannah make about the volunteers?", "options": ["Most of them have a background in engineering.", "Those without technical skills are just as necessary.", "The teenagers need to be closely supervised.", "The café needs to recruit more of them."], "answer": "B",
  "explain": "'some of our most important volunteers can't repair anything at all… if the atmosphere isn't friendly, they simply won't come back.' She expected mostly engineers but found 'a real mixture'."},
 {"n": 18, "q": "What does Hannah find frustrating?", "options": ["owners whose expectations are unrealistic", "the fact that spare parts are often unavailable", "items that cannot be repaired at the café", "products deliberately made difficult to open"], "answer": "D",
  "explain": "'What does frustrate me are products that are glued shut… that's a design decision.' Unrepairable items are still 'useful', and missing parts are mentioned only as an explanation."},
 {"n": 19, "q": "What is Hannah's view of 'right to repair' laws?", "options": ["They will make repair cafés unnecessary.", "They will mainly benefit manufacturers.", "They matter less than a change in people's habits.", "They have come too late to make a difference."], "answer": "C",
  "explain": "'The bigger shift has to be cultural… laws on their own won't bring it back.' She accepts that the laws 'could' help."},
 {"n": 20, "q": "Hannah is against the idea of", "options": ["running sessions in a school.", "opening the café more often.", "charging visitors a small fee.", "moving to a larger venue."], "answer": "B",
  "explain": "'Some people have suggested we should open every week, but I think that would wear the volunteers out.' She is 'thrilled' about the school sessions."},
]

# ------------------------------------------------------------------ PART 4
p4 = [
 L("Speaker 1", "f1", "I'd been putting off deciding whether to accept a job offer in Canada — it meant leaving everything and everyone behind. My sister said I'd never get any clarity sitting at my desk, so I set off along the coast path for three weeks, on my own. People assume I was raising money, because so many walkers do, but no. What has stayed with me most is the people in tiny villages who would invite me in for a cup of tea, or fill up my water bottle without being asked. I'd never experienced generosity like that from people I didn't know."),
 L("Speaker 2", "m1", "When I turned sixty, my children were expecting to throw me a party. Instead, I decided to walk the whole length of the old drovers' road, which I'd wanted to do for decades. I'd assumed the hardest part would be my knees, and they certainly protested. What I hadn't bargained for was how much I'd love having no phone signal for days at a time. At home I check my messages constantly. Up there, there was simply nothing to check, and the relief was enormous."),
 L("Speaker 3", "f2", "My grandfather grew up in a mountain village that was abandoned in the 1950s, and he talked about it all his life. After he died, I wanted to see it for myself, so I planned a route that would finish there. I'd done some hiking before, but I'd always left the map-reading to my friends. This time I had no choice, and to my surprise I turned out to be rather good at it. I didn't take a wrong turning once, and that's what I'm proudest of."),
 L("Speaker 4", "m2", "I'd been off work for months after an operation, and my physiotherapist told me walking was the best way to rebuild my strength. So I started with short distances and eventually managed a two-week trail. Everyone goes on about the scenery, and yes, it was lovely. But for me the highlight was the evenings in the hostels, sitting round a table with people from all over the world. I'm still in touch with several of them, and two are coming to stay next month."),
 L("Speaker 5", "f1", "My son had just finished school and was about to leave home, and I suddenly realised we hadn't spent proper time together in years. So I suggested we walk a pilgrimage route together, and to my amazement he agreed. I'd been dreading the nights in the tent, because I'm a terrible sleeper, but lying out under the stars turned out to be the best part — I slept better than I had for years. The food, I have to say, was mostly awful."),
]
t1_opts = [{"key": "A", "text": "to raise money for a charity"}, {"key": "B", "text": "to mark a special birthday"}, {"key": "C", "text": "to regain strength after medical treatment"},
           {"key": "D", "text": "to spend time with a family member"}, {"key": "E", "text": "to test some new equipment"}, {"key": "F", "text": "to visit a place linked to their family history"},
           {"key": "G", "text": "to give themselves time to make a decision"}, {"key": "H", "text": "to keep a promise to someone"}]
t2_opts = [{"key": "A", "text": "the kindness of strangers"}, {"key": "B", "text": "how quickly their fitness improved"}, {"key": "C", "text": "being out of contact"},
           {"key": "D", "text": "the variety of the landscape"}, {"key": "E", "text": "the food along the way"}, {"key": "F", "text": "friendships with other walkers"},
           {"key": "G", "text": "sleeping outdoors"}, {"key": "H", "text": "discovering an unexpected skill"}]
t1_items = [
 {"n": 21, "q": "Speaker 1", "answer": "G", "explain": "'I'd been putting off deciding whether to accept a job offer… I'd never get any clarity sitting at my desk'. Raising money is explicitly rejected."},
 {"n": 22, "q": "Speaker 2", "answer": "B", "explain": "'When I turned sixty… Instead [of a party], I decided to walk'."},
 {"n": 23, "q": "Speaker 3", "answer": "F", "explain": "'My grandfather grew up in a mountain village… I wanted to see it for myself'."},
 {"n": 24, "q": "Speaker 4", "answer": "C", "explain": "'off work for months after an operation… walking was the best way to rebuild my strength'."},
 {"n": 25, "q": "Speaker 5", "answer": "D", "explain": "'we hadn't spent proper time together in years. So I suggested we walk… together'."},
]
t2_items = [
 {"n": 26, "q": "Speaker 1", "answer": "A", "explain": "'people… would invite me in for a cup of tea… generosity like that from people I didn't know'."},
 {"n": 27, "q": "Speaker 2", "answer": "C", "explain": "'how much I'd love having no phone signal for days at a time… the relief was enormous'."},
 {"n": 28, "q": "Speaker 3", "answer": "H", "explain": "She had always left map-reading to friends, but 'I turned out to be rather good at it… that's what I'm proudest of'."},
 {"n": 29, "q": "Speaker 4", "answer": "F", "explain": "'the highlight was the evenings in the hostels… I'm still in touch with several of them'. The scenery is mentioned but dismissed."},
 {"n": 30, "q": "Speaker 5", "answer": "G", "explain": "'lying out under the stars turned out to be the best part'. The food 'was mostly awful'."},
]

listening = {"minutes": 40, "instructions": "C1 Advanced Listening: four parts, 30 questions, about 40 minutes. You hear each recording twice.", "parts": [
 {"title": "Part 1 · Extract One (Questions 1–2)", "context": "You hear two friends talking about a book club they have joined.", "script": e1, "groups": [{"type": "mcq", "tag": "c-l1", "instruction": L1, "items": e1_items}]},
 {"title": "Part 1 · Extract Two (Questions 3–4)", "context": "You hear two friends talking about working in a co-working space.", "script": e2, "groups": [{"type": "mcq", "tag": "c-l1", "instruction": L1, "items": e2_items}]},
 {"title": "Part 1 · Extract Three (Questions 5–6)", "context": "You hear part of a radio interview with a wildlife photographer.", "script": e3, "groups": [{"type": "mcq", "tag": "c-l1", "instruction": L1, "items": e3_items}]},
 {"title": "Part 2 · Questions 7–14", "context": "You hear a sound designer called Lena Marsh talking about her work on video games.", "script": p2, "groups": [
  {"type": "gap", "tag": "c-l2", "instruction": "For questions 7–14, complete the sentences with a word or short phrase.", "wordLimit": "Write NO MORE THAN THREE WORDS.", "items": p2_items}]},
 {"title": "Part 3 · Questions 15–20", "context": "You hear an interview with Hannah Cole, who runs a repair café.", "script": p3, "groups": [
  {"type": "mcq", "tag": "c-l3", "instruction": "For questions 15–20, choose the answer (A, B, C or D) which fits best according to what you hear.", "items": p3_items}]},
 {"title": "Part 4 · Questions 21–30", "context": "You hear five short extracts in which people talk about a long-distance walk they completed.", "script": p4, "groups": [
  {"type": "match", "tag": "c-l4", "instruction": "Task One · For questions 21–25, choose from the list (A–H) each speaker's main reason for doing the walk.", "options": t1_opts, "items": t1_items},
  {"type": "match", "tag": "c-l4", "instruction": "Task Two · For questions 26–30, choose from the list (A–H) what stood out most for each speaker about the experience. While you listen, you must complete both tasks.", "options": t2_opts, "items": t2_items}]},
]}

test = {"id": "cam-listening-01", "exam": "cambridge", "title": "C1 Advanced Listening Test 1", "listening": listening}
balance_test(test)
json.dump(test, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('cam-listening-01 ok')
