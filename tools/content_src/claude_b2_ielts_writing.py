from claude_b2_common import O, save

T1_INSTR = "\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant. *(Illustrative data.)*"
T2_TAIL = "\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words."

def task1(prompt, chart, outline, band, model, notes):
    return {'title': 'Writing Task 1', 'minWords': 150, 'minutes': 20, 'prompt': prompt + T1_INSTR, 'chart': chart,
            'outline': outline, 'modelBand': band, 'model': model, 'notes': notes}

def task2(prompt, outline, band, model, notes):
    return {'title': 'Writing Task 2', 'minWords': 250, 'minutes': 40, 'prompt': prompt + T2_TAIL,
            'outline': outline, 'modelBand': band, 'model': model, 'notes': notes}

# ---------------------------------------------------------------- W-A
save('ielts-writing-A', 'ielts', 'writing', 'IELTS Writing Test · Cycling & Online learning', 'Band 5.5–6.5', 1, {'minutes': 60, 'tasks': [
  task1("The line graph below shows the percentage of commuters who travelled to work by bicycle in three cities between 2000 and 2020.",
    {'type': 'line', 'title': 'Commuters cycling to work (%), 2000–2020', 'unit': '%', 'labels': ['2000', '2005', '2010', '2015', '2020'],
     'series': [{'name': 'Northport', 'values': [8, 10, 14, 19, 26]}, {'name': 'Eastfield', 'values': [15, 14, 12, 11, 10]}, {'name': 'Linton', 'values': [5, 5, 6, 6, 7]}]},
    [O('Introduction: paraphrase — share of commuters cycling in three cities, 2000–2020.', 'Mở bài: diễn đạt lại — tỉ lệ người đi làm bằng xe đạp ở ba thành phố, 2000–2020.'),
     O('Overview: Northport rose sharply and finished highest; Eastfield fell gradually; Linton stayed low and almost flat.', 'Tổng quan: Northport tăng mạnh và dẫn đầu cuối kỳ; Eastfield giảm dần; Linton thấp và gần như đi ngang.'),
     O('Body 1: Northport vs Eastfield — crossover between 2005 and 2010 with figures.', 'Thân bài 1: so sánh Northport và Eastfield — điểm giao nhau trong khoảng 2005–2010, kèm số liệu.'),
     O('Body 2: Linton — small, steady increase from 5% to 7%.', 'Thân bài 2: Linton — tăng nhẹ, đều từ 5% lên 7%.')],
    'Band 6.5',
    "The line graph illustrates the proportion of people who cycled to work in three cities, Northport, Eastfield and Linton, over a twenty-year period from 2000 to 2020.\n\n"
    "Overall, cycling became far more popular in Northport, which ended the period with the highest figure, whereas it gradually lost popularity in Eastfield. In Linton, the share of cyclists remained low throughout.\n\n"
    "In 2000, Eastfield had the largest percentage of cycling commuters, at 15%, almost double the figure for Northport (8%). Over the following two decades, however, the two cities moved in opposite directions. The proportion in Northport climbed steadily to 14% in 2010 and then rose more quickly, reaching 19% in 2015 and 26% in 2020. By contrast, Eastfield saw a slow but continuous decline, falling to 12% in 2010 and finishing at just 10%. As a result, Northport overtook Eastfield at some point between 2005 and 2010.\n\n"
    "Linton consistently recorded the lowest rate. Only 5% of its commuters cycled in 2000 and 2005, and this figure increased only marginally afterwards, to 6% in 2010 and 2015 and 7% by the end of the period.",
    O('Clear overview with no numbers; the crossover between Northport and Eastfield is highlighted; every figure is accurate.', 'Tổng quan rõ, không chen số liệu; nêu được điểm giao giữa Northport và Eastfield; mọi số liệu chính xác.')),
  task2("Some people believe that online courses will soon replace traditional classroom teaching at universities. To what extent do you agree or disagree?",
    [O('Introduction: paraphrase + partly agree — online learning will grow but not fully replace classrooms.', 'Mở bài: diễn đạt lại + đồng ý một phần — học trực tuyến sẽ tăng nhưng không thay thế hoàn toàn lớp học.'),
     O('Body 1: why online courses are expanding — flexibility, cost, recorded lectures.', 'Thân bài 1: lý do khóa học trực tuyến mở rộng — linh hoạt, chi phí, bài giảng ghi hình.'),
     O('Body 2: why classrooms remain — labs and practical work, discussion, motivation and networks.', 'Thân bài 2: vì sao lớp học vẫn cần — thí nghiệm, thực hành, thảo luận, động lực và quan hệ.'),
     O('Conclusion: blended model is the likely future.', 'Kết bài: mô hình kết hợp là xu hướng khả thi nhất.')],
    'Band 6.5',
    "With the rapid growth of digital technology, many universities now offer courses entirely online, and some people predict that face-to-face teaching will soon disappear. While I agree that online learning will play a much larger role in higher education, I do not believe it will completely replace traditional classrooms.\n\n"
    "There are clear reasons why online courses are becoming popular. First, they are extremely flexible. Students who have a part-time job or live far from a city can watch lectures whenever it suits them and study at their own pace. Second, online programmes are often cheaper, because universities do not need large buildings and students save money on travel and accommodation. Finally, recorded lectures allow learners to pause and replay difficult explanations, which can improve understanding.\n\n"
    "However, there are several aspects of university life that are difficult to move online. Many subjects, such as medicine, engineering and chemistry, require hands-on practice in laboratories or hospitals, and this cannot be replaced by a video. In addition, real discussion is more natural in a classroom, where students can ask questions immediately and learn from the reactions of their classmates. Studying alone at home can also be demotivating, and many students rely on the routine of attending classes and the friendships and professional contacts they make on campus.\n\n"
    "In conclusion, although online courses will continue to expand because they are flexible and affordable, they are unlikely to replace classroom teaching entirely. A blended approach, combining online lectures with practical and interactive sessions on campus, seems the most realistic future for universities.",
    O('Position is clear and consistent; each body paragraph has a topic sentence with examples; range of linkers used naturally.', 'Lập trường rõ và nhất quán; mỗi đoạn thân có câu chủ đề và ví dụ; từ nối đa dạng, tự nhiên.'))]})

