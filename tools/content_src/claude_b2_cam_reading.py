from claude_b2_common import save

def P(label, text): return {'label': label, 'text': text}
def mc(n, opts, a, ex, q=None): return {'n': n, 'q': q or f'Gap {n}', 'options': opts, 'answer': a, 'explain': ex}
def gp(n, a, ex, **kw): return {'n': n, 'q': f'Gap {n}', 'answer': a if isinstance(a, list) else [a], 'explain': ex, **kw}
def mt(n, q, a, ex): return {'n': n, 'q': q, 'answer': a, 'explain': ex}
G = '(%d) ________'

part1 = {'title': 'Part 1 · The rise of the night owl economy', 'paragraphs': [
  P('', "Cities have traditionally (1) ________ their attention on daytime activity, but a growing number are now looking at what happens after dark. Bars, theatres and restaurants are only part of the picture; hospitals, cleaning services and transport also (2) ________ on people who work while most of us sleep. Some cities have gone so far as to appoint a 'night mayor', whose role is to (3) ________ a balance between a lively nightlife and the needs of residents who would rather get a good night's sleep."),
  P('', "Supporters argue that a well-managed night economy can (4) ________ a significant contribution to local income and employment. Critics, (5) ________, point out that night work can take a heavy (6) ________ on health, and that noise remains a (7) ________ source of complaints. Whether the night mayor proves to be a lasting innovation or merely a passing trend remains to be seen, but the idea has certainly (8) ________ attention around the world.")],
 'groups': [{'type': 'mcq', 'tag': 'c-p1', 'instruction': 'Part 1 · For questions 1–8, read the text and decide which answer (A, B, C or D) best fits each gap.', 'items': [
   mc(1, ['focused', 'placed', 'given', 'paid'], 'A', "*focus your attention on* is the fixed collocation. *Pay attention to* needs *to*, not *on*."),
   mc(2, ['count', 'rely', 'lean', 'trust'], 'B', "*rely on people* = depend on. *Count on* is possible in meaning but is used for trusting someone to help; here the sense is structural dependence, and *count on* is unnatural with services."),
   mc(3, ['hold', 'find', 'strike', 'reach'], 'C', "*strike a balance between X and Y* is the fixed phrase."),
   mc(4, ['give', 'make', 'do', 'take'], 'B', "*make a contribution to* is the fixed collocation."),
   mc(5, ['moreover', 'otherwise', 'therefore', 'however'], 'D', "Contrast with the supporters' view, placed mid-sentence: *Critics, however, …*"),
   mc(6, ['toll', 'cost', 'price', 'charge'], 'A', "*take a heavy toll on* = cause serious damage to."),
   mc(7, ['persistent', 'lasting', 'continual', 'constant'], 'A', "*a persistent source of complaints* = continues despite efforts. *Constant* is also possible in general English but *persistent* best collocates with *source of complaints* and implies difficulty in removing it."),
   mc(8, ['taken', 'attracted', 'pulled', 'raised'], 'B', "*attract attention* is the standard collocation.")]}]}
# Q2 and Q7 have close distractors; make them unambiguous
part1['groups'][0]['items'][1] = mc(2, ['count', 'rely', 'lean', 'trust'], 'B', "*rely on* = depend on: services such as hospitals depend on night workers. *Count on* means expecting someone to help you; *lean on* is for personal support; *trust* takes no preposition here.")
part1['groups'][0]['items'][6] = mc(7, ['persistent', 'lasting', 'durable', 'continuing'], 'A', "*a persistent source of complaints* = one that will not go away. *Lasting* and *durable* describe positive permanence (a lasting friendship, durable materials); *continuing* does not collocate naturally with *source of*.")

