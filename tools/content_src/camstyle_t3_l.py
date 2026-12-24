from camstyle_common import *

P1_SCRIPT = [
    S("Officer", "m2", "Lost property office, Northgate Station. How can I help you?"),
    S("Woman", "f1", "Hello. I left a bag on a train yesterday and I'm hoping someone handed it in."),
    S("Officer", "m2", "I'll take some details and check. Which train were you on?"),
    S("Woman", "f1", "The 17.42 from Leeds. It arrives here at about half past six."),
    S("Officer", "m2", "17.42 from Leeds. And where were you sitting?"),
    S("Woman", "f1", "In coach C. I put the bag on the rack above my seat and completely forgot it when I got off."),
    S("Officer", "m2", "Can you describe the bag?"),
    S("Woman", "f1", "It's a small backpack, dark green, made of canvas. It's got a leather strap at the top, and there's a badge on the front pocket with a picture of a lighthouse on it."),
    S("Officer", "m2", "A lighthouse. That's helpful. What was inside?"),
    S("Woman", "f1", "My laptop, which is the main worry, a blue water bottle, and a library book — a history of the railways, actually, which is a bit embarrassing. Oh, and a pair of reading glasses in a black case."),
    S("Officer", "m2", "No wallet or keys?"),
    S("Woman", "f1", "No, luckily I had those in my coat."),
    S("Officer", "m2", "Right, can I have your name?"),
    S("Woman", "f1", "Helena Marsh. M-A-R-S-H."),
    S("Officer", "m2", "And a phone number?"),
    S("Woman", "f1", "It's 0161 498 3307."),
    S("Officer", "m2", "Thank you. I've had a look on the system and there is a green backpack logged from that service. I can't confirm the contents over the phone, but if it's yours, you can collect it here. We're open from eight until eight on weekdays, and until four on Saturdays. We're closed on Sundays."),
    S("Woman", "f1", "I'll come tomorrow. Is there a charge?"),
    S("Officer", "m2", "There's a handling fee of three pounds for items under a certain value, but for anything containing electronics it's five pounds, because we keep them in a secure store."),
    S("Officer", "m2", "And please bring something with your address on it, like a utility bill or a bank statement, as well as photo identification. We need both."),
    S("Woman", "f1", "A bank statement should be fine. Where exactly is the office?"),
    S("Officer", "m2", "It's on the lower level, next to the left-luggage lockers. Go down the escalator by platform two, and it's on your right, opposite the pharmacy."),
    S("Woman", "f1", "Thank you so much."),
]
P1 = {
    "title": "Part 1 · Questions 1–10",
    "context": "A woman phones a railway station's lost property office.",
    "script": P1_SCRIPT,
    "groups": [G("gap", "form", "Questions 1–10. Complete the form below. Write", [
        gap(1, "Train: the ________ from Leeds", ["17.42", "17:42"], "'The 17.42 from Leeds.' 6.30 is the arrival time."),
        gap(2, "Seat: coach ________", "C", "'In coach C.'"),
        gap(3, "Item: small dark green backpack made of ________", "canvas", "'Dark green, made of canvas.' The strap is leather."),
        gap(4, "Distinguishing feature: badge showing a ________", "lighthouse", "'A badge on the front pocket with a picture of a lighthouse.'"),
        gap(5, "Contents: laptop, water bottle, library ________, glasses", "book", "'A library book — a history of the railways.'"),
        gap(6, "Name: Helena ________", "Marsh", "Spelled M-A-R-S-H."),
        gap(7, "Office closes at ________ p.m. on Saturdays", ["4", "four"], "'Until four on Saturdays.' Weekdays close at eight."),
        gap(8, "Handling fee: £________", ["5", "five"], "Items with electronics cost five pounds; the bag contains a laptop. £3 is for other items."),
        gap(9, "Bring: photo ID and a ________ showing address", "bank statement", "She says 'A bank statement should be fine.'"),
        gap(10, "Location: lower level, opposite the ________", "pharmacy", "'On your right, opposite the pharmacy.'"),
    ], title="Northgate Station — Lost property report", wordLimit="NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.")],
}