# ---------------------------------------------------------------- W-B
save('ielts-writing-B', 'ielts', 'writing', 'IELTS Writing Test · Household spending & Ageing population', 'Band 6.0–7.0', 2, {'minutes': 60, 'tasks': [
  task1("The bar chart below compares the proportion of household income spent on five categories in two countries in 2022.",
    {'type': 'bar', 'title': 'Share of household income by category (%), 2022', 'unit': '%', 'labels': ['Housing', 'Food', 'Transport', 'Education', 'Leisure'],
     'series': [{'name': 'Country A', 'values': [32, 18, 14, 6, 12]}, {'name': 'Country B', 'values': [24, 29, 11, 13, 7]}]},
    [O('Introduction: paraphrase — share of household income on five categories in two countries, 2022.', 'Mở bài: diễn đạt lại — tỉ lệ thu nhập hộ gia đình chi cho năm nhóm ở hai quốc gia, 2022.'),
     O('Overview: housing is the biggest cost in A, food in B; B spends much more on education, A on leisure.', 'Tổng quan: nhà ở là chi phí lớn nhất ở A, thực phẩm ở B; B chi nhiều hơn hẳn cho giáo dục, A cho giải trí.'),
     O('Body 1: housing and food — the two largest items, compared.', 'Thân bài 1: nhà ở và thực phẩm — hai khoản lớn nhất, so sánh.'),
     O('Body 2: transport, education and leisure.', 'Thân bài 2: đi lại, giáo dục và giải trí.')],
    'Band 7.0',
    "The bar chart compares how households in two countries divided their income between housing, food, transport, education and leisure in 2022.\n\n"
    "Overall, housing was the largest single expense in Country A, while food took the biggest share of the budget in Country B. Families in Country B also devoted a noticeably larger proportion of their income to education, whereas those in Country A spent more on leisure.\n\n"
    "Housing accounted for almost a third of household income in Country A (32%), compared with roughly a quarter (24%) in Country B. The pattern was reversed for food: households in Country B spent 29% of their income on it, considerably more than the 18% recorded in Country A. Taken together, these two essentials absorbed half of the budget in Country A and 53% in Country B.\n\n"
    "Turning to the smaller categories, transport costs were relatively similar, at 14% in Country A and 11% in Country B. The most striking difference concerned education, on which families in Country B spent 13% of their income, more than double the figure for Country A (6%). Leisure showed the opposite trend, making up 12% of spending in Country A but only 7% in Country B.",
    O('Accurate grouping (essentials vs smaller categories); comparative language such as "more than double", "the pattern was reversed".', 'Nhóm thông tin hợp lý (thiết yếu và các khoản nhỏ); dùng ngôn ngữ so sánh như "more than double", "the pattern was reversed".')),
  task2("In many countries, the proportion of older people is steadily increasing. Does this trend have more advantages or disadvantages for society?",
    [O('Introduction: paraphrase + position — disadvantages are significant but can be managed; overall slightly more drawbacks in the short term.', 'Mở bài: diễn đạt lại + lập trường — bất lợi đáng kể nhưng có thể kiểm soát; nhìn chung bất lợi nhiều hơn trước mắt.'),
     O('Body 1: disadvantages — pension and healthcare costs, smaller workforce.', 'Thân bài 1: bất lợi — chi phí lương hưu và y tế, lực lượng lao động thu hẹp.'),
     O('Body 2: advantages — experience, volunteering and family care, the "silver economy".', 'Thân bài 2: lợi ích — kinh nghiệm, tình nguyện và chăm sóc gia đình, "nền kinh tế bạc".'),
     O('Conclusion: drawbacks outweigh benefits unless policies adapt (later retirement, flexible work).', 'Kết bài: bất lợi lớn hơn nếu chính sách không thay đổi (tăng tuổi nghỉ hưu, việc làm linh hoạt).')],
    'Band 7.0',
    "Thanks to better healthcare and falling birth rates, the share of elderly people in the population is rising in many parts of the world. Although an older society brings some genuine benefits, I believe that, at least in the short term, the disadvantages are more significant unless governments adapt their policies.\n\n"
    "The most serious drawback is financial. As more people retire, governments must pay more in pensions while receiving less tax from a shrinking working-age population. At the same time, elderly citizens tend to need more medical treatment and long-term care, which places heavy pressure on public hospitals and care homes. In countries such as Japan, these costs have already forced difficult decisions about taxes and public spending. A smaller workforce can also slow economic growth, as some industries struggle to find enough employees.\n\n"
    "Nevertheless, an ageing population is not simply a burden. Older people possess decades of professional and life experience, and many continue to contribute by mentoring younger colleagues, volunteering or working part-time. Grandparents frequently look after children, allowing parents to stay in employment. Furthermore, the needs of older consumers have created new markets, from accessible travel to health technology, generating jobs and innovation.\n\n"
    "In conclusion, while older citizens make valuable contributions to their families and communities, the economic pressures created by an ageing population currently outweigh these advantages. However, measures such as raising the retirement age gradually and encouraging flexible employment for older workers could turn this demographic change into an opportunity rather than a problem, while investment in healthy ageing would reduce the need for expensive long-term care.",
    O('Answers the exact question ("more advantages or disadvantages") with a clear verdict; balanced but decisive.', 'Trả lời đúng câu hỏi ("lợi nhiều hơn hay hại nhiều hơn") và có kết luận rõ; cân bằng nhưng dứt khoát.'))]})

