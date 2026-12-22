from claude_b2_common import O, save

def essay(prompt, outline, band, model, notes):
    return {'title': 'Part 1 · Essay (compulsory)', 'minWords': 220, 'minutes': 45, 'prompt': prompt, 'outline': outline, 'modelBand': band, 'model': model, 'notes': notes}
def part2(kind, prompt, outline, band, model, notes):
    return {'title': f'Part 2 · {kind} (choice task)', 'minWords': 220, 'minutes': 45, 'prompt': prompt, 'outline': outline, 'modelBand': band, 'model': model, 'notes': notes}
def essay_prompt(context, topic, notes, opinions):
    return (f"Your class has {context}. You have made the notes below.\n\n**{topic}**\n" + ''.join(f"- {n}\n" for n in notes) +
            "\n*Some opinions expressed in the discussion:* " + ' '.join(f"'{o}'" for o in opinions) +
            "\n\nWrite an essay discussing **two** of the points in your notes. You should **explain which point is more important**, giving reasons in support of your answer. You may, if you wish, make use of the opinions expressed in the discussion, but you should use your own words as far as possible. Write **220–260 words**.")

# ---------------------------------------------------------------- CW-A
save('cam-writing-A', 'cambridge', 'writing', 'C1 Advanced Writing Test · Young people & volunteering / Report', 'B2+ → C1', 2, {'minutes': 90, 'tasks': [
  essay(essay_prompt('listened to a radio discussion about how to encourage more young people to do voluntary work', 'Ways to encourage young people to volunteer:',
        ['schools making volunteering part of the curriculum', 'employers valuing volunteering when recruiting', 'charities offering short, flexible projects'],
        ["Compulsory volunteering isn't really volunteering.", "Young people will help if it improves their CV.", "Most students simply don't have time for long commitments."]),
    [O('Introduction: why youth volunteering matters + name two measures (schools; flexible projects).', 'Mở bài: vì sao hoạt động tình nguyện của giới trẻ quan trọng + nêu hai biện pháp (trường học; dự án linh hoạt).'),
     O('Point 1: volunteering in the curriculum — reaches everyone, but compulsion may reduce genuine motivation.', 'Ý 1: đưa tình nguyện vào chương trình học — tiếp cận mọi học sinh, nhưng bắt buộc có thể làm giảm động lực thật.'),
     O('Point 2: short, flexible projects — fit busy timetables, lower the barrier to starting.', 'Ý 2: dự án ngắn, linh hoạt — phù hợp lịch bận rộn, dễ bắt đầu hơn.'),
     O('Conclusion: flexible projects more important because they create voluntary, lasting habits.', 'Kết bài: dự án linh hoạt quan trọng hơn vì tạo thói quen tự nguyện và bền vững.')],
    'C1 — strong pass (Content 5, Communicative Achievement 5, Organisation 4, Language 4)',
    "**Encouraging young volunteers**\n\n"
    "Voluntary work benefits communities and the volunteers themselves, yet many young people never get involved. Of the measures discussed, making volunteering part of the school curriculum and offering short, flexible projects seem particularly worth considering.\n\n"
    "Including volunteering in the curriculum has one obvious advantage: it reaches every student, not just those whose families already value community service. A teenager who would never have visited a care home might discover a genuine talent for working with older people. However, as one speaker pointed out, compulsory volunteering is something of a contradiction. Students who feel forced to take part may do the bare minimum and associate helping others with homework, which could put them off for years.\n\n"
    "Short, flexible projects address a different obstacle: time. Between exams, part-time jobs and family responsibilities, many students cannot promise to give up every Saturday for a year. A one-off beach clean-up or a two-week online mentoring scheme, by contrast, lowers the barrier to taking the first step. Crucially, people who have a positive first experience are far more likely to come back of their own accord.\n\n"
    "On balance, I would argue that flexible projects are the more important of the two. Rather than imposing an obligation, they make volunteering easy to try and leave the decision to continue with young people themselves, which is ultimately what turns a single act of help into a lasting habit.",
    O('Discusses exactly two points, evaluates both, and reaches a reasoned conclusion; one opinion from the notes is paraphrased rather than copied.', 'Bàn đúng hai ý, đánh giá cả hai và kết luận có lý lẽ; một ý kiến trong đề được diễn đạt lại thay vì chép nguyên.')),
  part2('Report', "You are a member of a student committee. The principal of your college wants to improve the college library and has asked for a report. In your report you should **describe how students currently use the library**, **explain what problems they experience**, and **recommend changes** that would make the library more useful.\n\nWrite your **report** in **220–260 words**.",
    [O('Title + Introduction: purpose and how information was gathered (survey).', 'Tiêu đề + Giới thiệu: mục đích và cách thu thập thông tin (khảo sát).'),
     O('Current use: quiet study, group projects, borrowing fewer books.', 'Thực trạng: tự học yên tĩnh, làm dự án nhóm, mượn sách ít hơn.'),
     O('Problems: noise clashes, too few sockets, short opening hours at exam time.', 'Vấn đề: xung đột tiếng ồn, thiếu ổ cắm, giờ mở cửa ngắn mùa thi.'),
     O('Recommendations: separate zones, power points, extended hours; concluding sentence.', 'Đề xuất: chia khu, thêm ổ điện, kéo dài giờ mở cửa; câu kết.')],
    'C1 — strong pass',
    "**Report on improving the college library**\n\n"
    "**Introduction**\nThe aim of this report is to describe how students use the library at present, to outline the main problems they face and to suggest improvements. It is based on an online survey completed by 142 students last month.\n\n"
    "**Current use**\nThe library is mainly used as a place to study. Around two thirds of respondents go there at least twice a week, most often to revise alone, although a growing number use the large tables for group projects. Interestingly, relatively few students borrow printed books, preferring the online journals the library subscribes to.\n\n"
    "**Problems**\nThe most frequent complaint concerned noise. Because group work and silent study take place in the same open room, students who need to concentrate are constantly disturbed. Many respondents also mentioned the shortage of power sockets, which means laptops run out of battery during long sessions. Finally, the library closes at 7 p.m., which is far too early during exam periods.\n\n"
    "**Recommendations**\nI would strongly recommend dividing the library into a silent zone and a discussion zone, perhaps using the existing bookshelves as a partition. Installing additional sockets along the walls would be a relatively inexpensive improvement. In addition, extending opening hours until 10 p.m. for the four weeks before exams would be greatly appreciated.\n\n"
    "If these changes were introduced, the library would better meet the needs of today's students.",
    O('Appropriate report format with headings and an impersonal, formal register; recommendations are concrete and linked to the problems.', 'Đúng định dạng báo cáo có tiêu đề mục, giọng văn trang trọng, khách quan; đề xuất cụ thể và gắn với vấn đề đã nêu.'))]})