part2 = {'title': 'Part 2 · Learning by teaching', 'paragraphs': [
  P('', "Most of us have had the experience of understanding a topic properly only (9) ________ we tried to explain it to someone else. Educational researchers have a name for this: the 'protégé effect'. When students know that they will have to teach material to others, they tend to study it (10) ________ carefully, organising their ideas more clearly and paying closer attention to the connections between them."),
  P('', "The effect appears to work (11) ________ when the 'student' is not a real person. In some experiments, learners were asked to teach a character in a computer program, and they still put in more effort than (12) ________ who were studying simply for themselves. One explanation is (13) ________ teaching gives people a sense of responsibility. We may be willing to let ourselves down, but we are far (14) ________ willing to let down someone who is depending on us."),
  P('', "(15) ________ of this means that traditional study is unnecessary, of course. But teachers who give their students the chance to explain ideas to each other may find that (16) ________ the explainers and the listeners benefit.")],
 'groups': [{'type': 'gap', 'tag': 'c-p2', 'instruction': 'Part 2 · For questions 9–16, read the text and think of the word which best fits each gap. Use only ONE word in each gap.', 'items': [
   gp(9, ['when', 'after', 'once'], "*only when/after/once we tried* — time conjunction after *only*."),
   gp(10, 'more', "Comparative: *study it more carefully*."),
   gp(11, 'even', "*work even when* — emphasises the surprising condition."),
   gp(12, 'those', "*more effort than those who were studying* — demonstrative pronoun before a relative clause."),
   gp(13, 'that', "*One explanation is that…* — noun clause after *be*."),
   gp(14, 'less', "Contrast with *willing to let ourselves down*: *far less willing*."),
   gp(15, 'None', "*None of this means…* — negative pronoun; the sentence goes on with *of course* and *But…*"),
   gp(16, 'both', "*both the explainers and the listeners*.")]}]}

part3 = {'title': 'Part 3 · Why we keep things we do not need', 'paragraphs': [
  P('', "Most homes contain objects that serve no practical purpose: old letters, broken watches, clothes that no longer fit. Psychologists suggest that our (17) ________ (RELUCTANT) to throw these items away has less to do with their value than with the memories attached to them. An object can act as a physical (18) ________ (REMIND) of a person or a period of our lives, and discarding it may feel like a small act of (19) ________ (LOYAL)."),
  P('', "For most people this attachment is perfectly harmless. In some cases, however, the urge to keep things becomes (20) ________ (CONTROL) and homes become so cluttered that they are (21) ________ (HABIT). Specialists stress that this condition is not a sign of (22) ________ (LAZY) but a genuine difficulty that often requires (23) ________ (PROFESSION) support. For the rest of us, sorting through possessions can be (24) ________ (SURPRISE) emotional, but it can also bring a welcome sense of lightness.")],
 'groups': [{'type': 'gap', 'tag': 'c-p3', 'instruction': 'Part 3 · For questions 17–24, read the text. Use the word given in capitals to form a word that fits in the gap.', 'items': [
   gp(17, 'reluctance', "Noun after *our*: *reluctance to do something*.", root='RELUCTANT'),
   gp(18, 'reminder', "Noun after *a physical*: *a reminder of*.", root='REMIND'),
   gp(19, 'disloyalty', "Negative noun needed: throwing away memories feels like betraying them — *an act of disloyalty*.", root='LOYAL'),
   gp(20, 'uncontrollable', "Negative adjective after *becomes*: the urge cannot be controlled.", root='CONTROL'),
   gp(21, 'uninhabitable', "*so cluttered that they are uninhabitable* = impossible to live in. Note the change HABIT → inhabit → uninhabitable.", root='HABIT'),
   gp(22, 'laziness', "Noun after *a sign of*.", root='LAZY'),
   gp(23, 'professional', "Adjective before the noun *support*.", root='PROFESSION'),
   gp(24, 'surprisingly', "Adverb modifying the adjective *emotional*.", root='SURPRISE')]}]}

