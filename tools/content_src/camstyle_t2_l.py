from camstyle_common import *

P1_SCRIPT = [
    S("Assistant", "f2", "Hello, Riverside Sports Centre, Hannah speaking."),
    S("Caller", "m1", "Hi. I'm thinking of joining the centre and I wanted to ask about membership."),
    S("Assistant", "f2", "Of course. We have three types: Off-Peak, Standard and Premium. Off-Peak lets you use the gym and pool on weekdays before four o'clock. Standard is any time, and Premium adds the classes and the sauna."),
    S("Caller", "m1", "I'm mainly interested in swimming, and I can only come after work, so Off-Peak won't do. Do I need the classes?"),
    S("Assistant", "f2", "Not if you just want the pool. Standard would be fine for you."),
    S("Caller", "m1", "OK, Standard, then. How much is that?"),
    S("Assistant", "f2", "It's thirty-eight pounds a month, or you can pay four hundred and twenty for the year, which works out a bit cheaper."),
    S("Caller", "m1", "I'll pay monthly to start with. Is there a joining fee?"),
    S("Assistant", "f2", "Normally twenty-five pounds, but there's no joining fee this month because of our anniversary."),
    S("Caller", "m1", "Great timing. Can I sign up over the phone?"),
    S("Assistant", "f2", "I can take your details now, and then you'll need to come in for a short induction. Can I have your name?"),
    S("Caller", "m1", "It's Marcus Fielding. F-I-E-L-D-I-N-G."),
    S("Assistant", "f2", "And your address, Marcus?"),
    S("Caller", "m1", "Flat 4, 27 Quarry Road."),
    S("Assistant", "f2", "Quarry, Q-U-A-R-R-Y? And the postcode?"),
    S("Caller", "m1", "That's right. The postcode is BR5 9TL."),
    S("Assistant", "f2", "Thank you. Now, the induction. It takes about forty minutes and a trainer shows you how to use the equipment safely. Even if you only swim, we ask everyone to do it. The next free slots are Thursday at six thirty or Friday at seven."),
    S("Caller", "m1", "Thursday's no good, I've got football. Friday, please."),
    S("Assistant", "f2", "Friday at seven. Please bring some photo ID, because we'll take your picture for the membership card. You don't need a swimming costume for the induction, just comfortable clothes."),
    S("Caller", "m1", "Photo ID. Got it. And is there anywhere to leave my bike?"),
    S("Assistant", "f2", "There's a covered rack at the side entrance, but you'll need your own lock. And one more thing — the pool is closed every Monday morning until eleven for cleaning, so don't come then."),
    S("Caller", "m1", "Good to know. Thanks for your help."),
]
P1 = {
    "title": "Part 1 · Questions 1–10",
    "context": "A man phones a sports centre to ask about joining.",
    "script": P1_SCRIPT,
    "groups": [G("gap", "form", "Questions 1–10. Complete the form below. Write", [
        gap(1, "Membership type: ________", "Standard", "Off-Peak is weekdays before 4 only, and he comes after work; he does not need classes, so Standard."),
        gap(2, "Main activity: ________", "swimming", "'I'm mainly interested in swimming.'"),
        gap(3, "Monthly cost: £________", ["38", "thirty-eight"], "'It's thirty-eight pounds a month.' £420 is the annual price, which he does not choose."),
        gap(4, "Joining fee: none this ________", "month", "Normally £25, but 'there's no joining fee this month' because of the anniversary."),
        gap(5, "Name: Marcus ________", "Fielding", "Spelled F-I-E-L-D-I-N-G."),
        gap(6, "Address: Flat 4, 27 ________ Road", "Quarry", "Spelled Q-U-A-R-R-Y."),
        gap(7, "Induction day: ________ at 7 p.m.", "Friday", "He has football on Thursday, so chooses Friday at seven."),
        gap(8, "Bring: ________", "photo ID", "'Please bring some photo ID.' A swimming costume is not needed."),
        gap(9, "Bike: covered rack — bring a ________", "lock", "'You'll need your own lock.'"),
        gap(10, "Pool closed on Monday mornings for ________", "cleaning", "'Closed every Monday morning until eleven for cleaning.'"),
    ], title="Riverside Sports Centre — New member", wordLimit="NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.")],
}

