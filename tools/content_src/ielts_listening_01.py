"""IELTS Listening Test 1 (đề riêng kỹ năng Nghe) — chặng 2, Band 6.0–7.0.
Chạy từ thư mục tools/content_src:  python3 ielts_listening_01.py"""
import json, os
from balance import balance_test
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'content', 'tests', 'ielts-listening-01.json')
L = lambda sp, v, t: {"sp": sp, "v": v, "text": t}

# ------------------------------------------------------------------ PART 1
p1_script = [
 L("Jenny", "f1", "Good morning, Greenfield Farmers' Market, Jenny speaking."),
 L("Daniel", "m1", "Hi. I'm interested in booking a stall at the market. I've just started a small food business."),
 L("Jenny", "f1", "Lovely. I'll take a few details first. What's your name?"),
 L("Daniel", "m1", "Daniel Whitmore. That's W, H, I, T, M, O, R, E."),
 L("Jenny", "f1", "Thank you. And what's the name of your business?"),
 L("Daniel", "m1", "It's Kestrel Bakery. Kestrel like the bird — K, E, S, T, R, E, L."),
 L("Jenny", "f1", "Great name. And what will you be selling?"),
 L("Daniel", "m1", "Mainly sourdough bread. I used to make cakes as well, but they didn't travel very well in the van, so now it's just bread and savoury pies."),
 L("Jenny", "f1", "Bread and pies. Fine. Now, the market runs on Saturdays and Sundays. Do you have a preference?"),
 L("Daniel", "m1", "I'd really like Saturday. That's the busier day, isn't it?"),
 L("Jenny", "f1", "It is, but I'm afraid Saturday is fully booked until the autumn. I can offer you Sunday, though."),
 L("Daniel", "m1", "Sunday's fine, then. I'll take that."),
 L("Jenny", "f1", "OK. Stalls come in two sizes. The standard one is two metres wide, or there's a larger one which is three metres."),
 L("Daniel", "m1", "I'd better have the larger one. I've got quite a big display."),
 L("Jenny", "f1", "No problem. The standard stall costs £30 a day, and the larger one is £45."),
 L("Daniel", "m1", "That's fine."),
 L("Jenny", "f1", "Will you need any services? Some traders ask for a water supply, for example."),
 L("Daniel", "m1", "No, I'll bring my own water. But I do need electricity, because I'll have a chiller cabinet for the pies."),
 L("Jenny", "f1", "That's OK — there are power points along the north side of the square, so I'll put you there. Now, there's some paperwork before your first market. As you're selling food, I assume you've already registered with the council?"),
 L("Daniel", "m1", "Yes, and I've got my food hygiene rating. I can show you that on the day."),
 L("Jenny", "f1", "Good — bring that with you. But what I do need you to email to me in advance is a copy of your insurance. Public liability, that is."),
 L("Daniel", "m1", "Right. I'll send that today."),
 L("Jenny", "f1", "Thanks. On market days you can drive into the square to unload from six o'clock, but all vehicles have to be moved to the car park by 7.30, because we open to the public at eight."),
 L("Daniel", "m1", "Got it. And who should I ask for when I arrive?"),
 L("Jenny", "f1", "The market manager, Mr Farrant. That's F, A, double R, A, N, T. He'll show you where your pitch is."),
 L("Daniel", "m1", "Brilliant. Thanks for your help."),
]
p1_items = [
 {"n": 1, "q": "Name: Daniel ________", "answer": ["Whitmore"], "explain": "The surname is spelled out: W-H-I-T-M-O-R-E."},
 {"n": 2, "q": "Name of business: ________ Bakery", "answer": ["Kestrel"], "explain": "'Kestrel like the bird — K, E, S, T, R, E, L.'"},
 {"n": 3, "q": "Products: sourdough bread and savoury ________", "answer": ["pies"], "explain": "'now it's just bread and savoury pies'. Cakes were sold in the past but not any more."},
 {"n": 4, "q": "Day booked: ________", "answer": ["Sunday"], "explain": "Saturday is fully booked, so Daniel accepts Sunday: 'Sunday's fine, then. I'll take that.'"},
 {"n": 5, "q": "Stall width: ________ metres", "answer": ["3", "three"], "explain": "He chooses 'the larger one', which is three metres. Two metres is the standard size he rejects."},
 {"n": 6, "q": "Cost per day: £________", "answer": ["45"], "explain": "'the larger one is £45'. £30 is the price of the standard stall."},
 {"n": 7, "q": "Service required: ________", "answer": ["electricity"], "explain": "'I do need electricity… for a chiller cabinet'. He will bring his own water."},
 {"n": 8, "q": "Must email in advance: a copy of his ________", "answer": ["insurance"], "explain": "'what I do need you to email to me in advance is a copy of your insurance'. The hygiene rating is shown on the day, not emailed."},
 {"n": 9, "q": "Vehicles must be in the car park by ________ a.m.", "answer": ["7.30"], "explain": "'all vehicles have to be moved to the car park by 7.30'. Six o'clock is when unloading starts; eight is opening time."},
 {"n": 10, "q": "On arrival, ask for the market manager, Mr ________", "answer": ["Farrant"], "explain": "Spelled 'F, A, double R, A, N, T'."},
]