# ---------------------------------------------------------------- CW-B
save('cam-writing-B', 'cambridge', 'writing', 'C1 Advanced Writing Test · Reducing waste / Review', 'C1', 3, {'minutes': 90, 'tasks': [
  essay(essay_prompt('attended a lecture on how cities could reduce the amount of waste sent to landfill', 'Ways cities could reduce waste:',
        ['charging households according to how much rubbish they produce', 'banning single-use plastic packaging', 'supporting repair shops and second-hand markets'],
        ["Charging for rubbish just encourages people to dump it illegally.", "Bans work faster than any campaign.", "A repair culture saves money as well as resources."]),
    [O('Introduction: the landfill problem + two measures chosen (bans; repair culture).', 'Mở bài: vấn đề bãi chôn lấp + hai biện pháp được chọn (cấm; văn hóa sửa chữa).'),
     O('Point 1: banning single-use plastics — rapid, visible results; risk of substitutes with their own footprint.', 'Ý 1: cấm nhựa dùng một lần — kết quả nhanh, rõ; rủi ro vật liệu thay thế cũng gây hại.'),
     O('Point 2: repair shops and second-hand markets — tackles over-consumption at its root, saves money.', 'Ý 2: cửa hàng sửa chữa và chợ đồ cũ — giải quyết tận gốc việc tiêu dùng quá mức, tiết kiệm tiền.'),
     O('Conclusion: repair culture more important long-term; bans as a useful complement.', 'Kết bài: văn hóa sửa chữa quan trọng hơn về lâu dài; lệnh cấm là bổ trợ hữu ích.')],
    'C1 — very strong (Content 5, CA 5, Organisation 5, Language 5)',
    "**Cutting what we throw away**\n\n"
    "As landfill sites fill up and the environmental cost of waste becomes impossible to ignore, cities are searching for effective ways to reduce the rubbish they produce. Two approaches stand out: banning single-use plastic packaging and supporting repair shops and second-hand markets.\n\n"
    "The case for a ban is persuasive, largely because of its speed. Information campaigns depend on millions of individual decisions, whereas a ban changes behaviour overnight, and the effect is immediately visible in emptier bins and cleaner streets. Yet bans are not without their pitfalls. If plastic is simply replaced by paper or so-called biodegradable alternatives, the overall environmental footprint may not shrink as much as hoped, since these materials also require energy and resources to produce.\n\n"
    "Encouraging repair and reuse, on the other hand, targets the root of the problem: the habit of replacing rather than mending. When a broken kettle or a torn jacket can be fixed cheaply around the corner, it never reaches the bin at all. Moreover, as one speaker noted, a repair culture benefits household budgets and creates skilled local jobs, which makes it far easier to win public support than measures perceived as restrictions.\n\n"
    "Weighing the two, I believe that fostering repair and reuse is ultimately more important. A ban can tackle one category of waste quickly, but only a lasting shift in how we value objects will reduce the volume of rubbish we generate across the board.",
    O('Sophisticated evaluation ("not without their pitfalls", "targets the root of the problem"); clear preference justified by scope and long-term impact.', 'Đánh giá sâu sắc ("not without their pitfalls", "targets the root of the problem"); nêu rõ lựa chọn, lập luận bằng phạm vi và tác động lâu dài.')),
  part2('Review', "A travel website is inviting readers to send in reviews of a **museum or exhibition** that is designed to appeal to young people. Write a review describing the museum or exhibition, explaining **how successfully it engages a younger audience**, and saying whether you would **recommend it to visitors of all ages**.\n\nWrite your **review** in **220–260 words**.",
    [O('Catchy title + hook: first impression of the exhibition.', 'Tiêu đề hấp dẫn + câu mở: ấn tượng đầu tiên về triển lãm.'),
     O('Description: theme, layout, interactive features.', 'Mô tả: chủ đề, cách bố trí, các hoạt động tương tác.'),
     O('Evaluation for young people: strengths and one weakness.', 'Đánh giá với người trẻ: điểm mạnh và một điểm yếu.'),
     O('Recommendation for all ages + practical tip.', 'Lời khuyên cho mọi lứa tuổi + mẹo thực tế.')],
    'C1 — strong pass',
    "**Climate Lab: science you can touch**\n\n"
    "Most science exhibitions ask you to read; Climate Lab, the new permanent gallery at our city's science centre, asks you to experiment. Within minutes of arriving, I was standing inside a wind tunnel, watching how the shape of a building changes the way air flows around it.\n\n"
    "The gallery is divided into five zones, each tackling a different aspect of climate change, from melting ice to sustainable cities. Rather than walls of text, there are hands-on stations: you can adjust the angle of solar panels to power a model town, or try to design a flood barrier that survives a simulated storm. Short videos presented by young researchers explain the science behind each activity without ever feeling patronising.\n\n"
    "It is this interactivity that makes Climate Lab so effective with teenagers. The school group visiting alongside me was completely absorbed, competing to build the most energy-efficient house and debating the results afterwards. My only reservation is that the most popular stations become crowded, so visitors may have to queue at busy times.\n\n"
    "Would I recommend it to everyone? Without hesitation. Younger children will enjoy the games, adults will appreciate the clear explanations, and the final zone, which focuses on practical changes we can make at home, leaves every visitor with something to think about. My advice is to go on a weekday afternoon, when you can try every experiment at your own pace.",
    O('Engaging, semi-formal tone with a strong hook and rhetorical question; addresses all three content points; balanced with one reservation.', 'Giọng văn bán trang trọng, cuốn hút, có câu mở mạnh và câu hỏi tu từ; đáp ứng đủ ba yêu cầu nội dung; cân bằng với một điểm hạn chế.'))]})