P2_SCRIPT = [
    S("Guide", "f1", "Good morning, everyone, and welcome to Calder Mill, one of the last working cotton mills in the north of England. Before we start, a few practical points. Please keep your phones on silent, and while you're welcome to take photos, we ask you not to use a flash in the weaving shed, because it can startle the operators who demonstrate the machines."),
    S("Guide", "f1", "The mill was built in 1832 by the Barraclough family. Many people think it closed because of competition from overseas, and that certainly played a part, but the real reason was a fire in 1969 that destroyed the spinning floor. The insurance didn't cover the cost of rebuilding, so production stopped. The building was bought by a local trust in 1985 and opened as a museum three years later."),
    S("Guide", "f1", "What makes Calder Mill special is that it still produces cloth. We sell it in the shop, and every metre helps to pay for the upkeep of the building, which is why our entry fee is lower than at many similar museums. In fact, almost half our income now comes from textile sales."),
    S("Guide", "f1", "Now, let me explain the layout before we split into groups. We're standing in the Entrance Hall. Straight ahead of you is the Engine House, which contains the steam engine that powered the whole mill. It's run on the first Sunday of every month, so if you'd like to see it working, you'll need to come back then — today it's still."),
    S("Guide", "f1", "To the left of the Engine House is the Weaving Shed. This is the noisiest part of the mill, and we provide ear defenders at the door, which you must wear while the looms are running. It's also where you'll see our oldest loom, from 1880, still in use."),
    S("Guide", "f1", "On the first floor, above the shed, is the Workers' Gallery. It tells the story of the people who worked here, including children as young as nine. There are recordings of former workers that you can listen to, and many visitors find this the most moving part of the tour."),
    S("Guide", "f1", "Next to the gallery is the Dye Room. This used to be where cloth was coloured, and now it's our education centre. School groups come here for workshops, but today it's being redecorated, so I'm afraid it's closed to visitors."),
    S("Guide", "f1", "The Counting House, where the managers kept their accounts, is now our café. It has the best view of the river, and the cakes are made by volunteers. And finally, the Warehouse at the back has become our shop, where you can buy the cloth that's woven here, as well as books and souvenirs. If you buy cloth today, mention the tour and you'll get ten per cent off."),
    S("Guide", "f1", "Right, let's begin with the Weaving Shed. Please collect your ear defenders on the way in."),
]
P2 = {
    "title": "Part 2 · Questions 11–20",
    "context": "A guide gives a tour of a working textile mill museum.",
    "script": P2_SCRIPT,
    "groups": [
        G("mcq", "mcq", "Questions 11–14. Choose the correct letter, A, B or C.", [
            mcq(11, "Visitors are asked not to use a flash in the weaving shed because", ["it can damage the old machines.", "it may disturb the people working there.", "photography is not allowed in that area."], "B", "A flash 'can startle the operators who demonstrate the machines'. Photos are allowed."),
            mcq(12, "What was the main reason the mill stopped production?", ["a fire that damaged part of it", "competition from overseas", "a decision by the Barraclough family"], "A", "Overseas competition 'played a part', but 'the real reason was a fire in 1969'."),
            mcq(13, "Why is the entry fee relatively low?", ["The trust receives government money.", "Volunteers run most of the museum.", "The mill earns money from selling cloth."], "C", "Cloth sales help pay for upkeep, 'which is why our entry fee is lower'."),
            mcq(14, "What does the guide say about the steam engine?", ["It is only operated once a month.", "It was replaced in 1985.", "It can be seen working today."], "A", "'It's run on the first Sunday of every month… today it's still.'"),
        ]),
        G("match", "matching", "Questions 15–20. What does the guide say about each part of the mill? Choose SIX answers from the box and write the correct letter, A–H.", [
            item(15, "Engine House", "F", "It 'contains the steam engine that powered the whole mill'."),
            item(16, "Weaving Shed", "A", "Ear defenders 'must' be worn while the looms are running."),
            item(17, "Workers' Gallery", "E", "Visitors can listen to recordings of former workers."),
            item(18, "Dye Room", "C", "'It's being redecorated, so I'm afraid it's closed to visitors.'"),
            item(19, "Counting House", "H", "Now the café, with 'the best view of the river'."),
            item(20, "Warehouse", "D", "The shop: mention the tour for ten per cent off cloth."),
        ], options=opts(("A", "visitors must wear protective equipment"), ("B", "suitable for young children"), ("C", "not open today"), ("D", "offers a discount to tour members"), ("E", "includes personal accounts of the past"), ("F", "source of power for the building"), ("G", "contains the oldest building on the site"), ("H", "has views over the water"))),
    ],
}

