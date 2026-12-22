from claude_b2_common import save

def L(sp, v, text): return {'sp': sp, 'v': v, 'text': text}
def mc(n, q, opts, a, ex): return {'n': n, 'q': q, 'options': opts, 'answer': a, 'explain': ex}
def gp(n, q, a, ex): return {'n': n, 'q': q, 'answer': a if isinstance(a, list) else [a], 'explain': ex}
def mt(n, q, a, ex): return {'n': n, 'q': q, 'answer': a, 'explain': ex}
P1 = 'Choose the answer (A, B or C) which fits best according to what you hear.'

ex1 = {'title': 'Part 1 · Extract One (Questions 1–2)', 'context': 'You hear two friends discussing a podcast they both listen to.', 'script': [
  L('Woman', 'f1', "Did you catch last week's episode? The one about memory?"),
  L('Man', 'm1', "I did. I almost switched off in the first ten minutes, to be honest — all that chatter between the hosts before they got going."),
  L('Woman', 'f1', "Oh, I don't mind that. It's part of the charm. It feels like eavesdropping on two friends."),
  L('Man', 'm1', "Maybe. But once they got into the science, it was fascinating. I had no idea that remembering something actually changes the memory itself."),
  L('Woman', 'f1', "That bit really stayed with me too. Though I did think they skated over the research rather quickly. They mentioned all these studies and never said where to find them."),
  L('Man', 'm1', "True. A list of sources on their website wouldn't hurt.")],
 'groups': [{'type': 'mcq', 'tag': 'c-l1', 'instruction': P1, 'items': [
   mc(1, 'What nearly made the man stop listening to the episode?', ['the hosts\' casual conversation at the start', 'the complexity of the scientific content', 'the poor sound quality'], 'A', "'I almost switched off in the first ten minutes… all that chatter between the hosts before they got going'."),
   mc(2, 'What criticism do they both make of the podcast?', ['It covers too many topics.', 'It does not give references for its information.', 'The hosts disagree too often.'], 'B', "Woman: 'They mentioned all these studies and never said where to find them.' Man: 'A list of sources… wouldn't hurt.'")]}]}
ex2 = {'title': 'Part 1 · Extract Two (Questions 3–4)', 'context': 'You hear a woman talking to a colleague about a training course.', 'script': [
  L('Colleague', 'm2', "How was the leadership course, then? Worth the two days away?"),
  L('Woman', 'f2', "I went in pretty sceptical, I'll admit. I'd assumed it would be all slogans and team-building games."),
  L('Colleague', 'm2', "And was it?"),
  L('Woman', 'f2', "Some of it, inevitably. But the session on giving feedback was genuinely useful. The trainer made us practise difficult conversations in pairs, and it was uncomfortable, but you learn far more from actually doing it than from being told what to say."),
  L('Colleague', 'm2', "Are you going to recommend it to the rest of the team?"),
  L('Woman', 'f2', "To the newer managers, yes. I'm not sure the senior people would get much out of it, though — they'd have heard most of it before.")],
 'groups': [{'type': 'mcq', 'tag': 'c-l1', 'instruction': P1, 'items': [
   mc(3, 'What did the woman find most valuable about the course?', ['the opportunity to meet other managers', 'the practical exercises in giving feedback', 'the trainer\'s advice on team-building'], 'B', "'the session on giving feedback was genuinely useful… you learn far more from actually doing it'."),
   mc(4, 'What does she say about recommending the course?', ['It would suit less experienced managers.', 'Everyone in the team should attend.', 'She would only recommend part of it.'], 'A', "'To the newer managers, yes… the senior people… would have heard most of it before'.")]}]}