# ---------------------------------------------------------------- CW-C
save('cam-writing-C', 'cambridge', 'writing', 'C1 Advanced Writing Test · Healthy lifestyles / Proposal', 'B2+ → C1', 2, {'minutes': 90, 'tasks': [
  essay(essay_prompt('watched a documentary about how governments could encourage people to lead healthier lives', 'Ways governments could promote healthy lifestyles:',
        ['taxing sugary food and drinks', 'building more free sports facilities', 'teaching cooking and nutrition at school'],
        ["Taxes hit poorer families hardest.", "Facilities are useless if nobody has time to use them.", "Habits learnt in childhood last a lifetime."]),
    [O('Introduction: rising lifestyle-related illness + two measures (sugar tax; cooking at school).', 'Mở bài: bệnh liên quan đến lối sống gia tăng + hai biện pháp (thuế đường; dạy nấu ăn ở trường).'),
     O('Point 1: sugar tax — changes choices and raises revenue; regressive effect on poorer families.', 'Ý 1: thuế đường — thay đổi lựa chọn và tăng ngân sách; ảnh hưởng nặng hơn tới gia đình thu nhập thấp.'),
     O('Point 2: cooking and nutrition lessons — lifelong habits and skills, slower results.', 'Ý 2: dạy nấu ăn và dinh dưỡng — tạo thói quen, kỹ năng lâu dài, kết quả chậm hơn.'),
     O('Conclusion: education more important; tax revenue could fund it.', 'Kết bài: giáo dục quan trọng hơn; tiền thuế có thể dùng để tài trợ cho giáo dục.')],
    'B2+ → C1 — solid pass',
    "**Can governments make us healthier?**\n\n"
    "Illnesses linked to poor diet and inactivity are placing growing pressure on health systems, so it is hardly surprising that governments are looking for ways to change people's habits. Two possible measures are taxing sugary food and drinks and teaching cooking and nutrition at school.\n\n"
    "A tax on sugar has the advantage of working through price, which is something almost everyone notices. When fizzy drinks become more expensive, shoppers tend to switch to cheaper, healthier alternatives, and manufacturers often respond by reducing the sugar content of their products. The tax also raises money that can be spent on public health. On the other hand, critics argue that such taxes are unfair, as low-income families spend a larger share of their budget on food and therefore feel the impact most.\n\n"
    "Teaching children to cook and to understand nutrition takes a longer-term view. Young people who can prepare simple, balanced meals are less dependent on processed food, and, as one contributor to the documentary observed, habits formed in childhood often last a lifetime. The drawback is that the benefits take years to appear and depend on schools having enough time and suitable equipment.\n\n"
    "In my view, education is the more important measure, because it gives people the knowledge and skills to make healthy choices for themselves rather than simply making unhealthy ones more expensive. Ideally, however, the two could work together, with revenue from a sugar tax being used to fund cooking lessons in schools.",
    O('Clear paragraphing with balanced evaluation of each point; conclusion links the two ideas creatively.', 'Chia đoạn rõ ràng, đánh giá cân bằng từng ý; kết bài liên kết hai ý một cách sáng tạo.')),
  part2('Proposal', "Your town council has some money available to improve a **public space** that young people could use in their free time. It has asked residents to send in proposals. Write a proposal **describing the space you think should be improved**, **explaining how it could be developed**, and **saying how young people and the wider community would benefit**.\n\nWrite your **proposal** in **220–260 words**.",
    [O('Title + aim of the proposal.', 'Tiêu đề + mục đích của đề xuất.'),
     O('Current situation: the riverside car park area — under-used, unsafe at night.', 'Hiện trạng: khu bãi đỗ xe ven sông — ít được dùng, không an toàn ban đêm.'),
     O('Suggested developments: skate area, covered seating, lighting, outdoor stage.', 'Đề xuất cải tạo: khu trượt ván, ghế có mái che, chiếu sáng, sân khấu ngoài trời.'),
     O('Benefits for young people and the community + final persuasive sentence.', 'Lợi ích cho người trẻ và cộng đồng + câu kết thuyết phục.')],
    'C1 — strong pass',
    "**Proposal: transforming the old riverside car park**\n\n"
    "**Introduction**\nThe purpose of this proposal is to suggest how the council could use the available funds to create a space where young people can meet, be active and express themselves.\n\n"
    "**The current situation**\nThe disused car park beside the river is an ideal location. It is close to the town centre and the bus station, yet at present it is little more than an empty stretch of cracked concrete. It is poorly lit, and many residents avoid it after dark.\n\n"
    "**Suggested improvements**\nFirstly, part of the site could be turned into a small skate and BMX area, which local teenagers have been requesting for years. Secondly, covered seating and free Wi-Fi would give young people somewhere sheltered to spend time with friends without having to buy anything. Good lighting throughout the area would be essential to make it feel safe. Finally, I would propose a simple outdoor stage that school bands, dance groups and local performers could book free of charge.\n\n"
    "**Benefits**\nYoung people currently complain that there is nowhere for them to go, and providing a dedicated space would give them an alternative to wandering the streets or staying indoors in front of screens. The wider community would also benefit: an attractive, well-lit riverside would be safer for everyone, and regular performances could draw visitors to nearby shops and cafés.\n\n"
    "I am confident that this project would offer excellent value for money and create a space the whole town could be proud of.",
    O('Proposal format with headings and persuasive, forward-looking language ("could be turned into", "I would propose"); benefits clearly linked to the community.', 'Đúng định dạng đề xuất có tiêu đề mục, ngôn ngữ thuyết phục, hướng tới tương lai ("could be turned into", "I would propose"); lợi ích gắn rõ với cộng đồng.'))]})

