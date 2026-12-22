from claude_b2_common import save

def L(sp, v, text): return {'sp': sp, 'v': v, 'text': text}
def gap(n, q, ans, ex): return {'n': n, 'q': q, 'answer': ans if isinstance(ans, list) else [ans], 'explain': ex}
def mc(n, q, opts, a, ex): return {'n': n, 'q': q, 'options': opts, 'answer': a, 'explain': ex}
def mt(n, q, a, ex): return {'n': n, 'q': q, 'answer': a, 'explain': ex}

p1 = {'title': 'Part 1 · Questions 1–10', 'context': 'A woman phones a sports centre to enrol her son in a holiday swimming course.', 'script': [
  L('Receptionist', 'm1', "Good afternoon, Riverside Leisure Centre. How can I help?"),
  L('Mrs Okafor', 'f1', "Hello. I'd like to book my son onto one of your holiday swimming courses, please."),
  L('Receptionist', 'm1', "Certainly. Could I take the child's name first?"),
  L('Mrs Okafor', 'f1', "Yes, it's Daniel Okafor. That's O-K-A-F-O-R."),
  L('Receptionist', 'm1', "Thank you. And how old is Daniel?"),
  L('Mrs Okafor', 'f1', "He's nine. He'll be ten in October, but he's nine now."),
  L('Receptionist', 'm1', "Fine. Can he swim at all at the moment?"),
  L('Mrs Okafor', 'f1', "He can manage a width of the pool, but he's not very confident in deep water."),
  L('Receptionist', 'm1', "Then I'd suggest our Improvers group rather than Beginners. The Improvers course runs for two weeks, starting on Monday the 28th of July."),
  L('Mrs Okafor', 'f1', "That's perfect. What time are the lessons?"),
  L('Receptionist', 'm1', "They're from ten until eleven fifteen each weekday morning. The first session is a bit longer because we do a short assessment."),
  L('Mrs Okafor', 'f1', "OK. And how much does the course cost?"),
  L('Receptionist', 'm1', "The full price is ninety-five pounds, but if you hold a Riverside membership card there's a discount, so it's seventy-two pounds."),
  L('Mrs Okafor', 'f1', "We do have a family membership, so that's seventy-two, then."),
  L('Receptionist', 'm1', "That's right. Now, is there anything he needs to bring apart from swimwear and a towel?"),
  L('Mrs Okafor', 'f1', "I was going to ask you that."),
  L('Receptionist', 'm1', "We ask all children to wear goggles, and long hair should be tied back or covered with a swimming cap. We also recommend a water bottle, because the pool area gets quite warm."),
  L('Mrs Okafor', 'f1', "Goggles — I'll have to buy some. Where should we go on the first morning?"),
  L('Receptionist', 'm1', "Please come to the main reception first, and then a member of staff will take the children to the training pool, which is on the lower ground floor."),
  L('Mrs Okafor', 'f1', "Lovely. Do you need any medical information?"),
  L('Receptionist', 'm1', "Yes, please. Does Daniel have any conditions we should know about?"),
  L('Mrs Okafor', 'f1', "He has mild asthma. He uses an inhaler occasionally, but it's never been a problem when he swims."),
  L('Receptionist', 'm1', "I'll make a note of that. Please make sure the inhaler is in his bag. Finally, could I have a contact number?"),
  L('Mrs Okafor', 'f1', "Of course. My mobile is 07946 381 552."),
  L('Receptionist', 'm1', "07946 381 552. And who should we contact if we can't reach you?"),
  L('Mrs Okafor', 'f1', "His grandfather, Peter Lindqvist. I'll spell that: L-I-N-D-Q-V-I-S-T."),
  L('Receptionist', 'm1', "Thank you. That's all booked.")],
 'groups': [{'type': 'gap', 'tag': 'form', 'title': 'Riverside Leisure Centre — Holiday swimming course', 'instruction': 'Complete the form below. Write', 'wordLimit': 'ONE WORD AND/OR A NUMBER for each answer.', 'items': [
   gap(1, "Child's name: Daniel ________", 'Okafor', "The mother spells the surname: O-K-A-F-O-R."),
   gap(2, 'Age: ________', ['9', 'nine'], "'He's nine. He'll be ten in October, but he's nine now.' Ten is a distractor."),
   gap(3, 'Course level: ________', 'Improvers', "'I'd suggest our Improvers group rather than Beginners.'"),
   gap(4, 'Start date: Monday 28th ________', 'July', "'starting on Monday the 28th of July'."),
   gap(5, 'Course price with membership: £________', ['72', 'seventy-two'], "Full price is £95, but 'with a Riverside membership card… it's seventy-two pounds', and the family has a membership."),
   gap(6, 'Must bring: swimwear, towel and ________', 'goggles', "'We ask all children to wear goggles'. A cap is only for long hair; a water bottle is only recommended."),
   gap(7, 'First morning: go to the main ________', 'reception', "'Please come to the main reception first'."),
   gap(8, 'Medical condition: mild ________', 'asthma', "'He has mild asthma.'"),
   gap(9, 'Contact mobile: 07946 381 ________', '552', "'My mobile is 07946 381 552.'"),
   gap(10, 'Emergency contact: Peter ________ (grandfather)', 'Lindqvist', "The surname is spelled out: L-I-N-D-Q-V-I-S-T.")]}]}

