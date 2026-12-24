from camstyle_common import *

P1_SCRIPT = [
    S("Agent", "f1", "Good morning, Hillcrest Homestays. This is Rachel."),
    S("Caller", "m2", "Hello, I'm calling from Westbridge Language College. We have an exchange student arriving next month, and I'd like to arrange a homestay for her."),
    S("Agent", "f1", "Certainly. Can I start with the student's name?"),
    S("Caller", "m2", "Yes, it's Ana Lucia Ferreira. Ferreira is F-E-R-R-E-I-R-A."),
    S("Agent", "f1", "And where is she from?"),
    S("Caller", "m2", "She's from Brazil, from Porto Alegre. She's nineteen."),
    S("Agent", "f1", "How long will she be staying?"),
    S("Caller", "m2", "Her course is twelve weeks, but she'd like to travel for a week afterwards, so the homestay would be for eleven weeks — she'll leave her room a week before the course ends to stay with a friend in London for the final week."),
    S("Agent", "f1", "So eleven weeks. And what type of room would she like?"),
    S("Caller", "m2", "A single room, please. She's happy to share a bathroom."),
    S("Agent", "f1", "Fine. Does she have any dietary requirements?"),
    S("Caller", "m2", "She's vegetarian. She eats eggs and cheese, but no meat or fish."),
    S("Agent", "f1", "OK. And are there any other preferences? For example, some students don't want to live with pets."),
    S("Caller", "m2", "She said she loves dogs, so that's no problem. But she does have asthma, so a home where people smoke wouldn't be suitable."),
    S("Agent", "f1", "Non-smoking household. I'll note that. Now, location. How will she get to the college?"),
    S("Caller", "m2", "She'll be cycling. The college lends bikes to international students, so ideally the family would live within five kilometres."),
    S("Agent", "f1", "That's fine, most of our families are within that distance. Now, the price. For a single room with breakfast and evening meal, it's 160 pounds a week. If she wants lunch on weekdays as well, that's an extra twenty pounds."),
    S("Caller", "m2", "She'll eat lunch at the college canteen, so just breakfast and dinner."),
    S("Agent", "f1", "OK, so 160 a week. We also ask for a deposit of two weeks' rent, which is returned at the end of the stay."),
    S("Caller", "m2", "Understood. Her flight arrives at Manchester Airport at 7.40 in the morning on the second of September. Could the family meet her?"),
    S("Agent", "f1", "We can arrange an airport pick-up for an extra thirty-five pounds. Would you like that?"),
    S("Caller", "m2", "Yes, please. And who should the family contact if there's a problem?"),
    S("Agent", "f1", "I'll need an emergency contact at the college."),
    S("Caller", "m2", "That's me. My name is David Okonjo, and I'm the welfare officer. My direct line is 0161 227 8045."),
    S("Agent", "f1", "Thank you, David. I'll send you some family profiles by Friday."),
]
P1 = {
    "title": "Part 1 · Questions 1–10",
    "context": "A college officer phones a homestay agency to arrange accommodation for a student.",
    "script": P1_SCRIPT,
    "groups": [G("gap", "form", "Questions 1–10. Complete the form below. Write", [
        gap(1, "Student surname: ________", "Ferreira", "Spelled F-E-R-R-E-I-R-A."),
        gap(2, "Country: ________", "Brazil", "'She's from Brazil, from Porto Alegre.'"),
        gap(3, "Length of stay: ________ weeks", ["11", "eleven"], "The course is twelve weeks, but she leaves the room a week early, 'so the homestay would be for eleven weeks'."),
        gap(4, "Diet: ________", "vegetarian", "'She's vegetarian.'"),
        gap(5, "Health: has ________ — must be a non-smoking home", "asthma", "'She does have asthma, so a home where people smoke wouldn't be suitable.' Pets are fine."),
        gap(6, "Travel to college: by ________", ["bike", "bicycle"], "'She'll be cycling. The college lends bikes.'"),
        gap(7, "Weekly price: £________", ["160"], "Breakfast and dinner only: £160. Lunch would add £20, but she eats at the canteen."),
        gap(8, "Deposit: ________ weeks' rent", ["2", "two"], "'A deposit of two weeks' rent.'"),
        gap(9, "Arrival: Manchester Airport at ________ a.m.", ["7.40", "7:40"], "'Her flight arrives at Manchester Airport at 7.40 in the morning.'"),
        gap(10, "Emergency contact: David Okonjo, ________ officer", "welfare", "'I'm the welfare officer.'"),
    ], title="Hillcrest Homestays — Booking form", wordLimit="ONE WORD AND/OR A NUMBER for each answer.")],
}