P3_SCRIPT = [
    S("Lecturer", "m2", "So, Jun and Priya, your presentation is on food packaging waste. Where have you got to?"),
    S("Jun", "m1", "We've collected the data from the campus cafés. Every day for a week we counted the packaging thrown away at the three main outlets."),
    S("Priya", "f2", "And it was much more than we expected. The biggest category wasn't coffee cups, which is what everyone talks about. It was the plastic film around sandwiches and salads."),
    S("Lecturer", "m2", "Interesting. Why do you think that's overlooked?"),
    S("Jun", "m1", "Because it's light, so people don't notice the volume. But it can't be recycled with the other plastics, so it all goes to landfill."),
    S("Lecturer", "m2", "Good. And what did the café managers say?"),
    S("Priya", "f2", "They were more open than we'd thought. One of them actually wants to change suppliers, but she said the alternatives cost about twice as much, and the university sets the prices, so she can't pass the cost on."),
    S("Lecturer", "m2", "So the obstacle is financial and it's partly institutional. That's an important finding. Now, you mentioned a survey of students?"),
    S("Jun", "m1", "Yes, we asked two hundred students whether they'd bring their own containers. Seventy per cent said yes."),
    S("Lecturer", "m2", "And how many actually do?"),
    S("Priya", "f2", "We watched for three lunchtimes. Fewer than five per cent."),
    S("Lecturer", "m2", "That gap between what people say and what they do is well documented. You should discuss it, not just report the survey figure. What explains it, in your view?"),
    S("Jun", "m1", "Mostly convenience. People don't want to carry a container around all day."),
    S("Priya", "f2", "I'd say it's more that nobody else is doing it, so it feels odd. When we looked at a university in Denmark where it's normal, the rate was over forty per cent."),
    S("Lecturer", "m2", "Both points are worth including. Now, for your recommendations section. What were you planning?"),
    S("Jun", "m1", "First, a deposit scheme for reusable boxes. You pay a pound, take your food in a box, and get the pound back when you return it."),
    S("Lecturer", "m2", "That's been tried elsewhere, and it works well, but be clear about who would wash the boxes. That's usually the hidden cost."),
    S("Priya", "f2", "Then, a discount for people who bring their own cup."),
    S("Lecturer", "m2", "Research suggests that discounts have very little effect. A small charge for disposable cups works much better, because people hate losing money more than they like saving it. I'd switch that round."),
    S("Jun", "m1", "And a poster campaign?"),
    S("Lecturer", "m2", "On its own, posters rarely change behaviour. Keep it, but present it as support for the other measures, not as a solution."),
    S("Priya", "f2", "Finally, we thought about asking the university to ban plastic film altogether."),
    S("Lecturer", "m2", "That's the most ambitious idea, and the one I'd put first. You've shown it's the biggest problem, so lead with it."),
]
P3 = {
    "title": "Part 3 · Questions 21–30",
    "context": "Two students discuss their presentation on food packaging waste with a lecturer.",
    "script": P3_SCRIPT,
    "groups": [
        G("mcq", "mcq", "Questions 21–25. Choose the correct letter, A, B or C.", [
            mcq(21, "What was the largest type of packaging waste the students found?", ["coffee cups", "plastic film", "cardboard boxes"], "B", "'The biggest category wasn't coffee cups… It was the plastic film around sandwiches and salads.'"),
            mcq(22, "According to Jun, the plastic film is a problem mainly because", ["it is difficult to separate from food.", "it is too expensive to collect.", "it cannot be recycled with other plastics."], "C", "'It can't be recycled with the other plastics, so it all goes to landfill.'"),
            mcq(23, "What prevents the café manager from changing suppliers?", ["She cannot raise her prices.", "She has a long contract.", "Her customers prefer plastic."], "A", "Alternatives cost twice as much and 'the university sets the prices, so she can't pass the cost on'."),
            mcq(24, "What does the lecturer say about the survey results?", ["The sample was too small.", "The difference between words and actions should be discussed.", "The questions were badly worded."], "B", "'That gap between what people say and what they do… You should discuss it.'"),
            mcq(25, "Priya believes students rarely bring containers because", ["it is not a social norm.", "they forget to bring them.", "it is inconvenient."], "A", "Priya: 'nobody else is doing it, so it feels odd'. Convenience is Jun's view."),
        ]),
        G("match", "matching", "Questions 26–30. What does the lecturer advise about each recommendation? Choose FIVE answers from the box and write the correct letter, A–G.", [
            item(26, "deposit scheme for boxes", "E", "'Be clear about who would wash the boxes. That's usually the hidden cost.'"),
            item(27, "discount for own cup", "B", "'A small charge for disposable cups works much better… I'd switch that round.'"),
            item(28, "poster campaign", "G", "'Present it as support for the other measures, not as a solution.'"),
            item(29, "ban on plastic film", "A", "'The one I'd put first… lead with it.'"),
            item(30, "survey figure", "D", "'You should discuss it, not just report the survey figure.' — explain the gap."),
        ], options=opts(("A", "present it first"), ("B", "replace it with a charge"), ("C", "remove it"), ("D", "explain rather than just state it"), ("E", "explain a practical detail"), ("F", "find more evidence"), ("G", "describe it as a supporting measure"))),
    ],
}