# ------------------------------------------------------------------ PART 2
p2_script = [
 L("Ruth", "f2", "Good morning, everyone, and welcome to Hollins Vale. My name's Ruth, and I'll be leading this morning's heritage walk. Before we set off, let me tell you a little about the town."),
 L("Ruth", "f2", "People often assume that Hollins Vale grew up around coal mining, because there were pits in the next valley. In fact, it was water that made this town. The river drops very steeply here, and in the late eighteenth century that fast-flowing water made it an ideal place for water-powered cotton mills. The railway didn't arrive until the 1850s, by which time the mills were already well established. At its peak the town had eleven mills, although only one is still standing."),
 L("Ruth", "f2", "The walk takes the usual two hours. The route is mostly flat, because we follow the canal towpath for much of the way, but there is one quite steep climb up to the chapel at the end, so take your time on that. And just to be clear, we finish back here at the car park — not at the railway station, as it says on some of the old leaflets."),
 L("Ruth", "f2", "A couple of practical points. The forecast is dry, so you won't need your waterproofs today, and the café we pass takes cards, so don't worry about cash. What I would ask is that you keep a close eye on young children when we're on the towpath, because there are no railings along the edge of the canal."),
 L("Ruth", "f2", "People often ask whether I studied history. I didn't — I was a nurse for thirty years. And although lots of local families have mill workers somewhere in their past, mine only moved here from Scotland in the 1960s. What got me hooked was clearing out the attic of our house and finding a box of old glass photographic plates showing this very street a hundred years ago. I've been researching the town ever since."),
 L("Ruth", "f2", "Now, our route. Our first stop is the Stone Bridge, just round the corner. People sometimes expect a great view from it, but it's actually quite low, so you'll have to wait until the end of the walk for that. If you look downstream from the bridge, though, you've got a very good chance of spotting a heron — they nest in the trees beside the weir, and we often see kingfishers too."),
 L("Ruth", "f2", "Next we come to the Weavers' Cottages. You'll notice the long rows of windows on the top floors, which let in light for the hand-loom weavers who worked up there. There used to be a little shop selling woollen goods in one of them, but sadly it closed a few years ago. However, number four is now open to the public, and it holds copies of the parish registers and the old mill wage books, which you're welcome to look through in the front room."),
 L("Ruth", "f2", "From there we join the canal and walk along to the Canal Basin, where boats used to load cotton. There was a company hiring out narrowboats here, but it closed last year, I'm afraid. On a happier note, the old toll house has reopened as a tea room, so if anyone would like a coffee or a pot of tea, this is the place to have it."),
 L("Ruth", "f2", "Then we reach the Old Mill itself. There were plans to turn it into flats, but they fell through, and for a while it stood empty. Today it's owned by a charitable trust. The ground floor is a museum of the mill's machinery, and the craft workshops are upstairs. Those workshops aren't open to visitors on weekdays, unfortunately, so you won't be able to buy anything there today. But on the ground floor, volunteers run one of the original spinning machines twice a day, and the next session is at eleven, which fits our timing perfectly."),
 L("Ruth", "f2", "And finally, we climb up to St Anne's Chapel. It's a bit of a puff, but it's worth it: from the churchyard you can see right across the whole valley to the moors on the far side. Right, if everyone's ready, let's head for the Stone Bridge."),
]
p2_mcq = [
 {"n": 11, "q": "According to Ruth, Hollins Vale developed mainly because of", "options": ["coal mining in the area.", "its fast-flowing river.", "the arrival of the railway."], "answer": "B",
  "explain": "'it was water that made this town… that fast-flowing water made it an ideal place for water-powered cotton mills'. Coal was in the next valley, and the railway came after the mills were established."},
 {"n": 12, "q": "What does Ruth say about today's walk?", "options": ["It includes one steep section.", "It will end at the railway station.", "It is shorter than usual."], "answer": "A",
  "explain": "'there is one quite steep climb up to the chapel'. It finishes at the car park, and it takes 'the usual two hours'."},
 {"n": 13, "q": "Ruth asks the group to", "options": ["bring waterproof clothing.", "supervise children near the canal.", "carry cash for the café."], "answer": "B",
  "explain": "'keep a close eye on young children… there are no railings along the edge of the canal'. Waterproofs are not needed and the café takes cards."},
 {"n": 14, "q": "Ruth became interested in local history after", "options": ["studying history at university.", "learning that her family had worked in the mills.", "finding some old photographs at home."], "answer": "C",
  "explain": "'What got me hooked was… finding a box of old glass photographic plates'. She was a nurse, and her family came from Scotland in the 1960s."},
 {"n": 15, "q": "What is the Old Mill used for today?", "options": ["It has been converted into flats.", "It contains a museum and workshops.", "It is empty and waiting to be restored."], "answer": "B",
  "explain": "'The ground floor is a museum of the mill's machinery, and the craft workshops are upstairs.' The plan for flats 'fell through', and it no longer stands empty."},
]
p2_match = [
 {"n": 16, "q": "Stone Bridge", "answer": "G", "explain": "'you've got a very good chance of spotting a heron… we often see kingfishers too'. The view is explicitly NOT from here."},
 {"n": 17, "q": "Weavers' Cottages", "answer": "E", "explain": "Number four 'holds copies of the parish registers and the old mill wage books, which you're welcome to look through'. The wool shop has closed."},
 {"n": 18, "q": "Canal Basin", "answer": "D", "explain": "'the old toll house has reopened as a tea room… a coffee or a pot of tea'. The boat-hire company closed last year."},
 {"n": 19, "q": "Old Mill", "answer": "B", "explain": "'volunteers run one of the original spinning machines twice a day'. The workshops are closed on weekdays, so visitors cannot buy anything."},
 {"n": 20, "q": "St Anne's Chapel", "answer": "C", "explain": "'from the churchyard you can see right across the whole valley'."},
]
p2_opts = [{"key": "A", "text": "buy locally made goods"}, {"key": "B", "text": "watch a machine being operated"}, {"key": "C", "text": "enjoy a view of the whole valley"},
           {"key": "D", "text": "get a hot drink"}, {"key": "E", "text": "look at historical records"}, {"key": "F", "text": "hire a boat"}, {"key": "G", "text": "see wildlife"}]