P2_SCRIPT = [
    S("Speaker", "m1", "Good evening, and thank you for coming to this public meeting about the city's new cycle-hire scheme, which starts in April. I'm Tom Hargreaves from the city transport department, and I'll explain how the scheme will work."),
    S("Speaker", "m1", "Let me start with the reasons for the scheme. You may have read that it's mainly about reducing pollution, and that's certainly a benefit, but our surveys showed that the main problem for residents was getting to and from the train station. More than half of commuters said the last part of their journey, from the station to their workplace, was the most frustrating. So the scheme is designed above all to fill that gap."),
    S("Speaker", "m1", "There will be four hundred bikes at forty docking stations. A third of the bikes will be electric, which should help in the hillier northern districts. To use the scheme, you'll download an app and register a payment card. Alternatively, you can buy a membership card at the library or the main bus station, for those who don't have a smartphone."),
    S("Speaker", "m1", "As for prices, there are three options. A single ride costs one pound fifty for the first thirty minutes. A monthly membership is twelve pounds, and gives you unlimited rides of up to forty-five minutes each. And for students and people over sixty-five, membership is half price. Electric bikes cost an extra fifty pence per ride, whichever option you choose."),
    S("Speaker", "m1", "Now, I know safety is a concern for many of you. All the bikes have lights that come on automatically, and a bell. Helmets aren't provided, because of hygiene concerns, but we strongly recommend wearing one, and local shops are offering a discount on helmets to scheme members. We're also adding six kilometres of protected cycle lanes this year."),
    S("Speaker", "m1", "Let me show you where some of the docking stations will be. Please look at the map on the screen. The first station, which will be the largest, is right outside the main entrance of the train station, with forty docking points. Then if you follow Market Street east, there's a station at the junction with Church Lane, opposite the old cinema. Further along, in Victoria Park, the station is beside the boating lake, not at the main gates as was originally planned, because residents asked us to keep the gates clear. North of the park, at the university, the station will be in front of the library. To the west of the station, at the hospital, it's at the staff car park rather than the main entrance, to avoid getting in the way of ambulances. And finally, on the riverside, the station will be next to the new footbridge."),
]
P2 = {
    "title": "Part 2 · Questions 11–20",
    "context": "A transport official explains a new city cycle-hire scheme.",
    "script": P2_SCRIPT,
    "groups": [
        G("mcq", "mcq", "Questions 11–15. Choose the correct letter, A, B or C.", [
            mcq(11, "What is the main purpose of the cycle-hire scheme?", ["to reduce air pollution", "to help commuters get from the station to work", "to encourage tourists to visit the city"], "B", "Surveys showed the main problem was getting to and from the station; the scheme is designed 'above all to fill that gap'. Pollution is a secondary benefit."),
            mcq(12, "People without a smartphone can", ["buy a card at certain locations.", "pay with cash at the docking stations.", "register by phone."], "A", "'You can buy a membership card at the library or the main bus station.'"),
            mcq(13, "How much does monthly membership cost for a student?", ["£6", "£12", "£1.50"], "A", "Monthly membership is £12 and is 'half price' for students: £6."),
            mcq(14, "What extra charge applies to electric bikes?", ["£1.50 per ride", "50p per ride", "50p per month"], "B", "'Electric bikes cost an extra fifty pence per ride.'"),
            mcq(15, "Why are helmets not provided?", ["They are too expensive.", "They might be stolen.", "There are hygiene concerns."], "C", "'Helmets aren't provided, because of hygiene concerns.'"),
        ]),
        G("match", "matching", "Questions 16–20. Where exactly will each docking station be located? Choose FIVE answers from the box and write the correct letter, A–G.", [
            item(16, "Market Street", "E", "'At the junction with Church Lane, opposite the old cinema.'"),
            item(17, "Victoria Park", "B", "'Beside the boating lake, not at the main gates.'"),
            item(18, "university", "G", "'In front of the library.'"),
            item(19, "hospital", "D", "'At the staff car park rather than the main entrance.'"),
            item(20, "riverside", "A", "'Next to the new footbridge.'"),
        ], options=opts(("A", "beside a bridge"), ("B", "near water in a park"), ("C", "at a main entrance"), ("D", "in a car park"), ("E", "opposite an old entertainment venue"), ("F", "next to a bus stop"), ("G", "outside a library"))),
    ],
}