# ---------------------------------------------------------------- CW-D
save('cam-writing-D', 'cambridge', 'writing', 'C1 Advanced Writing Test · Preserving traditions / Letter', 'C1', 3, {'minutes': 90, 'tasks': [
  essay(essay_prompt('had a seminar on how communities can keep local traditions alive in a globalised world', 'Ways to preserve local traditions:',
        ['teaching traditional crafts and music in schools', 'using tourism to fund cultural festivals', 'recording older people\'s memories and skills digitally'],
        ["Tourism turns culture into a show.", "Once the last craftsperson dies, the knowledge is gone for ever.", "Children won't value something they are forced to learn."]),
    [O('Introduction: globalisation and fading traditions; two approaches (tourism funding; digital recording).', 'Mở bài: toàn cầu hóa và truyền thống mai một; hai cách tiếp cận (tài trợ từ du lịch; ghi lại bằng kỹ thuật số).'),
     O('Point 1: tourism — money and pride, but risk of commercialised, staged culture.', 'Ý 1: du lịch — mang lại tiền và niềm tự hào, nhưng có nguy cơ thương mại hóa, biến văn hóa thành màn trình diễn.'),
     O('Point 2: digital archives — urgent, preserves knowledge before it disappears; but recording is not practising.', 'Ý 2: lưu trữ số — cấp bách, giữ lại tri thức trước khi mất; nhưng ghi lại không phải là thực hành.'),
     O('Conclusion: recording more urgent because loss is irreversible; tourism can sustain traditions afterwards.', 'Kết bài: ghi lại cấp bách hơn vì mất mát không thể đảo ngược; du lịch có thể duy trì truyền thống sau đó.')],
    'C1 — very strong',
    "**Keeping traditions alive**\n\n"
    "In a world where the same films, food chains and fashions can be found on every continent, many local customs are quietly fading away. Among the ways of protecting them, two deserve particular attention: using tourism to fund cultural festivals and recording older people's memories and skills digitally.\n\n"
    "Tourism offers something traditions badly need: money. Festivals, costumes and performances are expensive to maintain, and visitors' spending can keep them going while also giving local people a renewed sense of pride. The danger, however, is that culture becomes a commodity. When dances are shortened to suit coach-party schedules or rituals are performed on demand, what survives may be a show rather than a living tradition.\n\n"
    "Digital recording addresses a more urgent threat. In many villages, the people who still know the old songs, recipes and techniques are now in their eighties, and once they are gone, their knowledge is lost for ever. Video interviews and online archives can capture these skills in detail and make them available to future generations anywhere in the world. Admittedly, watching a recording is no substitute for learning from a master in person, but without a record there may be nothing left to learn from at all.\n\n"
    "For this reason, I consider digital recording the more pressing priority. The decline of a festival can be reversed if interest returns, whereas the death of the last practitioner cannot. Once knowledge has been safely preserved, tourism and education can help bring it back to life.",
    O('Argument built on the irreversibility of loss; skilful concession ("Admittedly… but"); wide lexical range used precisely (commodity, practitioner).', 'Lập luận dựa trên tính không thể đảo ngược của mất mát; nhượng bộ khéo léo ("Admittedly… but"); vốn từ rộng, dùng chính xác (commodity, practitioner).')),
  part2('Letter', "You recently took part in a **two-week summer course** abroad organised by an international language school. The school has asked former students to write to the director with feedback. Write a **letter** to the director **describing what you found most valuable** about the course, **explaining one aspect that could be improved**, and **suggesting how future courses could be made more useful**.\n\nWrite your **letter** in **220–260 words**.",
    [O('Formal greeting + purpose of the letter.', 'Lời chào trang trọng + mục đích bức thư.'),
     O('Most valuable aspects: project-based lessons, host-family stay.', 'Điều giá trị nhất: bài học theo dự án, ở cùng gia đình bản xứ.'),
     O('One weakness: placement test too short → mixed-level groups.', 'Một hạn chế: bài xếp lớp quá ngắn → nhóm lớp lẫn trình độ.'),
     O('Suggestions + polite close.', 'Đề xuất + lời kết lịch sự.')],
    'C1 — strong pass',
    "Dear Ms Alvarez,\n\n"
    "I am writing to give you some feedback on the two-week summer course I attended at your school in July, as requested in your recent email.\n\n"
    "First of all, I would like to say how much I gained from the experience. The most valuable part was undoubtedly the project-based approach. Instead of working through a textbook, we spent the mornings researching and presenting a mini-documentary about the city, which forced us to interview local people and use English in genuinely unpredictable situations. Staying with a host family was equally worthwhile; their patience and humour helped me become far more confident in everyday conversation.\n\n"
    "There was, however, one aspect that I feel could be improved. The placement test on the first morning was very short and focused almost entirely on grammar. As a result, some classes contained students with very different speaking abilities, and the stronger students occasionally became frustrated while the weaker ones struggled to keep up.\n\n"
    "With this in mind, I would suggest including a brief speaking interview in the placement process, perhaps conducted online before students arrive. It might also be useful to offer optional afternoon workshops on specific skills, such as academic writing or pronunciation, so that participants could tailor the programme to their own needs.\n\n"
    "I hope these comments are helpful. I would certainly recommend the course to friends, and I would be delighted to attend again next year.\n\n"
    "Yours sincerely,\n\nMinh Anh Tran",
    O('Formal letter conventions maintained throughout; criticism framed diplomatically; suggestions follow logically from the weakness described.', 'Giữ đúng quy ước thư trang trọng; góp ý được diễn đạt khéo léo; đề xuất nối tiếp hợp lý từ hạn chế đã nêu.'))]})