# ------------------------------------------------------------------ PART 3
p3_script = [
 L("Priya", "f1", "So, Sam, shall we sort out the plan for our presentation? It's only two weeks away."),
 L("Sam", "m2", "Yes, let's. I'm really glad we went with vertical farming in the end. I know Dr Lewis suggested food waste, but practically every other group in the class is doing food waste."),
 L("Priya", "f1", "Exactly — at least ours won't sound like everyone else's. And being able to visit the farm on the industrial estate made a huge difference. I don't think we'd have chosen it otherwise."),
 L("Sam", "m2", "Definitely. Didn't you say you'd read an article about vertical farming before?"),
 L("Priya", "f1", "Only the headline, to be honest. That wasn't really why. And it's nothing like our last assignment, which was all about soil erosion, so we're starting from scratch."),
 L("Sam", "m2", "True. So, the visit. What struck you most?"),
 L("Priya", "f1", "Well, I'd read about how little water these farms use, so that wasn't news to me. What I hadn't expected was that only four people run the whole place. Almost everything is automated."),
 L("Sam", "m2", "Same here. Mind you, I'd imagined it would be completely silent in there, and those ventilation fans were really loud."),
 L("Priya", "f1", "They were. What did you make of what the manager said about the business side?"),
 L("Sam", "m2", "I thought he was very honest. He said they've had no trouble finding customers — restaurants are queuing up — and old warehouses like theirs are easy to find. It's the cost of electricity for the lighting that keeps him awake at night. That's the biggest problem for the whole industry, he reckons."),
 L("Priya", "f1", "And that's why they stick to certain crops, isn't it?"),
 L("Sam", "m2", "Right. He said they experimented with strawberries, but they weren't profitable, and tomatoes need too much height between the shelves. So it's almost all lettuce, other salad leaves and herbs."),
 L("Priya", "f1", "OK. So, how shall we split the presentation? You're better with numbers than me, so would you do the slides with the data?"),
 L("Sam", "m2", "Fine, I'll present the figures. But then I think you should start the talk — you're more confident in front of an audience."),
 L("Priya", "f1", "All right, I'll do the opening. And let's take any questions at the end together, rather than each of us dealing with our own part."),
 L("Sam", "m2", "Good idea. Now, about the introduction — I don't want to just read out a definition."),
 L("Priya", "f1", "What if we begin by asking the audience how far they think the salad in a supermarket sandwich has travelled? Get them guessing, then tell them."),
 L("Sam", "m2", "I like that. Then there's the history section. I wondered whether we even need it."),
 L("Priya", "f1", "I think we do, actually — people should know the idea isn't new. But it's far too long at the moment. Let's cut it down to about a minute."),
 L("Sam", "m2", "OK. And for how the farm actually works, the stacked shelves and the lighting, I think words aren't enough. A diagram of the layers would make it much clearer."),
 L("Priya", "f1", "Agreed. The manager did say we could film inside, but videos never seem to work properly in that lecture room, so let's not risk it."),
 L("Sam", "m2", "Fair enough. And the comparison with traditional field farming — that's our strongest material. At the moment it's in the middle."),
 L("Priya", "f1", "Then let's move it to the end, so that we finish on it. That's what people will remember."),
 L("Sam", "m2", "Perfect. I'll update the outline tonight."),
]
p3_multi = [{"n": [21, 22], "q": "Which TWO reasons do the students give for choosing vertical farming as their topic?",
  "options": ["It follows on from their previous assignment.", "They could visit a vertical farm nearby.", "Their tutor recommended it.", "Few other students had chosen it.", "They had read an article about it."],
  "answer": ["B", "D"],
  "explain": "Visiting 'the farm on the industrial estate made a huge difference', and 'practically every other group… is doing food waste'. The tutor suggested food waste, the article was 'only the headline… That wasn't really why', and the last assignment was on a different subject."}]