P3_SCRIPT = [
    S("Lecturer", "f2", "Right, Leo and Maria, let's review your field trip to Saltburn for the coastal erosion project. How did it go?"),
    S("Leo", "m1", "Really well, actually. The weather was better than forecast, so we managed to complete all the measurements in one day instead of two."),
    S("Maria", "f1", "And the local council officer we met was incredibly helpful. She gave us data on cliff retreat going back fifty years, which we hadn't expected."),
    S("Lecturer", "f2", "That's a great resource. So what were the main findings?"),
    S("Leo", "m1", "The cliffs north of the town are retreating much faster than the southern section — nearly a metre a year compared with about twenty centimetres."),
    S("Lecturer", "f2", "Did you find out why?"),
    S("Maria", "f1", "The rock type is part of it. The northern cliffs are mostly clay, which is much softer. But the council officer said the bigger factor is the sea wall that was built in front of the town in the 1980s. It protects the town, but it seems to have changed the way waves hit the coast further north."),
    S("Lecturer", "f2", "That's a common problem with hard defences. They shift erosion along the coast rather than stopping it. Good, make that the central argument of your report. Now, what went less well?"),
    S("Leo", "m1", "The beach profiles. We used the method from the textbook, but on the northern beach the tide came in faster than we'd allowed for, so we only got three profiles instead of five."),
    S("Lecturer", "f2", "Three is still usable, but you should say clearly in your methodology that the sample is limited and explain why."),
    S("Maria", "f1", "We also interviewed some residents. We were going to use their answers as evidence, but now I'm not sure how reliable they are. A lot of them just said the council should build more walls."),
    S("Lecturer", "f2", "Residents' views are valuable for understanding the conflict between protection and natural processes. But treat them as opinions, not as evidence about erosion rates."),
    S("Leo", "m1", "OK. And there's the issue of the photographs. We took loads, but some are blurry."),
    S("Lecturer", "f2", "Choose the clearest half-dozen and label them carefully. Quality matters more than quantity."),
    S("Maria", "f1", "Then there's the comparison with the old maps. We found some nineteenth-century maps at the library, but the scale is different from modern ones."),
    S("Lecturer", "f2", "That's worth doing, but it's time-consuming. Leave it until the main report is drafted, and only include it if you have time. It would make an excellent appendix."),
    S("Leo", "m1", "And the cost of the different sea defences? We found figures online."),
    S("Lecturer", "f2", "Be careful there. Costs vary hugely, and many online figures are out of date. Use the council's own figures if you can get them, and give the year."),
]
P3 = {
    "title": "Part 3 · Questions 21–30",
    "context": "Two students review a geography field trip with their lecturer.",
    "script": P3_SCRIPT,
    "groups": [
        G("multi", "multi", "Questions 21–22. Choose TWO letters, A–E.", [
            multi([21, 22], "Which TWO things went better than expected on the field trip?", ["They finished their measurements early.", "They found all the equipment they needed.", "They obtained long-term data from an official.", "The residents agreed with their conclusions.", "The tide stayed out for longer than usual."], ["A", "C"], "The good weather meant they finished in one day instead of two (A), and the council officer gave them fifty years of data (C). The tide came in faster, not slower."),
        ]),
        G("mcq", "mcq", "Questions 23–25. Choose the correct letter, A, B or C.", [
            mcq(23, "According to the council officer, the main reason for faster erosion in the north is", ["the softer rock.", "the sea wall in front of the town.", "rising sea levels."], "B", "The rock type 'is part of it', but 'the bigger factor is the sea wall'."),
            mcq(24, "Why did the students only complete three beach profiles?", ["The textbook method was too slow.", "The weather became too bad.", "The tide came in sooner than expected."], "C", "'The tide came in faster than we'd allowed for.'"),
            mcq(25, "What does the lecturer say about the residents' views?", ["They should be presented as opinions.", "They should be left out of the report.", "They provide useful data on erosion."], "A", "'Treat them as opinions, not as evidence about erosion rates.'"),
        ]),
        G("match", "matching", "Questions 26–30. What does the lecturer advise about each part of the report? Choose FIVE answers from the box and write the correct letter, A–G.", [
            item(26, "the effect of the sea wall", "B", "'Make that the central argument of your report.'"),
            item(27, "beach profiles", "F", "'Say clearly in your methodology that the sample is limited and explain why.'"),
            item(28, "photographs", "D", "'Choose the clearest half-dozen… Quality matters more than quantity.'"),
            item(29, "old maps", "G", "'Leave it until the main report is drafted… It would make an excellent appendix.'"),
            item(30, "costs of sea defences", "C", "'Use the council's own figures if you can get them, and give the year.'"),
        ], options=opts(("A", "remove this completely"), ("B", "make this the main focus"), ("C", "use a more reliable source"), ("D", "select only the best examples"), ("E", "ask the council for permission"), ("F", "acknowledge a limitation"), ("G", "do this last if time allows"))),
    ],
}