p2 = {'title': 'Part 2 · Questions 11–20', 'context': 'A volunteer coordinator gives a talk to new volunteers at a city farm.', 'script': [
  L('Coordinator', 'f2', "Good morning, everyone, and thank you for volunteering at Hartfield City Farm. My name's Grace, and I coordinate our volunteers. Before we start the tour, I'd like to give you some background and explain how things work here."),
  L('Coordinator', 'f2', "The farm opened in 1987 on land that had been a railway goods yard. Many people assume it was set up by the council, but in fact it was started by a group of local parents who wanted their children to see where food comes from. The council only became involved later, when it agreed to lease us the land for a nominal rent."),
  L('Coordinator', 'f2', "Today we welcome around forty thousand visitors a year, and admission is still free. We rely mainly on donations and on income from our café, although school visits, which we charge a small fee for, have become increasingly important."),
  L('Coordinator', 'f2', "As volunteers, you'll be asked to commit to at least one half-day session a week. We don't expect any previous experience with animals — full training is provided — but we do ask everyone to attend a health and safety briefing on their first day. That's this afternoon, so please don't leave early!"),
  L('Coordinator', 'f2', "One thing that surprises new volunteers is that the busiest time of year for us isn't the summer holidays. It's actually the spring, when the lambs are born and every school in the city seems to want to visit at once."),
  L('Coordinator', 'f2', "Some of you have asked about clothing. We'll provide waterproof jackets, but you'll need your own boots — and please don't wear anything you'd mind getting very dirty."),
  L('Coordinator', 'f2', "Now, let me tell you about the different areas of the farm, using the map on the wall. The Paddock, by the main gate, is where our horses graze; volunteers there mainly help to groom them. In the Barn, next door, you'll be cleaning out the pens, which is hard work but essential."),
  L('Coordinator', 'f2', "The Orchard is a quieter area. At the moment we're replanting it with old varieties of apple tree, and volunteers there help with pruning and planting. Next to it is the Pond, which we've recently cleared. If you're interested in wildlife, you can help our ecologist with monthly surveys of the frogs, newts and insects there."),
  L('Coordinator', 'f2', "The Learning Centre is where school groups start their visit. Volunteers there help lead activities for the children, so if you enjoy working with young people, that's the place for you. And finally, the Farm Shop, where you'll be serving customers and stacking shelves with our own eggs, honey and vegetables.")],
 'groups': [
  {'type': 'mcq', 'tag': 'mcq', 'instruction': 'Questions 11–15. Choose the correct letter, A, B or C.', 'items': [
    mc(11, 'Who originally set up Hartfield City Farm?', ['the city council', 'a group of local parents', 'a railway company'], 'B', "'it was started by a group of local parents' — the council only became involved later; the railway is what the land was used for before."),
    mc(12, 'Where does most of the farm\'s money come from?', ['admission fees', 'school visits', 'donations and the café'], 'C', "'We rely mainly on donations and on income from our café'. Admission is free; school visits are 'increasingly important' but not the main source."),
    mc(13, 'What must all new volunteers do?', ['attend a safety briefing', 'have experience with animals', 'work at least two sessions a week'], 'A', "'we do ask everyone to attend a health and safety briefing on their first day'. No experience is needed and the minimum is one half-day session."),
    mc(14, 'When is the farm busiest?', ['in the summer holidays', 'in the spring', 'at weekends in winter'], 'B', "'the busiest time of year for us isn't the summer holidays. It's actually the spring'."),
    mc(15, 'Volunteers are asked to bring', ['waterproof jackets.', 'their own boots.', 'smart clothes for visitors.'], 'B', "'We'll provide waterproof jackets, but you'll need your own boots'.")]},
  {'type': 'match', 'tag': 'matching', 'instruction': 'Questions 16–20. What will volunteers mainly do in each of the following areas? Choose FIVE answers from the box and write the correct letter, A–G.', 'options': [
    {'key': 'A', 'text': 'look after horses'}, {'key': 'B', 'text': 'take part in wildlife surveys'}, {'key': 'C', 'text': 'sell farm produce'},
    {'key': 'D', 'text': 'clean animal enclosures'}, {'key': 'E', 'text': 'help to run activities for children'}, {'key': 'F', 'text': 'plant and prune trees'}, {'key': 'G', 'text': 'feed the chickens'}],
   'items': [
    mt(16, 'The Barn', 'D', "'In the Barn… you'll be cleaning out the pens'."),
    mt(17, 'The Orchard', 'F', "'volunteers there help with pruning and planting'."),
    mt(18, 'The Pond', 'B', "'you can help our ecologist with monthly surveys of the frogs, newts and insects'."),
    mt(19, 'The Learning Centre', 'E', "'Volunteers there help lead activities for the children'."),
    mt(20, 'The Farm Shop', 'C', "'you'll be serving customers and stacking shelves with our own eggs, honey and vegetables'. (A — horses — is the Paddock, which is not a question.)")]}]}