p3_mcq = [
 {"n": 23, "q": "What surprised Priya most during the visit to the farm?", "options": ["how little water it used", "how few people worked there", "how noisy the fans were"], "answer": "B",
  "explain": "'What I hadn't expected was that only four people run the whole place.' The water savings 'wasn't news', and it is Sam who comments on the noise."},
 {"n": 24, "q": "According to the manager, the main difficulty for vertical farms is", "options": ["finding suitable buildings.", "attracting enough customers.", "the cost of energy."], "answer": "C",
  "explain": "'It's the cost of electricity for the lighting that keeps him awake at night.' Customers and warehouses are easy to find."},
 {"n": 25, "q": "The farm mainly grows", "options": ["strawberries.", "tomatoes.", "salad leaves and herbs."], "answer": "C",
  "explain": "'it's almost all lettuce, other salad leaves and herbs'. Strawberries were not profitable and tomatoes need too much height."},
 {"n": 26, "q": "How will the students share the presentation?", "options": ["Sam will present the figures.", "Priya will deal with all the questions.", "Sam will give the opening."], "answer": "A",
  "explain": "'Fine, I'll present the figures.' Priya will start the talk, and they will answer questions together."},
]
p3_match = [
 {"n": 27, "q": "Introduction", "answer": "E", "explain": "They will begin 'by asking the audience how far they think the salad… has travelled'."},
 {"n": 28, "q": "History of the idea", "answer": "A", "explain": "Sam suggests dropping it, but Priya says 'we do [need it]… Let's cut it down to about a minute.'"},
 {"n": 29, "q": "How the farm works", "answer": "C", "explain": "'A diagram of the layers would make it much clearer.' Filming is rejected."},
 {"n": 30, "q": "Comparison with field farming", "answer": "D", "explain": "'let's move it to the end, so that we finish on it'."},
]
p3_opts = [{"key": "A", "text": "make it shorter"}, {"key": "B", "text": "add a video clip"}, {"key": "C", "text": "include a diagram"},
           {"key": "D", "text": "change its position"}, {"key": "E", "text": "ask the audience a question"}, {"key": "F", "text": "remove it completely"}]