P4_SCRIPT = [
    S("Lecturer", "f1", "Today's topic is bioluminescence — the production of light by living organisms. It's one of the most widespread and visually spectacular phenomena in nature, and yet most people on land rarely see it."),
    S("Lecturer", "f1", "Let's start with the chemistry. Bioluminescence happens when a molecule called luciferin reacts with oxygen. The reaction is controlled by an enzyme, usually called luciferase, and it releases energy in the form of light rather than heat. That's why bioluminescence is sometimes described as cold light. In fact, almost all the energy in a firefly's reaction becomes light, which makes it far more efficient than a traditional light bulb."),
    S("Lecturer", "f1", "On land, bioluminescence is relatively rare. Fireflies are the best-known example, along with some fungi and a few species of earthworm. In the ocean, however, it's extremely common. Studies using deep-sea cameras suggest that about three-quarters of the animals living in the open ocean can produce light. Below about two hundred metres, sunlight hardly penetrates at all, so for many creatures bioluminescence is the main source of light they ever encounter."),
    S("Lecturer", "f1", "Interestingly, most marine bioluminescence is blue or green. That's because blue-green light travels furthest through seawater, and in fact many deep-sea animals can't see red light at all. There's one fascinating exception: a group of fish known as dragonfish produce red light. Because their prey can't see it, the dragonfish can use it like a secret searchlight to find food without being noticed."),
    S("Lecturer", "f1", "So what do organisms use light for? The first function is finding food. The anglerfish is the famous example: it has a glowing lure that hangs in front of its mouth and attracts small fish. The second function is defence. Some squid, when attacked, release a cloud of glowing fluid instead of black ink, which confuses the predator while the squid escapes. Another defensive strategy is called counter-illumination. Animals living in the middle depths produce light on their undersides, which matches the faint light coming from above. This means a predator looking up from below can't see their silhouette."),
    S("Lecturer", "f1", "The third function is communication. Fireflies use patterns of flashes to attract mates, and each species has its own pattern. In some parts of Southeast Asia, thousands of male fireflies gather in trees and flash in perfect synchrony, which is one of the most remarkable sights in nature."),
    S("Lecturer", "f1", "Finally, bioluminescence has important applications in science. The gene that produces a fluorescent protein in a particular jellyfish has been used for decades to track processes inside cells, work that was recognised with a Nobel Prize in 2008. More recently, engineers have experimented with bioluminescent bacteria as a way of detecting pollution in water, because the bacteria glow less when toxic chemicals are present."),
]
P4 = {
    "title": "Part 4 · Questions 31–40",
    "context": "A lecture about bioluminescence.",
    "script": P4_SCRIPT,
    "groups": [G("gap", "notes", "Questions 31–40. Complete the notes below. Write", [
        gap(31, "Luciferin reacts with ________, controlled by an enzyme.", "oxygen", "'A molecule called luciferin reacts with oxygen.'"),
        gap(32, "Energy is released as light, not ________ ('cold light').", "heat", "'Releases energy in the form of light rather than heat.'"),
        gap(33, "On land: fireflies, some ________ and a few earthworms.", "fungi", "'Fireflies… along with some fungi and a few species of earthworm.'"),
        gap(34, "About three-quarters of open-ocean animals produce light; below 200 m there is almost no ________.", "sunlight", "'Below about two hundred metres, sunlight hardly penetrates at all.'"),
        gap(35, "Dragonfish produce ________ light that prey cannot see.", "red", "'Dragonfish produce red light.'"),
        gap(36, "Anglerfish use a glowing ________ to attract prey.", "lure", "'It has a glowing lure that hangs in front of its mouth.'"),
        gap(37, "Some squid release glowing fluid instead of ________.", "ink", "'A cloud of glowing fluid instead of black ink.'"),
        gap(38, "Counter-illumination hides an animal's ________ from predators below.", "silhouette", "'A predator looking up from below can't see their silhouette.'"),
        gap(39, "Fireflies use flash patterns to attract ________.", "mates", "'Fireflies use patterns of flashes to attract mates.'"),
        gap(40, "Bacteria may detect ________ in water because they glow less.", "pollution", "'Bioluminescent bacteria as a way of detecting pollution in water.'"),
    ], title="Bioluminescence", wordLimit="ONE WORD ONLY for each answer.")],
}

LISTENING = {"minutes": 30, "instructions": "Answer all 40 questions. Write your answers as you listen.", "parts": [P1, P2, P3, P4]}