p3 = {'title': 'Part 3 · Questions 21–30', 'context': 'Two education students, Mai and Tom, discuss their research project on homework in primary schools with their tutor.', 'script': [
  L('Tutor', 'm2', "So, Mai, Tom — how's the homework project going?"),
  L('Mai', 'f1', "Quite well, I think. We decided to focus on primary schools, mainly because most of the research we found looked at secondary students, so there seemed to be a gap."),
  L('Tom', 'm1', "And, to be honest, it was much easier to get permission from primary head teachers. Two of them replied within a day."),
  L('Tutor', 'm2', "Good. And what did you find most surprising in the literature?"),
  L('Mai', 'f1', "That the link between homework and achievement at primary level is really weak. We'd expected it to be stronger."),
  L('Tom', 'm1', "Whereas the effect on things like independence and time management was more positive than we'd assumed."),
  L('Tutor', 'm2', "Interesting. How did you collect your data?"),
  L('Tom', 'm1', "We started with questionnaires for parents, but the response rate was disappointing — only about twenty per cent. So we switched to short interviews at the school gate when parents collected their children."),
  L('Mai', 'f1', "That worked much better, although it took a lot of time."),
  L('Tutor', 'm2', "And the teachers?"),
  L('Mai', 'f1', "We ran a focus group with six teachers. What struck me was that they all felt pressured by parents to set homework, even when they weren't convinced it helped."),
  L('Tutor', 'm2', "That's an important point. Now, what problems do you think there are with your sample?"),
  L('Tom', 'm1', "Well, both schools are in quite affluent areas, so we can't really generalise to schools in other neighbourhoods."),
  L('Tutor', 'm2', "Exactly. Make sure you discuss that in your limitations section. Now, you were going to look at different types of homework. Have you categorised them?"),
  L('Mai', 'f1', "Yes. Reading at home was the one that both teachers and parents valued most. Everyone agreed it was worthwhile."),
  L('Tom', 'm1', "Worksheets were the opposite — parents complained that they were repetitive, and teachers admitted they mostly set them because they're quick to mark."),
  L('Mai', 'f1', "Projects divided opinion. Teachers liked them, but parents said they often ended up doing most of the work themselves."),
  L('Tom', 'm1', "And online quizzes were popular with the children, but several parents worried about extra screen time."),
  L('Tutor', 'm2', "And spelling lists?"),
  L('Mai', 'f1', "Those were seen as useful but boring. Nobody objected to them, but nobody was enthusiastic either."),
  L('Tutor', 'm2', "Good. That gives you a clear structure for your findings.")],
 'groups': [
  {'type': 'multi', 'tag': 'multi', 'instruction': 'Questions 21–22. Choose TWO letters, A–E.', 'items': [
    {'n': [21, 22], 'q': 'Which TWO reasons do the students give for focusing on primary schools?', 'options': ['They had worked in primary schools before.', 'There was less existing research on this age group.', 'Their tutor recommended it.', 'Head teachers gave permission quickly.', 'Primary pupils receive more homework.'],
     'answer': ['B', 'D'], 'explain': "Mai: 'most of the research… looked at secondary students, so there seemed to be a gap' (B). Tom: 'it was much easier to get permission from primary head teachers' (D)."}]},
  {'type': 'mcq', 'tag': 'mcq', 'instruction': 'Questions 23–26. Choose the correct letter, A, B or C.', 'items': [
    mc(23, 'What surprised the students in the research they read?', ['Homework strongly improved test results.', 'Homework had little effect on achievement.', 'Parents rarely helped with homework.'], 'B', "'the link between homework and achievement at primary level is really weak'."),
    mc(24, 'Why did the students change their method of collecting data from parents?', ['Too few parents returned the questionnaires.', 'The school asked them to stop.', 'The interviews were quicker to analyse.'], 'A', "'the response rate was disappointing — only about twenty per cent. So we switched to short interviews'."),
    mc(25, 'What did the teachers in the focus group agree about?', ['Homework should be abolished.', 'Homework took too long to mark.', 'They felt parents expected homework.'], 'C', "'they all felt pressured by parents to set homework'."),
    mc(26, 'What limitation of the study do the students identify?', ['The number of teachers was too small.', 'The interviews were too short.', 'The schools were not typical of all areas.'], 'C', "'both schools are in quite affluent areas, so we can't really generalise'.")]},
  {'type': 'match', 'tag': 'matching', 'instruction': 'Questions 27–30. What view was expressed about each type of homework? Choose FOUR answers from the box and write the correct letter, A–F.', 'options': [
    {'key': 'A', 'text': 'valued by everyone'}, {'key': 'B', 'text': 'mainly set for teachers\' convenience'}, {'key': 'C', 'text': 'often completed by parents'},
    {'key': 'D', 'text': 'raised concerns about screen use'}, {'key': 'E', 'text': 'considered dull but useful'}, {'key': 'F', 'text': 'too difficult for younger pupils'}],
   'items': [
    mt(27, 'worksheets', 'B', "'teachers admitted they mostly set them because they're quick to mark'."),
    mt(28, 'projects', 'C', "'parents said they often ended up doing most of the work themselves'."),
    mt(29, 'online quizzes', 'D', "'several parents worried about extra screen time'."),
    mt(30, 'spelling lists', 'E', "'seen as useful but boring'. (Reading at home — A — is not one of the questions.)")]}]}