part4 = {'title': 'Part 4 · Key word transformations', 'paragraphs': [], 'groups': [{'type': 'gap', 'tag': 'c-p4', 'instruction': 'Part 4 · For questions 25–30, complete the second sentence so that it has a similar meaning to the first sentence, using the word given. Do not change the word given. You must use between three and six words, including the word given.', 'items': [
  {'n': 25, 'first': 'I didn\'t realise how late it was until my phone battery died.', 'key': 'ONLY', 'second': 'It was ________ that I realised how late it was.', 'answer': ['only when my phone battery died', 'only when my battery died', 'only after my phone battery died'], 'explain': "Cleft sentence with *only*: *It was only when my phone battery died that I realised…* (6 words)."},
  {'n': 26, 'first': 'People say that the castle was built in the twelfth century.', 'key': 'SAID', 'second': 'The castle ________ in the twelfth century.', 'answer': ['is said to have been built'], 'explain': "Passive reporting structure + perfect passive infinitive: *is said to have been built*."},
  {'n': 27, 'first': 'Laura found it very difficult to accept the committee\'s decision.', 'key': 'TERMS', 'second': 'Laura had great difficulty ________ the committee\'s decision.', 'answer': ['coming to terms with'], 'explain': "*come to terms with* = accept something difficult; *have difficulty + -ing*."},
  {'n': 28, 'first': 'If you need any help, just call me.', 'key': 'HESITATE', 'second': 'Don\'t ________ if you need any help.', 'answer': ['hesitate to call me', 'hesitate to give me a call'], 'explain': "*Don't hesitate to + infinitive*."},
  {'n': 29, 'first': 'The film was so boring that we left before the end.', 'key': 'SUCH', 'second': 'It ________ that we left before the end.', 'answer': ['was such a boring film', 'was such a dull film'], 'explain': "*such + a + adjective + noun + that*."},
  {'n': 30, 'first': 'Tom was not at all worried about the interview.', 'key': 'LEAST', 'second': 'Tom was ________ about the interview.', 'answer': ['not in the least worried', 'not the least bit worried'], 'explain': "*not in the least* = not at all."}]}]}

part5 = {'title': 'Part 5 · Lessons from a lighthouse keeper\'s daughter', 'paragraphs': [
  P('', "My grandmother grew up on a rock two miles off the coast, where her father kept the lighthouse. When I was a child, I assumed her stories of that place were exaggerated for my benefit: the storms that shook the windows, the supply boat that sometimes failed to arrive for weeks, the endless polishing of brass. It was only when I began researching the history of lighthouse families for a book that I realised she had, if anything, played down the hardships."),
  P('', "What struck me most in the records was not the danger but the monotony. Keepers' logbooks are, for the most part, dull reading: weather observations, the quantity of oil used, the hours the lamp was lit. Yet the very routine that seems so tedious on the page was what kept the light burning and ships off the rocks. My grandmother described her father as 'the most patient man alive', and I now suspect that patience was less a personality trait than a professional requirement."),
  P('', "Children on lighthouses were often educated at home, by parents who had little time and less training. My grandmother learnt to read from the only books available: a Bible, a seamanship manual and a battered encyclopaedia missing its final volume. She used to joke that she knew everything in the world from A to S. Far from feeling deprived, she seems to have treasured this eccentric education, which left her with a lifelong habit of looking things up."),
  P('', "Isolation, naturally, had its costs. Families might go months without seeing anyone outside their own household, and illnesses that would have been minor on the mainland could become serious. Several logbooks record keepers signalling desperately for a doctor during winter gales, when no boat could approach. Reading these entries, I understood for the first time why my grandmother, in old age, insisted on living within walking distance of a hospital — a preference I had always put down to nervousness."),
  P('', "Today, almost every lighthouse is automated, and the keepers' cottages have become holiday lets advertised as 'perfect for getting away from it all'. I find this faintly ironic. The families who once lived there would have given a great deal for the visitors, news and company that holidaymakers now pay to escape. And yet I think my grandmother would have understood the appeal. When I asked her, near the end of her life, whether she missed the rock, she was silent for a long time before admitting that she missed the quiet more than she had ever expected to.")],
 'groups': [{'type': 'mcq', 'tag': 'c-p5', 'instruction': 'Part 5 · You are going to read an article about growing up in a lighthouse. For questions 31–36, choose the answer (A, B, C or D) which you think fits best according to the text.', 'items': [
   mc(31, ['They had been invented to entertain children.', 'They were less dramatic than the reality.', 'They focused too much on danger.', 'They were confirmed by her own father.'], 'B', "'I realised she had, if anything, played down the hardships' — the reality was harder than her stories.", q='What did the writer discover about her grandmother\'s stories?'),
   mc(32, ['to show that the keepers\' work was poorly recorded', 'to explain why few people wanted to be keepers', 'to suggest that routine was essential to the job', 'to contrast her great-grandfather with other keepers'], 'C', "'the very routine that seems so tedious on the page was what kept the light burning'; patience was 'a professional requirement'.", q='Why does the writer mention the keepers\' logbooks in the second paragraph?'),
   mc(33, ['She regretted the gaps in her knowledge.', 'She resented her parents for their lack of training.', 'She found the books available too difficult.', 'She valued it and was shaped by it.'], 'D', "'Far from feeling deprived, she seems to have treasured this eccentric education, which left her with a lifelong habit of looking things up.'", q='What does the writer say about her grandmother\'s education?'),
   mc(34, ['to describe a fear her grandmother had never overcome', 'to show how her understanding of her grandmother changed', 'to criticise the lack of medical care on lighthouses', 'to explain why families eventually left the lighthouses'], 'B', "'I understood for the first time why my grandmother… insisted on living within walking distance of a hospital — a preference I had always put down to nervousness.'", q='The writer refers to the hospital in the fourth paragraph in order to'),
   mc(35, ['Holidaymakers want what the keepers\' families lacked.', 'The cottages are now more comfortable than before.', 'Holidaymakers seek what the families would have wanted to avoid.', 'The advertisements exaggerate the isolation.'], 'C', "The families 'would have given a great deal for the visitors, news and company that holidaymakers now pay to escape' — the opposite desires.", q='What does the writer find ironic about the holiday cottages?'),
   mc(36, ['She was relieved to have left the lighthouse.', 'She had mixed feelings about the past.', 'She refused to discuss her childhood.', 'She regretted not returning to the rock.'], 'B', "She 'was silent for a long time before admitting that she missed the quiet more than she had ever expected to' — hardship but also something she missed.", q='What does the final paragraph suggest about the grandmother?')]}]}