# ------------------------------------------------------------------ PART 4
p4_script = [
 L("Lecturer", "m2", "Good morning. In today's lecture I want to look at the forces that make bridges move, and in particular at two cases in which engineers underestimated those forces. Both bridges are famous, and both changed the way bridges are designed."),
 L("Lecturer", "m2", "The first is the Tacoma Narrows Bridge in Washington State in the USA. When it opened in July 1940, it was one of the longest suspension bridges in the world, and it was strikingly elegant. The reason for that elegance was that the deck — the part that carries the road — was extremely narrow and shallow for its length. Earlier suspension bridges had been stiffened with deep, open frameworks of steel. At Tacoma, the designers used solid steel girders along each side of the deck instead. They looked neat, but they acted rather like a wall, blocking the wind instead of letting it pass through."),
 L("Lecturer", "m2", "Even while it was being built, the deck moved noticeably up and down in quite gentle winds, and the construction workers gave it the nickname 'Galloping Gertie'. Some drivers apparently enjoyed the ride. But the bridge lasted barely four months. On the seventh of November 1940, in a wind that was strong but by no means extreme, the movement changed. Instead of simply rising and falling, the deck began to twist, with one side going up as the other went down. The twisting grew larger and larger until a long section of the deck broke away and fell into the water below."),
 L("Lecturer", "m2", "Remarkably, no person was killed. The only victim was a dog that had been left inside a car abandoned on the bridge. The collapse was filmed, and that footage is still shown in physics classes all over the world. It's often presented as a simple example of resonance, but engineers today would say that is misleading. What happened is better described as aeroelastic flutter: the wind and the twisting deck fed energy into each other, so that the movement kept growing."),
 L("Lecturer", "m2", "The lessons were learned quickly. It became standard practice to test scale models of major bridge designs in a wind tunnel before construction begins. And when a replacement bridge opened at Tacoma in 1950, its deck was much deeper and was stiffened by open trusses, which allow the air to flow through the structure."),
 L("Lecturer", "m2", "The second case is much more recent: the Millennium Bridge, a footbridge across the River Thames in London. It opened in June 2000, and on the first day huge crowds walked across it. Almost immediately, it began to sway from side to side. This time the cause was not the wind but the pedestrians themselves. When a bridge moves slightly sideways, people instinctively change the way they walk in order to keep their balance — and in doing so, they push the bridge even further in the same direction."),
 L("Lecturer", "m2", "The bridge was closed only two days after it opened, and it stayed closed for almost two years while engineers worked out a solution. In the end they fitted dampers beneath the deck — devices that absorb the energy of the movement, rather like the shock absorbers in a car. Since it reopened in 2002, it has been perfectly stable. Next week, we'll look at how these lessons apply to tall buildings."),
]
p4_items = [
 {"n": 31, "q": "The deck was very narrow and ________ for its length.", "answer": ["shallow"], "explain": "'the deck… was extremely narrow and shallow for its length'."},
 {"n": 32, "q": "Solid steel ________ along each side blocked the wind.", "answer": ["girders"], "explain": "'the designers used solid steel girders along each side of the deck… blocking the wind'."},
 {"n": 33, "q": "The bridge lasted only four ________.", "answer": ["months"], "explain": "'the bridge lasted barely four months'."},
 {"n": 34, "q": "On the day of the collapse, the deck started to ________.", "answer": ["twist"], "explain": "'Instead of simply rising and falling, the deck began to twist'."},
 {"n": 35, "q": "The only victim was a ________.", "answer": ["dog"], "explain": "'The only victim was a dog that had been left inside a car'."},
 {"n": 36, "q": "Film of the collapse is shown in ________ classes.", "answer": ["physics"], "explain": "'that footage is still shown in physics classes all over the world'."},
 {"n": 37, "q": "Models of new designs are now tested in a wind ________.", "answer": ["tunnel"], "explain": "'test scale models… in a wind tunnel before construction begins'."},
 {"n": 38, "q": "The 1950 bridge was stiffened by open ________.", "answer": ["trusses"], "explain": "'stiffened by open trusses, which allow the air to flow through'."},
 {"n": 39, "q": "Millennium Bridge: closed only two ________ after opening.", "answer": ["days"], "explain": "'closed only two days after it opened'. 'Almost two years' is how long it stayed closed."},
 {"n": 40, "q": "The movement was stopped by fitting ________ beneath the deck.", "answer": ["dampers"], "explain": "'they fitted dampers beneath the deck — devices that absorb the energy of the movement'."},
]