p4 = {'title': 'Part 4 · Questions 31–40', 'context': 'A lecture on the history and science of salt.', 'script': [
  L('Lecturer', 'm2', "Today I want to look at a substance we rarely think about, yet which has shaped human history: salt. For most of history, salt was valuable because it was the main way of preserving food. Before refrigeration, meat and fish could be kept for months if they were packed in salt, which draws out the moisture that bacteria need to grow."),
  L('Lecturer', 'm2', "There were two main ways of obtaining salt. In coastal areas, people evaporated seawater in shallow pools, using the heat of the sun. Inland, salt was mined from underground deposits, which were formed when ancient seas dried up millions of years ago. Some mines were enormous; in Poland, the Wieliczka mine was worked for around seven hundred years and contains chapels carved entirely out of rock salt."),
  L('Lecturer', 'm2', "Because it was so essential, salt became a source of wealth and power. Governments frequently taxed it, and in some regions it was even used as a form of currency. The salt tax was deeply unpopular; in India, in 1930, Gandhi led a famous march to the sea to make salt himself as a protest against British control of its production."),
  L('Lecturer', 'm2', "Let's turn now to the biology. Our bodies need sodium to transmit nerve signals and to contract our muscles. It also helps to regulate the balance of fluids in our cells. However, most people in industrialised countries consume far more salt than they need, and high intake is linked to raised blood pressure, which increases the risk of heart disease and stroke."),
  L('Lecturer', 'm2', "Interestingly, most of this salt doesn't come from the salt shaker. Studies suggest that around three quarters of the salt we eat is already in processed foods, such as bread, breakfast cereals and ready meals, where it's often hidden. Bread in particular is a major source, simply because we eat so much of it."),
  L('Lecturer', 'm2', "So what can be done? Several countries have worked with manufacturers to reduce salt gradually, by small amounts each year, so that consumers don't notice the change in taste. This approach, sometimes called reformulation, has been surprisingly effective. Another strategy is clearer labelling, for example traffic-light colours on the front of packaging, which allow shoppers to compare products quickly."),
  L('Lecturer', 'm2', "Finally, there's the question of taste itself. Research shows that our preference for salt is not fixed. If people reduce their intake for a few weeks, food that they previously enjoyed starts to taste unpleasantly salty. In other words, our taste buds adapt, which is encouraging news for public health.")],
 'groups': [{'type': 'gap', 'tag': 'notes', 'title': 'Salt: history and health', 'instruction': 'Complete the notes below. Write', 'wordLimit': 'ONE WORD ONLY for each answer.', 'items': [
   gap(31, 'Salt preserves food because it removes ________ that bacteria need.', 'moisture', "'it draws out the moisture that bacteria need to grow'."),
   gap(32, 'Coastal method: seawater was ________ in shallow pools.', 'evaporated', "'people evaporated seawater in shallow pools'."),
   gap(33, 'The Wieliczka mine contains ________ carved from rock salt.', 'chapels', "'contains chapels carved entirely out of rock salt'."),
   gap(34, 'In some regions salt was used as a kind of ________.', 'currency', "'in some regions it was even used as a form of currency'."),
   gap(35, 'Sodium helps the body to send nerve signals and contract ________.', 'muscles', "'to transmit nerve signals and to contract our muscles'."),
   gap(36, 'High salt intake is linked to raised blood ________.', 'pressure', "'high intake is linked to raised blood pressure'."),
   gap(37, 'About three quarters of the salt we eat comes from ________ foods.', 'processed', "'around three quarters of the salt we eat is already in processed foods'."),
   gap(38, '________ is a major source because people eat a lot of it.', 'Bread', "'Bread in particular is a major source, simply because we eat so much of it.'"),
   gap(39, '________: gradually reducing salt in products so the change is not noticed.', 'Reformulation', "'This approach, sometimes called reformulation'."),
   gap(40, 'Our taste buds can ________ to lower salt within a few weeks.', 'adapt', "'our taste buds adapt'.")]}]}

save('ielts-listening-A', 'ielts', 'listening', 'IELTS Listening Test · Swimming course, city farm, homework research, salt', 'Band 5.5–6.5', 1,
     {'minutes': 30, 'instructions': "Answer all 40 questions. You will hear each recording ONCE. Write your answers as you listen (10 minutes' transfer time in the paper test, 2 minutes on computer).", 'parts': [p1, p2, p3, p4]})