P2_SCRIPT = [
    S("Coordinator", "f2", "Hi everyone, and thanks for volunteering at the Meadowlands Music Festival this year. I'm Zoe, the volunteer coordinator. I'll go through the main points now, and you'll get everything in writing by email tonight."),
    S("Coordinator", "f2", "First, your shifts. Every volunteer works three shifts of six hours over the weekend. In return you get a free ticket for the whole festival, and you can watch any performance when you're not on duty. You'll also get meals in the volunteers' tent during your shifts, and you can camp in the volunteer campsite, which has hot showers — something the public campsites don't have, so that's a real bonus. Unfortunately we can't pay travel expenses this year."),
    S("Coordinator", "f2", "Now, what to bring. You'll be given two volunteer T-shirts, so please don't bring your own. What you do need is a waterproof jacket and comfortable boots, because if it rains the site turns to mud very quickly. And a reusable water bottle — there are free refill points everywhere."),
    S("Coordinator", "f2", "Let me tell you about the different teams. You've already chosen your preferences, and I'll confirm them by email."),
    S("Coordinator", "f2", "The Welcome team works at the main gates, checking tickets and giving out wristbands. It's the busiest team on Friday afternoon, when most people arrive, but it's very quiet after that."),
    S("Coordinator", "f2", "The Green team is responsible for recycling. You'll be helping people sort their rubbish at the recycling points. It's not glamorous, but it makes a huge difference — last year we recycled sixty per cent of the waste on site. Green team volunteers also get first choice of shifts, as a thank you."),
    S("Coordinator", "f2", "The Information team staffs the two help desks. You'll need to know the site map really well, so there's an extra training session on Thursday evening for this team only."),
    S("Coordinator", "f2", "Then there's the Family Zone team. You'll run craft activities for children aged four to twelve. Everyone in this team must have a background check before the festival, so if you've chosen it and haven't sent your form back yet, please do so by Monday."),
    S("Coordinator", "f2", "The Stage team helps the crew move equipment between performances. This involves a lot of lifting, and the shifts often run late into the night, finishing after midnight."),
    S("Coordinator", "f2", "Finally, the Accessibility team assists visitors with disabilities, for example on the viewing platforms beside each stage. You'll work in pairs, and several of last year's volunteers in this team told us it was the most rewarding thing they'd ever done."),
    S("Coordinator", "f2", "Right, any questions before we look at the site map?"),
]
P2 = {
    "title": "Part 2 · Questions 11–20",
    "context": "A coordinator briefs volunteers at a music festival.",
    "script": P2_SCRIPT,
    "groups": [
        G("multi", "multi", "Questions 11–12. Choose TWO letters, A–E.", [
            multi([11, 12], "Which TWO benefits do volunteers receive?", ["payment for travel", "access to hot showers", "a festival T-shirt of their choice", "a ticket for the whole event", "free accommodation in a hotel"], ["B", "D"], "Volunteers get a free festival ticket (D) and the volunteer campsite has hot showers (B). Travel is not paid, T-shirts are provided (not chosen), and there is no hotel."),
        ]),
        G("multi", "multi", "Questions 13–14. Choose TWO letters, A–E.", [
            multi([13, 14], "Which TWO things should volunteers bring?", ["their own T-shirts", "a waterproof jacket", "a torch", "a reusable water bottle", "a sleeping bag"], ["B", "D"], "'What you do need is a waterproof jacket… And a reusable water bottle.' They should not bring T-shirts."),
        ]),
        G("match", "matching", "Questions 15–20. What does the coordinator say about each team? Choose SIX answers from the box and write the correct letter, A–H.", [
            item(15, "Welcome team", "G", "'The busiest team on Friday afternoon… very quiet after that.'"),
            item(16, "Green team", "C", "Green team volunteers 'get first choice of shifts'."),
            item(17, "Information team", "A", "'There's an extra training session on Thursday evening for this team only.'"),
            item(18, "Family Zone team", "E", "'Everyone in this team must have a background check before the festival.'"),
            item(19, "Stage team", "H", "'The shifts often run late into the night, finishing after midnight.'"),
            item(20, "Accessibility team", "B", "Former volunteers said 'it was the most rewarding thing they'd ever done'."),
        ], options=opts(("A", "requires additional training"), ("B", "found especially satisfying by past volunteers"), ("C", "can choose their shifts before others"), ("D", "works mainly alone"), ("E", "must complete a check in advance"), ("F", "needs volunteers with musical experience"), ("G", "has an uneven workload"), ("H", "may finish work very late"))),
    ],
}