# rebalance: Q35 answer C, Q36 B, Q31 B, Q34 B -> make Q34 answer A by swapping options
part5['groups'][0]['items'][3] = mc(34, ['to show how her understanding of her grandmother changed', 'to describe a fear her grandmother had never overcome', 'to criticise the lack of medical care on lighthouses', 'to explain why families eventually left the lighthouses'], 'A', "'I understood for the first time why my grandmother… insisted on living within walking distance of a hospital — a preference I had always put down to nervousness.'", q='The writer refers to the hospital in the fourth paragraph in order to')

part6 = {'title': 'Part 6 · Should homework be abolished in secondary schools?', 'paragraphs': [
  P('A', "The argument that homework improves results is weaker than many parents assume. At secondary level there is some evidence of a positive link, but it is modest and depends heavily on the type of task. What concerns me more is fairness. Students with a quiet room, a laptop and educated parents can complete assignments easily; those without such advantages fall further behind. Rather than abolishing homework, schools should offer supervised study sessions so that everyone has the same opportunity."),
  P('B', "Homework is one of the few ways that young people learn to organise their own time, and abolishing it would deprive them of that skill just before they need it most, at university or work. The research on attainment is admittedly mixed, but I would not judge homework solely on test scores. That said, the quantity set in many schools is excessive, and the pressure this creates is a legitimate concern."),
  P('C', "I have taught for twenty years, and I am convinced that well-designed homework strengthens learning. Short practice tasks help students remember what they have studied in class, and the evidence for this kind of retrieval practice is strong. The problem is not homework itself but badly planned homework, set because the timetable demands it rather than because it serves a purpose. Concerns about inequality are real, but they apply equally to everything that happens outside school."),
  P('D', "Teenagers today face pressures that previous generations did not, and many are chronically short of sleep. In this context, adding hours of homework to a full school day seems counterproductive. I accept that some independent study is useful, but it should be optional and focused on reading for pleasure. Where schools have reduced homework, I have seen no evidence that results have suffered, and students appear happier.")],
 'groups': [{'type': 'match', 'tag': 'c-p6', 'instruction': 'Part 6 · You are going to read four extracts from articles in which educators give their views on homework. For questions 37–40, choose from the writers A–D. The writers may be chosen more than once.', 'options': [
   {'key': 'A', 'text': 'Writer A'}, {'key': 'B', 'text': 'Writer B'}, {'key': 'C', 'text': 'Writer C'}, {'key': 'D', 'text': 'Writer D'}],
  'items': [
   mt(37, 'Which writer shares B\'s view that the amount of homework currently set is a problem?', 'D', "B: 'the quantity set in many schools is excessive'. D: 'adding hours of homework to a full school day seems counterproductive'."),
   mt(38, 'Which writer has a different opinion from the others about the strength of the evidence on homework and learning?', 'C', "A ('modest'), B ('mixed') and D ('no evidence that results have suffered') are doubtful; C says 'the evidence for this kind of retrieval practice is strong'."),
   mt(39, 'Which writer expresses a similar view to A about homework and social inequality?', 'C', "A: homework disadvantages students without resources. C: 'Concerns about inequality are real' (though he adds they apply to everything outside school). B and D do not mention inequality."),
   mt(40, 'Which writer, unlike the others, believes homework should not be compulsory?', 'D', "D: 'it should be optional'. A wants supervised sessions, B and C defend homework.")]}]}