ex3 = {'title': 'Part 1 · Extract Three (Questions 5–6)', 'context': 'You hear part of a radio discussion about a new city cycle lane.', 'script': [
  L('Presenter', 'f1', "Rob, as a shop owner on the high street, you were against the new cycle lane. Has your view changed?"),
  L('Rob', 'm1', "Partly. My fear was that losing the parking spaces would drive customers away. That hasn't happened — if anything, I'm seeing more people who pop in on their way past, because they're cycling or walking rather than driving straight through."),
  L('Presenter', 'f1', "So you're a convert?"),
  L('Rob', 'm1', "I wouldn't go that far. Deliveries are a real headache now. Our suppliers have nowhere to stop, and the council didn't consult us properly about that before the work started. That's what still annoys me."),
  L('Presenter', 'f1', "Would you like the lane removed?"),
  L('Rob', 'm1', "No, no. I'd just like a proper loading bay.")],
 'groups': [{'type': 'mcq', 'tag': 'c-l1', 'instruction': P1, 'items': [
   mc(5, 'How has the cycle lane affected Rob\'s business?', ['He has lost some regular customers.', 'More passing trade has come into the shop.', 'Sales have stayed exactly the same.'], 'B', "'I'm seeing more people who pop in on their way past'."),
   mc(6, 'What is Rob still unhappy about?', ['the loss of customer parking', 'the speed of cyclists', 'the lack of consultation about deliveries'], 'C', "'Deliveries are a real headache… the council didn't consult us properly about that'.")]}]}

p2 = {'title': 'Part 2 · Questions 7–14', 'context': 'You hear a marine biologist called Dr Leila Haddad talking to students about her work studying seagrass meadows.', 'script': [
  L('Leila', 'f2', "Hello, everyone. I'm Leila Haddad, and for the past eleven years I've been studying seagrass — the underwater flowering plants that form meadows in shallow coastal waters. People often confuse seagrass with seaweed, but they're completely different: seaweeds are algae, while seagrasses have roots, leaves and even flowers, just like plants on land."),
  L('Leila', 'f2', "I actually came to this field by accident. I'd planned to study coral reefs, but during my first research trip the boat broke down, and while we waited I went snorkelling over a seagrass meadow. I was amazed by the sheer amount of life there — and that was it."),
  L('Leila', 'f2', "Seagrass meadows matter for several reasons. They act as nurseries for young fish, including species that are important to fisheries. Their roots hold sediment in place, which reduces coastal erosion. And, perhaps most importantly for climate scientists, they store carbon in the seabed far more efficiently, area for area, than many forests on land."),
  L('Leila', 'f2', "Unfortunately, they're disappearing in many regions. The biggest threat where I work is poor water quality. When fertiliser washes off farmland into the sea, it encourages algae to grow, and the water becomes too cloudy for seagrass to get the light it needs. Boat anchors are another problem: each time one is dropped and dragged, it tears up a patch of meadow."),
  L('Leila', 'f2', "Much of my current work involves restoration. We collect seeds by hand when the plants flower, then store them in tanks over the winter before planting them out in spring. Early methods were incredibly slow — divers planted seeds one by one — but now we put them into small hessian bags filled with sand, which we can drop from a boat. The bags hold the seeds in place, and the material simply rots away over time."),
  L('Leila', 'f2', "Volunteers play a huge role. Local schools help us sort seeds, and divers record the health of the meadows using a simple survey form. Honestly, without community involvement, projects like ours simply wouldn't be possible.")],
 'groups': [{'type': 'gap', 'tag': 'c-l2', 'instruction': 'For questions 7–14, complete the sentences with a word or short phrase.', 'wordLimit': 'Write NO MORE THAN THREE WORDS.', 'items': [
   gp(7, 'Leila explains that, unlike seaweeds, seagrasses have roots, leaves and ________.', 'flowers', "'seagrasses have roots, leaves and even flowers'."),
   gp(8, 'Leila had originally intended to study ________.', 'coral reefs', "'I'd planned to study coral reefs'."),
   gp(9, 'She first became interested in seagrass after her ________ broke down.', 'boat', "'the boat broke down, and while we waited I went snorkelling'."),
   gp(10, 'Seagrass meadows provide ________ for young fish.', 'nurseries', "'They act as nurseries for young fish'."),
   gp(11, 'The roots of seagrass help to reduce coastal ________.', 'erosion', "'which reduces coastal erosion'."),
   gp(12, 'In Leila\'s area, the greatest threat is poor ________.', 'water quality', "'The biggest threat where I work is poor water quality.' Anchors are mentioned as 'another problem'."),
   gp(13, 'Seeds are now planted in bags made of ________.', 'hessian', "'small hessian bags filled with sand'."),
   gp(14, 'Local schools help the project by ________ seeds.', 'sorting', "'Local schools help us sort seeds' — the gap needs the -ing form after 'by'. Accept forms of the verb heard.")]}]}
p2['groups'][0]['items'][7]['answer'] = ['sorting', 'sort']