P3_SCRIPT = [
    S("Tutor", "m1", "So, Ellie and Sam, your assignment is on whether historical novels can be useful sources for historians. How's it going?"),
    S("Ellie", "f2", "We've chosen three novels set in the industrial revolution, and we've been comparing them with letters and factory records from the same period."),
    S("Tutor", "m1", "Good. What have you found so far?"),
    S("Sam", "m2", "The biggest surprise was how accurate the details of daily life were. The descriptions of food, clothes and working hours matched the records almost exactly."),
    S("Ellie", "f2", "Where they're less reliable is on dates and on real events. One novel moves a famous strike forward by five years to fit the plot."),
    S("Tutor", "m1", "That's typical. Novelists are interested in a good story, not chronology. Did you find any explanation for why the everyday details were so accurate?"),
    S("Sam", "m2", "Two of the authors had actually worked in mills when they were young, so they were writing from memory."),
    S("Tutor", "m1", "Which raises its own question, doesn't it? Memory isn't always reliable either."),
    S("Ellie", "f2", "That's what I said, but Sam thinks a first-hand memory is still more valuable than a modern writer's research."),
    S("Tutor", "m1", "You can present both views. That disagreement could actually make a good section of the essay. Now, how are you planning to structure it?"),
    S("Sam", "m2", "We thought we'd start with a summary of each novel."),
    S("Tutor", "m1", "I'd advise against that. Your reader doesn't need the plots in detail, and it uses up a lot of words. Organise it by theme instead — working conditions, family life, protest — and bring in the novels as evidence under each theme."),
    S("Ellie", "f2", "OK, that makes sense. What about the factory records? Some of them are hard to read."),
    S("Tutor", "m1", "The county archive has typed transcripts of many of them. Ask the archivist, she's very helpful. It'll save you weeks."),
    S("Sam", "m2", "Great. And for secondary reading, we've got quite a long list. Could you tell us which are the most useful?"),
    S("Tutor", "m1", "Let me see. Robertson's book on the novel and society is a classic, but it's quite old now, so read it for the general argument but don't rely on its statistics."),
    S("Ellie", "f2", "What about Chen's article?"),
    S("Tutor", "m1", "That's essential. It's short and it deals directly with your question. Make sure you read it first."),
    S("Sam", "m2", "And the collection edited by Patel?"),
    S("Tutor", "m1", "Only one chapter is relevant, the one on women's work. You can skip the rest."),
    S("Ellie", "f2", "There's also a website with extracts from workers' diaries."),
    S("Tutor", "m1", "Be careful with that one. It's run by enthusiasts rather than historians, and some of the extracts don't say where they come from. Only use extracts you can trace to an original document."),
    S("Sam", "m2", "And the documentary we watched?"),
    S("Tutor", "m1", "It's entertaining, but it's not an academic source. Don't cite it in the essay."),
]
P3 = {
    "title": "Part 3 · Questions 21–30",
    "context": "Two students discuss a history assignment with their tutor.",
    "script": P3_SCRIPT,
    "groups": [
        G("mcq", "mcq", "Questions 21–25. Choose the correct letter, A, B or C.", [
            mcq(21, "What surprised the students most about the novels?", ["their accurate descriptions of everyday life", "their use of real historical figures", "the way they described protests"], "A", "'The biggest surprise was how accurate the details of daily life were.'"),
            mcq(22, "In which area were the novels least reliable?", ["clothing and food", "dates of real events", "working hours"], "B", "'Where they're less reliable is on dates and on real events.'"),
            mcq(23, "Why were two authors able to describe mill life accurately?", ["They had studied factory records.", "They interviewed former workers.", "They had worked in mills themselves."], "C", "'Two of the authors had actually worked in mills when they were young.'"),
            mcq(24, "What does the tutor suggest about the students' disagreement?", ["They should resolve it before writing.", "It could be included in the essay.", "Sam's view is more convincing."], "B", "'You can present both views. That disagreement could actually make a good section.'"),
            mcq(25, "How does the tutor advise them to organise the essay?", ["by theme", "by novel", "by date"], "A", "'Organise it by theme instead — working conditions, family life, protest.'"),
        ]),
        G("match", "matching", "Questions 26–30. What does the tutor say about each source? Choose FIVE answers from the box and write the correct letter, A–G.", [
            item(26, "Robertson's book", "D", "'Read it for the general argument but don't rely on its statistics.'"),
            item(27, "Chen's article", "A", "'That's essential… Make sure you read it first.'"),
            item(28, "Patel's collection", "F", "'Only one chapter is relevant… You can skip the rest.'"),
            item(29, "diary website", "G", "'Only use extracts you can trace to an original document.'"),
            item(30, "documentary", "C", "'It's not an academic source. Don't cite it in the essay.'"),
        ], options=opts(("A", "read this before the others"), ("B", "contains the most recent research"), ("C", "should not be referred to in the essay"), ("D", "some of its data is out of date"), ("E", "is difficult to obtain"), ("F", "read only part of it"), ("G", "check where material comes from"))),
    ],
}