# ---------------------------------------------------------------- W-C
save('ielts-writing-C', 'ielts', 'writing', 'IELTS Writing Test · Museum visitors & Working from home', 'Band 6.5–7.5', 3, {'minutes': 60, 'tasks': [
  task1("The line graph below shows the number of visitors (in thousands) to three types of museum in a European city from 2014 to 2022.",
    {'type': 'line', 'title': 'Museum visitors (thousands), 2014–2022', 'unit': 'thousand visitors', 'labels': ['2014', '2016', '2018', '2020', '2022'],
     'series': [{'name': 'Science museum', 'values': [420, 460, 510, 190, 540]}, {'name': 'Art gallery', 'values': [380, 370, 390, 150, 330]}, {'name': 'History museum', 'values': [250, 280, 300, 120, 360]}]},
    [O('Introduction: paraphrase the graph (three museum types, 2014–2022).', 'Mở bài: diễn đạt lại biểu đồ (ba loại bảo tàng, 2014–2022).'),
     O('Overview: all three collapsed in 2020; science and history recovered above earlier levels, the art gallery did not.', 'Tổng quan: cả ba giảm mạnh năm 2020; bảo tàng khoa học và lịch sử phục hồi vượt mức cũ, phòng tranh thì không.'),
     O('Body 1: 2014–2018 trends.', 'Thân bài 1: xu hướng 2014–2018.'),
     O('Body 2: the 2020 fall and the 2022 recovery.', 'Thân bài 2: cú giảm năm 2020 và mức phục hồi năm 2022.')],
    'Band 7.5',
    "The line graph tracks visitor numbers at a science museum, an art gallery and a history museum in a European city between 2014 and 2022.\n\n"
    "The most notable feature is a dramatic fall in attendance at all three venues in 2020. While the science and history museums subsequently recovered to exceed their pre-2020 figures, the art gallery remained below its earlier level.\n\n"
    "Between 2014 and 2018, the science museum was consistently the most visited, with numbers rising from 420,000 to 510,000. The history museum showed a similar upward trend, growing from 250,000 to 300,000, whereas attendance at the art gallery was broadly stable, fluctuating between 370,000 and 390,000.\n\n"
    "In 2020, visitor numbers plummeted across the board: the science museum received only 190,000 visitors, the art gallery 150,000 and the history museum 120,000. By 2022, however, the science museum had rebounded to a peak of 540,000, and the history museum had grown even more strongly, reaching 360,000 and thereby overtaking the art gallery for the first time. The gallery's recovery was more modest, with 330,000 visitors, some 60,000 fewer than in 2018.",
    O('Overview identifies the key event (2020) and the contrasting recoveries; precise figures and varied vocabulary (plummeted, rebounded, overtaking).', 'Tổng quan nêu được sự kiện chính (2020) và mức phục hồi khác nhau; số liệu chính xác, từ vựng đa dạng (plummeted, rebounded, overtaking).')),
  task2("Since the pandemic, many employees have continued to work from home for some or all of the week. Do you think this is a positive or negative development?",
    [O('Introduction: paraphrase + mostly positive, provided it is optional and well managed.', 'Mở bài: diễn đạt lại + chủ yếu tích cực, với điều kiện là tự nguyện và được quản lý tốt.'),
     O('Body 1: benefits — commuting time and cost, productivity on focused tasks, wider talent pool.', 'Thân bài 1: lợi ích — tiết kiệm thời gian và chi phí đi lại, năng suất với việc cần tập trung, tuyển người ở xa.'),
     O('Body 2: drawbacks — isolation, blurred boundaries, weaker training for new staff; solutions (hybrid).', 'Thân bài 2: bất lợi — cô lập, ranh giới công việc mờ nhạt, đào tạo nhân viên mới kém hơn; giải pháp (làm kết hợp).'),
     O('Conclusion: positive overall when combined with time in the office.', 'Kết bài: nhìn chung tích cực khi kết hợp với thời gian ở văn phòng.')],
    'Band 7.5',
    "The pandemic forced millions of employees to work from home, and for many the arrangement has become permanent, at least for part of the week. In my view, this is largely a positive development, provided that remote work remains a choice rather than an obligation and that companies manage it carefully.\n\n"
    "The advantages for workers are considerable. Eliminating the daily commute can save several hours a week, along with the cost of fuel or public transport, and this time can be spent with family or on exercise. Many people also find that they complete tasks requiring deep concentration, such as writing reports or analysing data, more efficiently away from the interruptions of a busy office. Employers benefit too: they can reduce spending on office space and recruit talented staff who live far from the company's headquarters.\n\n"
    "That said, remote work has real drawbacks. Working alone can lead to loneliness and a sense of disconnection from colleagues, and the boundary between professional and private life can become blurred when the kitchen table is also the office. New and younger employees may suffer most, since they learn a great deal informally by observing experienced colleagues and asking quick questions. These problems, however, are not arguments for abandoning home working altogether; rather, they suggest that a hybrid model, with regular days in the office for collaboration and training, offers the best balance.\n\n"
    "In conclusion, I believe that the shift towards working from home is beneficial overall, as it gives people more time and flexibility. Its disadvantages are best addressed not by returning to the old model but by combining remote and office-based work.",
    O('Nuanced position stated at the start and refined in the conclusion; concession handled with "That said… however"; sophisticated but natural vocabulary.', 'Lập trường có chiều sâu, nêu ở mở bài và được làm rõ ở kết bài; nhượng bộ bằng "That said… however"; từ vựng nâng cao mà tự nhiên.'))]})