part7 = {'title': 'Part 7 · Learning to read the sky', 'paragraphs': [
  P('', "When I signed up for a weekend course in traditional navigation, I imagined I would learn a few useful tricks for finding north without a compass. I had no idea that it would change the way I look at the natural world."),
  P('', G % 41),
  P('', "Our instructor, a former sailor called Maeve, began by confiscating our phones. 'For two days,' she said, 'the sky is your map.' Several of us laughed nervously, but she was entirely serious."),
  P('', G % 42),
  P('', "By the end of the first evening, I could locate the Pole Star within a few seconds. It is not, as many people believe, the brightest star in the sky; it is simply the one that appears not to move."),
  P('', G % 43),
  P('', "The second day was harder. Clouds rolled in, hiding the sun, and we had to rely on subtler signs: the direction of the wind, the way trees had grown, the shape of the waves on a nearby lake."),
  P('', G % 44),
  P('', "Maeve was quick to point out the limits of these methods. Trees can be shaped by local conditions, and winds change. 'No single clue is reliable,' she told us. 'You combine them, and you keep checking.'"),
  P('', G % 45),
  P('', "Since the course, I have found myself glancing at the sky on my way to work, noting where the sun rises at different times of year. I still use a map app, of course, but I no longer feel quite so helpless without it."),
  P('', G % 46),
  P('', "Perhaps that is the real lesson of traditional navigation: not that we should abandon technology, but that we should not let it do all our noticing for us.")],
 'groups': [{'type': 'match', 'tag': 'c-p7', 'instruction': 'Part 7 · You are going to read an article about a navigation course. Six paragraphs have been removed. Choose from the paragraphs A–G the one which fits each gap (41–46). There is one extra paragraph which you do not need to use.', 'options': [
   {'key': 'A', 'text': "This, it turns out, is because it sits almost directly above the Earth's axis. Once Maeve explained this, the whole night sky suddenly seemed to rotate around a single fixed point, and I felt I understood it for the first time."},
   {'key': 'B', 'text': "In fact, the course turned out to be less about technique than about attention. Over two days, I learnt to notice things that had been in front of me all my life."},
   {'key': 'C', 'text': "Then she led us outside and asked us to lie on our backs on the grass and simply watch. It was the first time in years that I had looked at the stars for longer than a few seconds."},
   {'key': 'D', 'text': "On one exposed hillside, for instance, every tree leaned in the same direction, bent by years of prevailing wind. Maeve showed us how to use this to estimate our bearing, at least roughly."},
   {'key': 'E', 'text': "This habit of constant cross-checking was, she said, what had kept generations of sailors alive. It also made the final exercise, a walk back to the centre using only natural signs, far less daunting than I had feared."},
   {'key': 'F', 'text': "It is a modest change, but a real one. I have started to recognise patterns that I had never paid attention to, and my sense of direction has noticeably improved."},
   {'key': 'G', 'text': "Some of the group had brought expensive GPS watches, which they had hoped to compare with the traditional methods. Maeve refused to let them do so."}],
  'items': [
   mt(41, 'Gap 41', 'B', "Links 'I had no idea that it would change the way I look at the natural world' with 'less about technique than about attention'."),
   mt(42, 'Gap 42', 'C', "After the phones are confiscated, 'Then she led us outside'; the next paragraph reports the result ('By the end of the first evening…')."),
   mt(43, 'Gap 43', 'A', "'This, it turns out, is because it sits almost directly above the Earth's axis' explains why the Pole Star 'appears not to move'."),
   mt(44, 'Gap 44', 'D', "Gives an example of the subtler signs, 'the way trees had grown'; the next paragraph then warns that 'Trees can be shaped by local conditions'."),
   mt(45, 'Gap 45', 'E', "'This habit of constant cross-checking' refers back to 'You combine them, and you keep checking'."),
   mt(46, 'Gap 46', 'F', "'It is a modest change, but a real one' follows 'I no longer feel quite so helpless'. Paragraph G (GPS watches) does not fit anywhere.")]}]}