P4_SCRIPT = [
    S("Lecturer", "m1", "Today I want to look at the history of public time — how communities measured time, and how the modern idea of a single, standard time came about."),
    S("Lecturer", "m1", "For most of history, time was local. People told the time by the position of the sun, and noon was simply the moment when the sun was highest in the sky. Because the sun appears to move from east to west, noon in a town a hundred kilometres to the east arrived several minutes earlier than in a town to the west. Nobody minded, because nobody travelled fast enough to notice."),
    S("Lecturer", "m1", "The first public clocks appeared on church towers in Europe in the late thirteenth century. Early mechanical clocks were extremely inaccurate — they could gain or lose fifteen minutes a day — so they had to be regularly corrected using a sundial. Many early clocks didn't even have a face. Instead, they struck a bell on the hour, which is where the word 'clock' comes from: it's related to the old French and Latin words for bell."),
    S("Lecturer", "m1", "Accuracy improved dramatically in the seventeenth century, when the Dutch scientist Christiaan Huygens built the first pendulum clock. Suddenly clocks could keep time to within about a minute a day. This allowed towns to add minute hands to their public clocks, which had previously shown only the hour."),
    S("Lecturer", "m1", "But it was the railways that forced the change to standard time. When trains began running across Britain in the 1830s and 40s, local time became a serious problem. A timetable might show a train leaving one town at ten o'clock and arriving at another, but which ten o'clock? Different railway companies used different times, and passengers frequently missed connections. In 1840 the Great Western Railway decided to use London time at all its stations, and other companies soon followed. Time signals were sent along telegraph wires so that station clocks could be set accurately. Some towns resisted at first; for years the clock in Bristol had two minute hands, one showing local time and the other showing London time."),
    S("Lecturer", "m1", "By 1855, almost all public clocks in Britain showed London time, but it wasn't until 1880 that this became law. In large countries such as the United States, a single time was impossible, so the railways divided the country into time zones in 1883. The following year, an international conference in Washington chose the meridian at Greenwich in London as the starting point for the world's time zones."),
    S("Lecturer", "m1", "Today our clocks are synchronised by atomic clocks, which are accurate to within a second over millions of years. And interestingly, the debate hasn't completely gone away: some scientists argue that daylight saving time, when clocks change twice a year, damages our sleep, and several countries are considering abolishing it."),
]
P4 = {
    "title": "Part 4 · Questions 31–40",
    "context": "A lecture on the history of public timekeeping.",
    "script": P4_SCRIPT,
    "groups": [G("gap", "notes", "Questions 31–40. Complete the notes below. Write", [
        gap(31, "Local time: noon was when the ________ was highest.", "sun", "'Noon was simply the moment when the sun was highest in the sky.'"),
        gap(32, "Early church clocks were corrected using a ________.", "sundial", "'They had to be regularly corrected using a sundial.'"),
        gap(33, "Many early clocks struck a ________ instead of having a face.", "bell", "'They struck a bell on the hour.'"),
        gap(34, "Huygens invented the ________ clock in the 17th century.", "pendulum", "'Huygens built the first pendulum clock.'"),
        gap(35, "Better accuracy meant public clocks could add ________ hands.", "minute", "'This allowed towns to add minute hands.'"),
        gap(36, "Different times caused passengers to miss ________.", "connections", "'Passengers frequently missed connections.'"),
        gap(37, "Time signals were sent along ________ wires.", "telegraph", "'Time signals were sent along telegraph wires.'"),
        gap(38, "Bristol's clock showed both local and ________ time.", "London", "'One showing local time and the other showing London time.'"),
        gap(39, "London time became law in ________.", "1880", "'It wasn't until 1880 that this became law.' 1855 is when most clocks had changed."),
        gap(40, "Some scientists say daylight saving time harms our ________.", "sleep", "'Daylight saving time… damages our sleep.'"),
    ], title="The history of public time", wordLimit="ONE WORD AND/OR A NUMBER for each answer.")],
}

LISTENING = {"minutes": 30, "instructions": "Answer all 40 questions. Write your answers as you listen.", "parts": [P1, P2, P3, P4]}