listening = {"minutes": 30, "instructions": "Answer all 40 questions. You will hear each recording ONCE. Write your answers as you listen (10 minutes' transfer time in the paper test, 2 minutes on computer).", "parts": [
 {"title": "Part 1 · Questions 1–10", "context": "A man phones a farmers' market to book a stall.", "script": p1_script, "groups": [
  {"type": "gap", "tag": "form", "title": "Greenfield Farmers' Market — Stall booking", "instruction": "Complete the form below. Write", "wordLimit": "ONE WORD AND/OR A NUMBER for each answer.", "items": p1_items}]},
 {"title": "Part 2 · Questions 11–20", "context": "A guide introduces a heritage walk around Hollins Vale, a former mill town.", "script": p2_script, "groups": [
  {"type": "mcq", "tag": "mcq", "instruction": "Questions 11–15. Choose the correct letter, A, B or C.", "items": p2_mcq},
  {"type": "match", "tag": "matching", "instruction": "Questions 16–20. What can visitors do at each of the following places on the walk? Choose FIVE answers from the box, A–G.", "options": p2_opts, "items": p2_match}]},
 {"title": "Part 3 · Questions 21–30", "context": "Two students, Priya and Sam, plan a presentation about a vertical farm they visited.", "script": p3_script, "groups": [
  {"type": "multi", "tag": "multi", "instruction": "Questions 21–22. Choose TWO letters, A–E.", "items": p3_multi},
  {"type": "mcq", "tag": "mcq", "instruction": "Questions 23–26. Choose the correct letter, A, B or C.", "items": p3_mcq},
  {"type": "match", "tag": "matching", "instruction": "Questions 27–30. What do the students decide to do with each section of their presentation? Choose FOUR answers from the box, A–F.", "options": p3_opts, "items": p3_match}]},
 {"title": "Part 4 · Questions 31–40", "context": "An engineering lecture about why bridges move.", "script": p4_script, "groups": [
  {"type": "gap", "tag": "notes", "title": "When bridges move", "instruction": "Complete the notes below. Write", "wordLimit": "ONE WORD ONLY for each answer.", "items": p4_items}]},
]}

test = {"id": "ielts-listening-01", "exam": "ielts", "title": "IELTS Listening Test 1", "listening": listening}
balance_test(test)
# 3-option items: the shared pattern leaves too many A answers, so spread them B, C, A, C, A, B…
from balance import _move
TARGET3 = [1, 2, 0, 2, 0, 1, 1, 2, 0]
k = 0
for part in listening["parts"]:
    for g in part["groups"]:
        if g["type"] != "mcq": continue
        for it in g["items"]:
            idx = ord(it["answer"]) - 65; t = TARGET3[k % len(TARGET3)]
            it["options"] = _move(it["options"], idx, t); it["answer"] = chr(65 + t); k += 1
json.dump(test, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ielts-listening-01 ok')