p3 = {'title': 'Part 3 · Questions 15–20', 'context': 'You hear an interview with Jonah Reyes, who left a career in banking to become a furniture maker.', 'script': [
  L('Interviewer', 'f1', "Jonah, you spent fifteen years in finance before becoming a furniture maker. What made you change?"),
  L('Jonah', 'm1', "People assume it was burnout, but I actually enjoyed banking for a long time. What changed was that I started to feel my work had no visible result. I'd spend months on a deal, and at the end of it there was nothing I could point to. Making a chair, by contrast, gives you something you can touch."),
  L('Interviewer', 'f1', "Was the transition difficult?"),
  L('Jonah', 'm1', "Financially it was terrifying. But the hardest part was being a beginner again. In the bank, I was the person people came to for answers. At woodworking classes, I was the slowest in the room, and my first pieces were frankly embarrassing. I had to learn to be patient with myself."),
  L('Interviewer', 'f1', "Did your background in finance help at all?"),
  L('Jonah', 'm1', "More than I expected. Lots of talented makers struggle because they undercharge or can't plan their cash flow. I could build a realistic business plan from day one, and that meant I survived the first two years when many others don't."),
  L('Interviewer', 'f1', "How do you decide what to make?"),
  L('Jonah', 'm1', "I almost never design something in the abstract. Most pieces start with a conversation with a client about how they'll actually use it — whether they have small children, how much space they have. The design grows out of that."),
  L('Interviewer', 'f1', "Some people say handmade furniture is a luxury that ordinary people can't afford."),
  L('Jonah', 'm1', "There's some truth in that, and it bothers me. A dining table that takes me three weeks is never going to be cheap. What I've started doing is running weekend courses where people make a simple stool themselves. It's much more affordable, and people leave with a real appreciation of the craft."),
  L('Interviewer', 'f1', "Any advice for people thinking of a similar career change?"),
  L('Jonah', 'm1', "Don't quit your job on a whim. I spent two years doing woodwork in the evenings before I made the leap, so I knew it was more than a passing fancy.")],
 'groups': [{'type': 'mcq', 'tag': 'c-l3', 'instruction': 'For questions 15–20, choose the answer (A, B, C or D) which fits best according to what you hear.', 'items': [
   mc(15, 'Why did Jonah leave banking?', ['He was exhausted by the long hours.', 'He wanted to see a concrete outcome of his work.', 'He had lost interest in finance completely.', 'He was offered a business opportunity.'], 'B', "'my work had no visible result… Making a chair, by contrast, gives you something you can touch'. He rejects burnout."),
   mc(16, 'What did Jonah find hardest about changing career?', ['the loss of his income', 'the physical demands of woodworking', 'the lack of support from friends', 'having to accept that he was a novice'], 'D', "'the hardest part was being a beginner again'. Money was 'terrifying' but not the hardest part."),
   mc(17, 'How did his experience in finance help him?', ['He could manage the business side effectively.', 'He had wealthy contacts who became clients.', 'He was able to buy expensive equipment.', 'He understood how to market his products.'], 'A', "'I could build a realistic business plan from day one… I survived the first two years'."),
   mc(18, 'How does Jonah usually begin designing a piece?', ['by sketching ideas from other designers', 'by choosing an interesting piece of wood', 'by discussing the client\'s everyday needs', 'by making a small model'], 'C', "'Most pieces start with a conversation with a client about how they'll actually use it'."),
   mc(19, 'How has Jonah responded to the cost of handmade furniture?', ['He has reduced his prices.', 'He now uses cheaper materials.', 'He makes smaller items for shops.', 'He offers classes where people make their own piece.'], 'D', "'running weekend courses where people make a simple stool themselves'."),
   mc(20, 'What advice does Jonah give?', ['Test a new interest thoroughly before changing career.', 'Take a course before starting a business.', 'Save enough money for at least two years.', 'Change career as early in life as possible.'], 'A', "'Don't quit your job on a whim. I spent two years doing woodwork in the evenings before I made the leap'.")]}]}