# ---------------------------------------------------------------- W-D
save('ielts-writing-D', 'ielts', 'writing', 'IELTS Writing Test · Water use & Children and technology', 'Band 6.0–7.0', 2, {'minutes': 60, 'tasks': [
  task1("The bar chart below shows average daily water use per person (in litres) for four purposes in a city in 2010 and 2020.",
    {'type': 'bar', 'title': 'Average daily water use per person (litres)', 'unit': 'litres', 'labels': ['Showering/bathing', 'Toilet flushing', 'Laundry', 'Garden'],
     'series': [{'name': '2010', 'values': [55, 40, 25, 30]}, {'name': '2020', 'values': [48, 26, 18, 34]}]},
    [O('Introduction: paraphrase — litres per person per day, four purposes, 2010 vs 2020.', 'Mở bài: diễn đạt lại — số lít mỗi người mỗi ngày cho bốn mục đích, 2010 so với 2020.'),
     O('Overview: total use fell; three indoor uses decreased, garden use rose slightly; showering remained the largest.', 'Tổng quan: tổng lượng nước giảm; ba mục đích trong nhà giảm, tưới vườn tăng nhẹ; tắm vẫn dùng nhiều nhất.'),
     O('Body 1: showering and toilet flushing (biggest fall).', 'Thân bài 1: tắm và xả nước bồn cầu (giảm mạnh nhất).'),
     O('Body 2: laundry and garden; totals 150 → 126.', 'Thân bài 2: giặt giũ và tưới vườn; tổng từ 150 xuống 126 lít.')],
    'Band 7.0',
    "The bar chart compares the average amount of water each person used per day for four purposes in a city in 2010 and 2020.\n\n"
    "Overall, daily water consumption per person declined over the decade, with three of the four uses showing a decrease. Showering and bathing accounted for the most water in both years, while garden use was the only category to increase.\n\n"
    "In 2010, a typical resident used 55 litres a day for showering and bathing, and this fell slightly to 48 litres in 2020. The sharpest reduction was in toilet flushing, which dropped from 40 litres to 26 litres, a fall of 35%. Consequently, toilets went from being the second-largest use of water to the third.\n\n"
    "Water used for laundry also decreased, from 25 litres to 18 litres per day. By contrast, garden use rose modestly from 30 litres to 34 litres, making it the second-largest category by 2020. Taken together, average daily use fell from 150 litres per person in 2010 to 126 litres in 2020.",
    O('Calculates helpful totals and a percentage without overloading; notes change in rank order.', 'Tính tổng và phần trăm hữu ích mà không quá tải số liệu; nêu được sự thay đổi thứ hạng.')),
  task2("Children today spend a lot of time using smartphones and tablets. Some people think this harms their development, while others believe it helps them prepare for the modern world. Discuss both views and give your own opinion.",
    [O('Introduction: paraphrase both views + opinion: harm depends on how and how much devices are used.', 'Mở bài: diễn đạt lại hai quan điểm + ý kiến riêng: tác hại tùy cách dùng và thời lượng.'),
     O('Body 1: the harm view — sleep, physical activity, attention, face-to-face skills.', 'Thân bài 1: quan điểm có hại — giấc ngủ, vận động, sự tập trung, kỹ năng giao tiếp trực tiếp.'),
     O('Body 2: the preparation view — digital literacy, learning apps, communication.', 'Thân bài 2: quan điểm có ích — năng lực số, ứng dụng học tập, giao tiếp.'),
     O('Conclusion: limited, guided use with adult involvement.', 'Kết bài: dùng có giới hạn, có hướng dẫn và sự tham gia của người lớn.')],
    'Band 6.5',
    "Smartphones and tablets have become part of everyday life, even for very young children. Some people argue that this constant use of screens damages children's development, while others think it gives them skills they will need in the future. In my opinion, both views contain some truth, and the effect depends mainly on how much and in what way children use these devices.\n\n"
    "On the one hand, there are good reasons to be worried. Children who spend hours on screens often sleep less, especially if they use devices late in the evening, and they may spend less time playing outside and being physically active. Fast-moving games and short videos might also make it harder for them to concentrate on slower tasks such as reading a book. Moreover, if children communicate mainly through screens, they have fewer opportunities to practise face-to-face skills like reading facial expressions or resolving disagreements.\n\n"
    "On the other hand, supporters of technology point out that the modern world is digital. Children who learn to search for information, create presentations and use educational apps develop digital literacy that will be essential at school and at work. Some apps teach languages, mathematics or coding in an engaging way, and video calls allow children to stay in contact with relatives who live far away.\n\n"
    "In my view, devices are neither good nor bad in themselves. The real problem is unlimited and unsupervised use. If parents set clear time limits, choose high-quality content and sometimes use the devices together with their children, technology can support learning without replacing sleep, exercise and real-life friendships.",
    O('Both views discussed fully before a clear personal opinion; "On the one hand / On the other hand" structure used appropriately.', 'Bàn đủ hai quan điểm trước khi nêu ý kiến riêng rõ ràng; dùng cấu trúc "On the one hand / On the other hand" đúng chỗ.'))]})