P4_SCRIPT = [
    S("Lecturer", "f1", "This morning I'm going to talk about coral reefs, and specifically about the techniques scientists are developing to help them recover from damage."),
    S("Lecturer", "f1", "First, some background. Although reefs cover less than one per cent of the ocean floor, they support around a quarter of all marine species. Corals themselves are animals, but they depend on tiny algae that live inside their tissue. The algae provide the coral with food through photosynthesis, and they also give coral its colour. When the water becomes too warm, the coral expels the algae and turns white. This is known as bleaching. A bleached coral isn't dead, but if high temperatures continue for several weeks, it will starve."),
    S("Lecturer", "f1", "The most widely used restoration method is coral gardening. Small fragments of healthy coral are attached to structures in an underwater nursery. These are often shaped like trees, made from plastic pipes, and the fragments hang from the branches like decorations. Because they're off the seabed, they're protected from sediment and grow quickly. After six to twelve months, they're planted back onto the reef."),
    S("Lecturer", "f1", "The limitation of gardening is that it relies on divers doing everything by hand, which makes it slow and expensive. A single hectare can cost hundreds of thousands of dollars to restore. So researchers have been looking at ways to work on a larger scale. One approach involves collecting the eggs and sperm that corals release during their annual spawning event, which usually happens a few nights after a full moon. The larvae are raised in tanks and then released in large numbers over damaged reefs."),
    S("Lecturer", "f1", "A second line of research focuses on heat tolerance. Some coral colonies survive bleaching events that kill their neighbours. Scientists are breeding these survivors to produce corals that are more resistant to warm water. This is sometimes called assisted evolution. It's controversial, because some people worry about interfering with natural processes, but supporters argue that without it, many reefs will not survive the coming decades."),
    S("Lecturer", "f1", "A third area is sound. A healthy reef is a noisy place, full of the clicks and grunts of fish and shrimp. When a reef is degraded, it falls silent, and young fish searching for a home tend to avoid it. In one experiment in Australia, researchers placed underwater loudspeakers on dead patches of reef and played recordings of healthy reefs. Twice as many fish settled there as on silent patches, and those fish helped the reef to recover by grazing on seaweed."),
    S("Lecturer", "f1", "Finally, I must stress that none of these techniques is a solution in itself. Restoration can buy time, but unless we reduce the warming of the oceans, the damage will happen faster than we can repair it. Restoration should be seen as a complement to cutting emissions, not a replacement for it."),
]
P4 = {
    "title": "Part 4 · Questions 31–40",
    "context": "A lecture about coral reef restoration.",
    "script": P4_SCRIPT,
    "groups": [G("gap", "notes", "Questions 31–40. Complete the notes below. Write", [
        gap(31, "Reefs support about a ________ of marine species.", "quarter", "'They support around a quarter of all marine species.'"),
        gap(32, "Algae give coral food and its ________.", "colour", "'They also give coral its colour.'"),
        gap(33, "Bleached coral will ________ if heat continues for weeks.", "starve", "'If high temperatures continue for several weeks, it will starve.'"),
        gap(34, "Nursery structures are often shaped like ________.", "trees", "'These are often shaped like trees, made from plastic pipes.'"),
        gap(35, "Off the seabed, fragments are protected from ________.", "sediment", "'They're protected from sediment and grow quickly.'"),
        gap(36, "Gardening is slow and ________ because divers work by hand.", "expensive", "'Which makes it slow and expensive.'"),
        gap(37, "Spawning usually happens a few nights after a full ________.", "moon", "'A few nights after a full moon.'"),
        gap(38, "Breeding survivors is called assisted ________.", "evolution", "'This is sometimes called assisted evolution.'"),
        gap(39, "Loudspeakers played recordings of healthy reefs; ________ as many fish settled.", "twice", "'Twice as many fish settled there.'"),
        gap(40, "Fish helped recovery by grazing on ________.", "seaweed", "'Those fish helped the reef to recover by grazing on seaweed.'"),
    ], title="Restoring coral reefs", wordLimit="ONE WORD ONLY for each answer.")],
}

LISTENING = {"minutes": 30, "instructions": "Answer all 40 questions. Write your answers as you listen.", "parts": [P1, P2, P3, P4]}