part8 = {'title': 'Part 8 · My first year as a teacher', 'paragraphs': [
  P('A', "Nothing in my training prepared me for the sheer volume of marking. I had pictured myself inspiring students with brilliant lessons, and instead I spent most evenings at the kitchen table with a pile of exercise books. What saved me was a colleague who showed me how to give quicker, more focused feedback — commenting on one or two key points rather than correcting every error. My students actually improved faster as a result."),
  P('B', "I was placed in a school in a part of the city I didn't know at all, and I was worried I wouldn't be able to relate to my students. In fact, the opposite happened. Because I knew so little, I asked them a lot of questions about their lives, and they seemed to appreciate being treated as experts. Those conversations shaped my lessons more than any textbook."),
  P('C', "My biggest mistake was trying to be popular. I was so keen for the students to like me that I let small things slide — phones in lessons, late homework — and within a month the class was out of control. Winning back their respect took the rest of the year. If I could give a new teacher one piece of advice, it would be to set clear boundaries from the very first day."),
  P('D', "The hardest part for me was the isolation. You spend all day surrounded by people, yet you rarely see another adult for hours. I started eating lunch in the staffroom instead of my classroom, which sounds trivial, but it meant I could share problems with colleagues and realise I wasn't the only one struggling. By the spring, I actually looked forward to Mondays."),
  P('E', "I'd been warned that parents could be difficult, so I was dreading my first parents' evening. It turned out to be one of the most rewarding experiences of the year. Most parents simply wanted to know how they could help, and several of them later volunteered to support school trips. I learnt not to judge a situation by the stories I'd heard about it.")],
 'groups': [{'type': 'match', 'tag': 'c-p8', 'instruction': 'Part 8 · You are going to read an article in which five teachers describe their first year in the classroom. For questions 47–56, choose from the sections (A–E). The sections may be chosen more than once.', 'options': [
   {'key': 'A', 'text': 'Teacher A'}, {'key': 'B', 'text': 'Teacher B'}, {'key': 'C', 'text': 'Teacher C'}, {'key': 'D', 'text': 'Teacher D'}, {'key': 'E', 'text': 'Teacher E'}],
  'items': [
   mt(47, 'found that a fear about a particular group of people was unfounded', 'E', "E dreaded parents' evening, but 'Most parents simply wanted to know how they could help'."),
   mt(48, 'changed a daily habit in order to feel less alone', 'D', "'I started eating lunch in the staffroom instead of my classroom'."),
   mt(49, 'learnt a more efficient way of doing a time-consuming task', 'A', "A colleague showed 'how to give quicker, more focused feedback'."),
   mt(50, 'turned a lack of knowledge into an advantage', 'B', "'Because I knew so little, I asked them a lot of questions… they seemed to appreciate being treated as experts'."),
   mt(51, 'regrets not being stricter at the beginning', 'C', "'set clear boundaries from the very first day'."),
   mt(52, 'had a misleading idea of what the job would mostly involve', 'A', "'I had pictured myself inspiring students with brilliant lessons, and instead I spent most evenings… marking'."),
   mt(53, 'gained practical help for activities outside the classroom', 'E', "Parents 'later volunteered to support school trips'."),
   mt(54, 'spent a long time recovering from an early problem', 'C', "'Winning back their respect took the rest of the year.'"),
   mt(55, 'allowed students\' experiences to influence what was taught', 'B', "'Those conversations shaped my lessons more than any textbook.'"),
   mt(56, 'eventually started to enjoy the start of the working week', 'D', "'By the spring, I actually looked forward to Mondays.'")]}]}

save('cam-reading-A', 'cambridge', 'reading', 'C1 Advanced Reading & Use of English Test · Night economy, lighthouses, first-year teachers', 'B2+ → C1', 2,
     {'minutes': 90, 'instructions': 'Reading and Use of English: 8 parts, 56 questions, 1 hour 30 minutes. In Part 4 you need 3–6 words, including the word given.',
      'passages': [part1, part2, part3, part4, part5, part6, part7, part8]})