p4 = {'title': 'Part 4 · Questions 21–30', 'context': 'You hear five short extracts in which people talk about moving abroad to work.', 'script': [
  L('Speaker 1', 'f1', "I'd been in the same role for six years and felt I'd stopped learning, so when the Singapore office advertised a post, I jumped at it. What I hadn't anticipated was how direct people would be in meetings. At home everything is wrapped in polite phrases; here, if your idea is weak, you'll hear about it immediately. It stung at first, but my work has improved enormously as a result."),
  L('Speaker 2', 'm1', "Honestly, it was the salary. Engineers are paid about twice as much in Norway as back home, and I had student loans to clear. The work itself is similar. What surprised me was how strictly people protect their evenings — nobody answers emails after five. I've started doing the same, and I'm far less stressed than I used to be."),
  L('Speaker 3', 'f2', "My partner got a research post in Canada, so the decision was really made for me. I was worried I'd struggle to find work as a nurse, and the paperwork to have my qualifications recognised did take almost a year. But I used that time to volunteer, and the contacts I made led directly to my current job."),
  L('Speaker 4', 'm2', "I've always wanted to live in Japan — I studied the language at university — so when my company offered a transfer to Osaka, there was no question. The language itself turned out to be less of a barrier than I'd feared. What I underestimated was how lonely the first winter would be. Joining a local hiking club changed everything."),
  L('Speaker 5', 'f1', "I moved to Lisbon to escape the grey weather, if I'm honest! I work remotely, so I could live anywhere. What's caught me out is the bureaucracy — every form needs another form. But I've learned to see the funny side, and my neighbours have been incredibly kind in helping me navigate it.")],
 'groups': [
  {'type': 'match', 'tag': 'c-l4', 'instruction': 'Task One · For questions 21–25, choose from the list (A–H) each speaker\'s main reason for moving abroad.', 'options': [
    {'key': 'A', 'text': 'to follow a partner'}, {'key': 'B', 'text': 'to earn more money'}, {'key': 'C', 'text': 'to experience a better climate'}, {'key': 'D', 'text': 'to learn a new language'},
    {'key': 'E', 'text': 'to find new professional challenges'}, {'key': 'F', 'text': 'to start a business'}, {'key': 'G', 'text': 'to fulfil a long-held ambition'}, {'key': 'H', 'text': 'to be closer to family'}],
   'items': [
    mt(21, 'Speaker 1', 'E', "'I'd been in the same role for six years and felt I'd stopped learning'."),
    mt(22, 'Speaker 2', 'B', "'Honestly, it was the salary… I had student loans to clear'."),
    mt(23, 'Speaker 3', 'A', "'My partner got a research post in Canada, so the decision was really made for me'."),
    mt(24, 'Speaker 4', 'G', "'I've always wanted to live in Japan'. He already speaks the language, so D is wrong."),
    mt(25, 'Speaker 5', 'C', "'I moved to Lisbon to escape the grey weather'.")]},
  {'type': 'match', 'tag': 'c-l4', 'instruction': 'Task Two · For questions 26–30, choose from the list (A–H) what each speaker found unexpected or challenging.', 'options': [
    {'key': 'A', 'text': 'feeling isolated'}, {'key': 'B', 'text': 'the cost of living'}, {'key': 'C', 'text': 'a delay in being allowed to work'}, {'key': 'D', 'text': 'a more honest style of communication'},
    {'key': 'E', 'text': 'difficulties with official procedures'}, {'key': 'F', 'text': 'a different attitude to working hours'}, {'key': 'G', 'text': 'learning a new language'}, {'key': 'H', 'text': 'finding suitable housing'}],
   'items': [
    mt(26, 'Speaker 1', 'D', "'how direct people would be in meetings… if your idea is weak, you'll hear about it immediately'."),
    mt(27, 'Speaker 2', 'F', "'how strictly people protect their evenings — nobody answers emails after five'."),
    mt(28, 'Speaker 3', 'C', "'the paperwork to have my qualifications recognised did take almost a year'."),
    mt(29, 'Speaker 4', 'A', "'how lonely the first winter would be'. The language was 'less of a barrier than I'd feared', so G is wrong."),
    mt(30, 'Speaker 5', 'E', "'What's caught me out is the bureaucracy — every form needs another form'.")]}]}

save('cam-listening-A', 'cambridge', 'listening', 'C1 Advanced Listening Test · Podcasts, seagrass, a furniture maker, working abroad', 'B2+ → C1', 2,
     {'minutes': 40, 'instructions': 'C1 Advanced Listening: four parts, 30 questions, about 40 minutes. You hear each recording twice.', 'parts': [ex1, ex2, ex3, p2, p3, p4]})
