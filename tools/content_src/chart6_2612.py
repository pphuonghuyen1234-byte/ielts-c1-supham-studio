"""Bộ 6 biểu đồ (12/2026): 6 đề IELTS Writing Task 1 + 6 đề Cambridge C1 Advanced Writing (Part 2 report) chế từ cùng số liệu.
Đề bài và số liệu theo ảnh người dùng gửi; biểu đồ vẽ lại bằng bộ vẽ của web; bài mẫu, dàn ý, nhận xét và đề Cambridge do Claude tự viết.
Không chép bài mẫu hay hình có bản quyền. Văn bản không dùng dấu gạch dài theo yêu cầu người dùng."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from chart6_svgs import ESTATE_NOW, ESTATE_PLAN
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COL, LABEL, ADDED = 'chart6-2612', 'Bộ 6 biểu đồ 12/2026', '2026-12-27'
T1_TAIL = '\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.'
def O(*pairs): return [{'en': e, 'vi': v} for e, v in pairs]
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

CH = {}
CH['devices'] = [{'type': 'bar', 'title': 'Electronic devices used in Australia, 2008 (% of each age group)', 'unit': '%', 'min': 0, 'max': 70, 'ticks': 7,
    'labels': ['12-24', '25-50', '51-75', '76+'],
    'series': [{'name': 'Smartphone', 'values': [67, 42, 32, 8]}, {'name': 'Tablet', 'values': [30, 40, 21, 4]},
               {'name': 'Laptop', 'values': [4, 10, 41, 27]}, {'name': 'E-reader', 'values': [1, 5, 4, 62]}]}]
CH['rep'] = [{'type': 'pie', 'title': 'Reasons for voting for a student representative (%)', 'pies': [
    {'title': 'Students aged 18-22', 'slices': [['Easy to talk to', 32], ['Good speaker', 24], ['Can be trusted', 20], ['Can handle negotiations', 16], ['Knows local traditions', 8]]},
    {'title': 'Students aged 23-50', 'slices': [['Easy to talk to', 22], ['Good speaker', 20], ['Can be trusted', 26], ['Can handle negotiations', 22], ['Knows local traditions', 10]]}]}]
CH['sun'] = [{'type': 'line', 'title': 'Average daily hours of sunshine', 'unit': 'hours', 'min': 0, 'max': 12, 'ticks': 6, 'labels': MON,
              'series': [{'name': 'Melbourne', 'values': [10, 9, 8, 7, 6, 6, 6, 6, 6, 7, 8, 10], 'dashed': True}, {'name': 'Darwin', 'values': [6, 7, 8, 9, 10, 11, 11, 11, 11, 10, 9, 8]}]},
             {'type': 'line', 'title': 'Average temperature', 'unit': '°C', 'min': 0, 'max': 33, 'ticks': 11, 'labels': MON,
              'series': [{'name': 'Melbourne', 'values': [6, 9, 11, 13, 15, 17, 18, 17, 14.5, 12, 10, 7.5], 'dashed': True}, {'name': 'Darwin', 'values': [18, 20.5, 23, 25.5, 26.5, 27.5, 29, 30, 27.5, 25.5, 24, 21]}]}]
CH['alone'] = [{'type': 'bar', 'title': 'People living alone in the USA, 1850-2000 (millions)', 'unit': 'million people', 'min': 0, 'max': 18, 'ticks': 9, 'decimals': 1,
    'labels': ['1850', '1900', '1950', '2000'],
    'series': [{'name': '17-26', 'values': [2.4, 2.2, 1.8, 5.0]}, {'name': '27-36', 'values': [2.4, 2.5, 2.4, 8.0]}, {'name': '37-46', 'values': [2.6, 3.0, 2.8, 7.0]},
               {'name': '47-54', 'values': [2.5, 3.2, 3.2, 13.0]}, {'name': '55-64', 'values': [3.0, 3.6, 9.0, 17.0]}]}]
CH['health'] = [{'type': 'line', 'title': 'Satisfaction with the healthcare system (% of people)', 'unit': '%', 'min': 0, 'max': 70, 'ticks': 7, 'labels': ['1991', '1998', '2007'],
    'series': [{'name': 'Canada', 'values': [58, 19, 40]}, {'name': 'UK', 'values': [23, 25, 29]}, {'name': 'Netherlands', 'values': [48, 49, 47]}, {'name': 'US', 'values': [10, 11, 12]}]}]
CH['estate'] = [{'type': 'svg', 'title': 'Housing estate now', 'svg': ESTATE_NOW},
                {'type': 'svg', 'title': 'Plan for developing the housing estate', 'svg': ESTATE_PLAN, 'footnote': 'Bản đồ vẽ lại theo đề; phía trên mỗi bản đồ là hướng Bắc.'}]

IELTS = [
 dict(key='devices', vis='bar', name='Electronic devices in Australia 2008',
  prompt='The bar chart illustrates the percentage of people in four age groups in Australia who used different types of electronic devices in 2008.',
  outline=O(('Introduction: paraphrase the chart (four devices, four age groups, Australia, 2008).', 'Mở bài: diễn đạt lại biểu đồ (bốn thiết bị, bốn nhóm tuổi, Úc, 2008).'),
            ('Overview: smartphones and tablets were mainly used by younger people; laptops peaked in late middle age; e-readers were dominant only among the oldest.', 'Tổng quan: điện thoại thông minh và máy tính bảng chủ yếu do người trẻ dùng; máy tính xách tay cao nhất ở nhóm trung niên lớn tuổi; máy đọc sách chỉ áp đảo ở nhóm già nhất.'),
            ('Body 1: smartphones 67% to 8%; tablets peak 40% among 25 to 50, then fall to 4%.', 'Thân bài 1: điện thoại 67% xuống 8%; máy tính bảng cao nhất 40% ở nhóm 25 đến 50, rồi giảm còn 4%.'),
            ('Body 2: laptops 4% rising to 41% for 51 to 75, then 27%; e-readers 1 to 5% before jumping to 62% for those over 75.', 'Thân bài 2: máy tính xách tay 4% tăng lên 41% ở nhóm 51 đến 75 rồi 27%; máy đọc sách 1 đến 5% trước khi vọt lên 62% ở nhóm trên 75.')),
  model="""The bar chart shows what proportion of Australians in four age brackets used smartphones, tablets, laptops and e-readers in 2008.

Overall, there was a clear link between age and the type of device people preferred. Smartphones and tablets were most popular with younger Australians, laptops were most widely used by people in late middle age, and e-readers were common only among the oldest group, where they were the leading device.

Smartphone use declined steadily with age. Two thirds of people aged 12 to 24 (67%) used one, compared with 42% of those aged 25 to 50 and 32% of the 51 to 75 group, while the figure for people over 75 was just 8%. Tablets followed a slightly different pattern, peaking at 40% among 25 to 50 year olds before falling to 21% and then only 4% in the oldest bracket.

Laptops and e-readers showed the opposite tendency. Only 4% of the youngest group used a laptop, but the figure rose to 41% among people aged 51 to 75, making it the most popular device for that group, before easing to 27%. E-readers were barely used by anyone under 76, at between 1% and 5%, yet they were used by 62% of people aged 76 and over.""",
  notes=('The overview links each device to an age profile instead of listing bars; comparisons are precise (two thirds, peaking at, the opposite tendency); every figure is accurate; about 205 words.', 'Tổng quan gắn mỗi thiết bị với một nhóm tuổi thay vì liệt kê từng cột; so sánh chính xác (two thirds, peaking at, the opposite tendency); mọi số liệu đúng; khoảng 205 từ.')),
 dict(key='rep', vis='pie', name='Choosing a student representative',
  prompt='The charts below show the reasons why students in two age groups voted for a particular candidate to be their student representative.',
  outline=O(('Introduction: paraphrase (reasons for voting, two age groups, five reasons).', 'Mở bài: diễn đạt lại (lý do bỏ phiếu, hai nhóm tuổi, năm lý do).'),
            ('Overview: younger students valued approachability most, older students valued trust most; local traditions mattered least to both.', 'Tổng quan: sinh viên trẻ coi trọng sự dễ gần nhất, sinh viên lớn tuổi coi trọng sự tin cậy nhất; hiểu truyền thống địa phương ít quan trọng nhất với cả hai.'),
            ('Body 1: 18 to 22 group in order 32, 24, 20, 16, 8.', 'Thân bài 1: nhóm 18 đến 22 theo thứ tự 32, 24, 20, 16, 8.'),
            ('Body 2: 23 to 50 group, trust 26, approachability and negotiation 22 each, speaking 20, traditions 10; compare with the younger group.', 'Thân bài 2: nhóm 23 đến 50, tin cậy 26, dễ gần và đàm phán mỗi mục 22, ăn nói 20, truyền thống 10; so sánh với nhóm trẻ.')),
  model="""The two pie charts compare the reasons given by students aged 18 to 22 and those aged 23 to 50 for voting for a particular candidate as their student representative.

Overall, the younger students were most influenced by how approachable the candidate was, whereas older students placed the greatest value on trustworthiness. For both groups, the candidate's knowledge of local traditions was the least important consideration.

Among students aged 18 to 22, almost a third (32%) voted for the candidate because they were easy to talk to. Being a good speaker was the second most common reason, at 24%, followed by being trustworthy at 20%. Fewer students mentioned the ability to handle negotiations (16%), and only 8% were swayed by knowledge of local traditions.

The older students had a more evenly balanced set of priorities. Trustworthiness was cited by 26%, six points more than among the younger voters. Being easy to talk to and being able to negotiate were each chosen by 22%, which meant that approachability was ten points less important than for the 18 to 22 group, while negotiation skills were six points more important. Good speaking skills accounted for 20% of votes, and local traditions remained the least significant factor at 10%.""",
  notes=('The overview contrasts the top reason in each group and the common lowest reason; differences between the groups are calculated in percentage points; about 200 words.', 'Tổng quan đối chiếu lý do hàng đầu của mỗi nhóm và lý do thấp nhất chung; chênh lệch giữa hai nhóm được tính bằng điểm phần trăm; khoảng 200 từ.')),
 dict(key='sun', vis='line', name='Sunshine and temperature in Melbourne and Darwin',
  prompt='The graphs illustrate the average daily hours of sunshine and the average temperatures throughout the year in Melbourne and Darwin, two Australian cities.',
  outline=O(('Introduction: paraphrase (two line graphs, sunshine and temperature, two cities, twelve months).', 'Mở bài: diễn đạt lại (hai biểu đồ đường, nắng và nhiệt độ, hai thành phố, mười hai tháng).'),
            ('Overview: sunshine patterns are opposite (Darwin sunniest mid year, Melbourne at the start and end); both cities warm up until July or August, but Darwin is always much hotter.', 'Tổng quan: số giờ nắng trái ngược (Darwin nhiều nắng giữa năm, Melbourne đầu và cuối năm); cả hai ấm dần đến tháng 7 hoặc 8 nhưng Darwin luôn nóng hơn nhiều.'),
            ('Body 1: sunshine; Melbourne 10 to 6 hours (May to September) then 10; Darwin 6 to 11 (June to September) then 8.', 'Thân bài 1: giờ nắng; Melbourne 10 xuống 6 giờ (tháng 5 đến 9) rồi 10; Darwin 6 lên 11 (tháng 6 đến 9) rồi 8.'),
            ('Body 2: temperature; Darwin 18 to 30 in August then 21; Melbourne 6 to 18 in July then about 8.', 'Thân bài 2: nhiệt độ; Darwin 18 lên 30 vào tháng 8 rồi 21; Melbourne 6 lên 18 vào tháng 7 rồi khoảng 8.')),
  model="""The two line graphs show the average number of hours of sunshine per day and the average temperature in Melbourne and Darwin over a twelve month period.

Overall, the two cities had opposite sunshine patterns: Darwin was sunniest in the middle of the year, whereas Melbourne enjoyed the most sunshine at the beginning and end. Temperatures in both cities rose until July or August and then fell, but Darwin was considerably warmer throughout the year.

In terms of sunshine, Melbourne began the year with 10 hours a day, but this figure fell steadily to 6 hours in May and stayed at that level until September. It then climbed back to 10 hours by December. Darwin followed the reverse trend, rising from 6 hours in January to 11 hours in June and remaining there until September, before dropping to 8 hours at the end of the year. The two cities had the same amount of sunshine in March and again in November.

As for temperature, Darwin started at about 18°C and warmed gradually to a peak of 30°C in August, after which it cooled to around 21°C in December. Melbourne was roughly 12 degrees cooler in most months, rising from just 6°C in January to a high of 18°C in July and falling back to about 8°C by December.""",
  notes=('Two graphs are linked in one overview; the crossing points (March and November) add a useful comparison; temperature difference is summarised rather than repeated month by month; about 215 words.', 'Hai biểu đồ được nối trong một đoạn tổng quan; điểm giao nhau (tháng 3 và tháng 11) là so sánh đắt giá; chênh lệch nhiệt độ được khái quát thay vì nhắc từng tháng; khoảng 215 từ.')),
 dict(key='alone', vis='bar', name='Living alone in the USA 1850 to 2000',
  prompt='The bar chart below shows the number of people, in millions, who were living alone in the USA between 1850 and 2000, by age group.',
  outline=O(('Introduction: paraphrase (five age groups, four years, millions).', 'Mở bài: diễn đạt lại (năm nhóm tuổi, bốn mốc năm, đơn vị triệu người).'),
            ('Overview: all groups grew, mostly after 1950; the 55 to 64 group was always highest and grew most.', 'Tổng quan: mọi nhóm đều tăng, chủ yếu sau 1950; nhóm 55 đến 64 luôn cao nhất và tăng mạnh nhất.'),
            ('Body 1: 1850 to 1950 broadly stable at 2 to 3.6 million, except 55 to 64 rising to 9 million in 1950.', 'Thân bài 1: 1850 đến 1950 khá ổn định ở mức 2 đến 3,6 triệu, trừ nhóm 55 đến 64 tăng lên 9 triệu năm 1950.'),
            ('Body 2: 2000; 55 to 64 at 17, 47 to 54 at 13, 27 to 36 at 8, 37 to 46 at 7, 17 to 26 at 5.', 'Thân bài 2: năm 2000; 55 đến 64 đạt 17, 47 đến 54 đạt 13, 27 đến 36 đạt 8, 37 đến 46 đạt 7, 17 đến 26 đạt 5.')),
  model="""The bar chart compares the number of people in five age groups who lived alone in the USA in 1850, 1900, 1950 and 2000.

Overall, the number of people living alone increased in every age group, with most of the growth taking place in the second half of the period. The oldest group, those aged 55 to 64, had the highest figure in every year and also saw by far the largest rise.

Between 1850 and 1950, the figures for most groups changed very little. The number of people aged 17 to 26 living alone actually fell slightly, from 2.4 million to 1.8 million, while the totals for the 27 to 36, 37 to 46 and 47 to 54 groups stayed between about 2.4 and 3.2 million. The exception was the 55 to 64 group, which rose from 3 million in 1850 to 9 million in 1950.

By 2000, however, every group had grown substantially. The number of 55 to 64 year olds living alone reached 17 million, and the 47 to 54 group had climbed to 13 million, about five times its 1850 level. The figures for people aged 27 to 36 and 37 to 46 rose to 8 million and 7 million respectively, while the youngest group, although still the smallest, more than doubled to 5 million.""",
  notes=('Data are grouped by period (stable until 1950, sharp growth afterwards) rather than by bar; the one exception is singled out; multiplication language (five times, more than doubled) is accurate; about 215 words.', 'Số liệu được nhóm theo giai đoạn (ổn định đến 1950, tăng mạnh sau đó) thay vì từng cột; trường hợp ngoại lệ được tách riêng; ngôn ngữ cấp số (five times, more than doubled) chính xác; khoảng 215 từ.')),
 dict(key='health', vis='line', name='Satisfaction with healthcare in four countries',
  prompt="The graph below shows people's level of satisfaction with the health care system in four countries between 1991 and 2007.",
  outline=O(('Introduction: paraphrase (four countries, 1991, 1998, 2007, percentage satisfied).', 'Mở bài: diễn đạt lại (bốn nước, 1991, 1998, 2007, tỷ lệ hài lòng).'),
            ('Overview: Canada fluctuated sharply, the other three were stable; the Netherlands was highest for most of the period, the US always lowest.', 'Tổng quan: Canada biến động mạnh, ba nước còn lại ổn định; Hà Lan cao nhất phần lớn giai đoạn, Mỹ luôn thấp nhất.'),
            ('Body 1: Canada 58 to 19 to 40; the Netherlands 48, 49, 47.', 'Thân bài 1: Canada 58 xuống 19 rồi 40; Hà Lan 48, 49, 47.'),
            ('Body 2: UK 23 to 25 to 29; US 10 to 11 to 12.', 'Thân bài 2: Anh 23 lên 25 rồi 29; Mỹ 10 lên 11 rồi 12.')),
  model="""The line graph shows the percentage of people in Canada, the UK, the Netherlands and the US who were satisfied with their country's healthcare system in 1991, 1998 and 2007.

Overall, satisfaction in Canada fluctuated dramatically, while the figures for the other three countries changed relatively little. The Netherlands had the highest level of satisfaction for most of the period, whereas the US consistently recorded the lowest.

In 1991, Canada had the most satisfied population of the four countries, at 58%. However, this proportion collapsed to just 19% in 1998, the lowest figure apart from the US, before recovering to 40% in 2007. The Netherlands, in contrast, was remarkably stable: around 48% of people were satisfied in 1991 and 49% in 1998, with a slight fall to 47% in the final year. As a result, the Netherlands overtook Canada in 1998 and remained ahead in 2007.

The UK and the US both saw small but steady improvements. Satisfaction in the UK rose from 23% to 25% and then to 29%, which meant that it briefly moved above Canada in 1998. In the US, the figure edged up from 10% to 11% and finally to 12%, so it remained far below the other three countries throughout.""",
  notes=('The overview separates the volatile country from the stable ones and names the highest and lowest; rankings and overtaking are described, which shows real comparison; about 210 words.', 'Tổng quan tách nước biến động khỏi các nước ổn định và nêu nước cao nhất, thấp nhất; mô tả thứ hạng và việc vượt lên cho thấy so sánh thật sự; khoảng 210 từ.')),
 dict(key='estate', vis='map', name='Housing estate development plan',
  prompt='The maps below show a housing estate as it is now and a plan for developing it in the future.',
  outline=O(('Introduction: paraphrase (present layout and proposed development of a housing estate).', 'Mở bài: diễn đạt lại (bố cục hiện tại và quy hoạch phát triển một khu nhà ở).'),
            ('Overview: most woodland will be cleared; large houses replaced by more, smaller homes; new leisure facilities added.', 'Tổng quan: phần lớn rừng bị chặt; nhà lớn được thay bằng nhiều nhà nhỏ hơn; thêm tiện ích giải trí.'),
            ('Body 1: woodland 6,000 trees to 250 along the north; U-shaped private road replaced by a straight road running south.', 'Thân bài 1: rừng từ 6.000 cây còn 250 cây dọc phía bắc; đường riêng hình chữ U được thay bằng đường thẳng chạy về phía nam.'),
            ('Body 2: four-bedroom houses removed; one, two and three-bedroom houses around a flower garden in the south; lake in the north west, tennis courts in the north east, parkland.', 'Thân bài 2: bỏ nhà bốn phòng ngủ; nhà một, hai, ba phòng ngủ quanh vườn hoa ở phía nam; hồ ở tây bắc, sân tennis ở đông bắc, công viên.')),
  model="""The two maps show the current layout of a housing estate and the changes that are planned for it in the future.

Overall, the estate will be transformed. Most of its woodland will be cleared to make room for a larger number of smaller homes, and several new leisure facilities will be introduced, so that the area becomes more densely built up but also more suited to recreation.

At present, the estate is almost entirely covered by woodland of about 6,000 trees. A U-shaped private road leads in from the main road on the northern edge and loops around the centre of the site. Under the plan, only 250 trees will remain, in a narrow strip along the northern boundary, and the existing road will be replaced by a new private road running straight south from the main road into the middle of the estate.

The housing will also change considerably. The four-bedroom houses that are currently scattered among the trees will be removed, and a larger number of one, two and three-bedroom houses will be built in a horseshoe shape around a central flower garden in the south. In addition, a lake will be created in the north west, with tennis courts to the east of the new road, while the remaining open land will be turned into parkland.""",
  notes=('Uses future passive forms consistently for planned changes (will be cleared, will be replaced); locations are given with compass directions; the overview summarises the character of the change, not just a list; about 220 words.', 'Dùng bị động tương lai nhất quán cho thay đổi dự kiến (will be cleared, will be replaced); vị trí dùng phương hướng; tổng quan khái quát tính chất thay đổi chứ không chỉ liệt kê; khoảng 220 từ.')),
]

# Đề Cambridge C1 Advanced: Part 2 (report hoặc proposal) chế từ cùng số liệu.
CAM = [
 dict(key='devices', name='Report: Technology for all ages', kind='Report',
  prompt="""You are a member of a community group in a town in Australia. The group wants to run free technology classes for local residents and has looked at national figures on the devices people of different ages use (see the chart).

The group leader has asked you to write a **report** in which you **describe** what the figures show about different age groups, **explain** which groups would benefit most from classes, and **recommend** which devices the classes should focus on.

Write your **report** in **220 to 260 words**.""",
  outline=O(('Heading and introduction: purpose of the report and source of the data.', 'Tiêu đề và mở đầu: mục đích báo cáo và nguồn số liệu.'),
            ('Section 1 Findings: young people use smartphones and tablets, older adults laptops, the oldest e-readers.', 'Mục 1 Kết quả: người trẻ dùng điện thoại và máy tính bảng, người lớn tuổi dùng máy tính xách tay, nhóm già nhất dùng máy đọc sách.'),
            ('Section 2 Who needs help: people over 75 use smartphones very little, so they risk missing online services.', 'Mục 2 Ai cần hỗ trợ: người trên 75 rất ít dùng điện thoại nên dễ bỏ lỡ dịch vụ trực tuyến.'),
            ('Section 3 Recommendations: smartphone basics for older residents, laptop skills for 51 to 75, young volunteers as tutors.', 'Mục 3 Đề xuất: điện thoại cơ bản cho người cao tuổi, kỹ năng máy tính xách tay cho nhóm 51 đến 75, tình nguyện viên trẻ làm người hướng dẫn.')),
  model="""Report on planned technology classes

Introduction
The aim of this report is to identify which local residents would benefit most from our free technology classes. It is based on national figures showing the devices used by four age groups.

What the figures show
Device use varies sharply with age. Smartphones are used by two thirds of people aged 12 to 24, but by only 8% of those over 75. Tablets are most popular among 25 to 50 year olds, while laptops are used most widely by people aged 51 to 75 (41%). Interestingly, e-readers are used by 62% of the oldest residents, although hardly anyone younger uses them.

Who would benefit most
The clearest need is among residents over 75. Their high use of e-readers suggests that they are willing to adopt technology, yet very few use smartphones, which are now needed for banking, medical appointments and contacting family. People aged 51 to 75 already use laptops, but many may lack confidence with mobile devices.

Recommendations
I would recommend that the classes concentrate on smartphones, starting with basic skills such as making video calls, using maps and booking appointments online. A second course could help people aged 51 to 75 transfer their laptop skills to tablets and phones. Finally, since young people are by far the most confident smartphone users, we could invite local students to volunteer as tutors. This would keep costs low and also bring different generations together.""",
  notes=('Clear report layout with headings; data are used selectively to support a purpose rather than described in full; recommendations follow logically from the findings; neutral, formal register; about 250 words.', 'Bố cục báo cáo rõ ràng có tiêu đề mục; số liệu được chọn lọc để phục vụ mục đích thay vì mô tả hết; đề xuất xuất phát hợp lý từ kết quả; văn phong trung tính, trang trọng; khoảng 250 từ.')),
 dict(key='rep', name='Report: Student representative elections', kind='Report',
  prompt="""Your college recently held an election for student representative, and students were asked why they voted for their chosen candidate. The results for two age groups are shown in the charts.

The college principal has asked you to write a **report** for the student council. In your report you should **summarise** the main differences between the two groups, **suggest** reasons for these differences, and **recommend** what future candidates should do to win the support of all students.

Write your **report** in **220 to 260 words**.""",
  outline=O(('Introduction: purpose and data source.', 'Mở đầu: mục đích và nguồn số liệu.'),
            ('Main differences: younger students choose approachable candidates (32%), older students choose trustworthy ones (26%) and value negotiation more.', 'Khác biệt chính: sinh viên trẻ chọn người dễ gần (32%), sinh viên lớn tuổi chọn người đáng tin (26%) và coi trọng đàm phán hơn.'),
            ('Possible reasons: older students have jobs and families, need a representative who gets results.', 'Lý do có thể: sinh viên lớn tuổi đi làm, có gia đình, cần người đại diện mang lại kết quả.'),
            ('Recommendations: be visible and friendly, keep promises, report back, show negotiation results.', 'Đề xuất: hiện diện và thân thiện, giữ lời hứa, báo cáo lại, cho thấy kết quả đàm phán.')),
  model="""Report on voting in the student representative election

Purpose
This report examines why students of different ages voted as they did in the recent election, and suggests how future candidates could appeal to the whole student body.

Main differences
The most striking contrast concerns what students valued most. Among 18 to 22 year olds, nearly a third chose their candidate because he or she was easy to talk to, whereas only 22% of students aged 23 to 50 gave this reason. Older students placed more weight on trustworthiness (26%) and on the ability to negotiate (22%, compared with 16% of younger students). Knowledge of local traditions mattered little to either group.

Possible explanations
Younger students, many of whom have recently left home, may simply want a representative who is friendly and approachable when they have a problem. Mature students, on the other hand, often combine their studies with work or family responsibilities. They are likely to have less time to attend meetings and therefore need someone they can rely on to represent their interests effectively, particularly in discussions with college management.

Recommendations
Future candidates should aim to combine both sets of qualities. Firstly, they should make themselves visible and easy to contact, for example through regular drop-in sessions and online question times. Secondly, to build trust, they should make only realistic promises and report back regularly on what they have achieved. Finally, sharing concrete examples of successful negotiations, such as changes to timetables, would reassure older students that their concerns are taken seriously.""",
  notes=('Explains differences instead of only reporting them, which is what a C1 report requires; uses hedging for speculation (may simply want, are likely to); recommendations are specific and sequenced; about 255 words.', 'Giải thích sự khác biệt thay vì chỉ báo cáo, đúng yêu cầu báo cáo C1; dùng ngôn ngữ rào đón khi suy đoán (may simply want, are likely to); đề xuất cụ thể và có trình tự; khoảng 255 từ.')),
 dict(key='sun', name='Proposal: When to visit Melbourne or Darwin', kind='Proposal',
  prompt="""Your English club is planning a two-week study trip to Australia next year and must choose between Melbourne and Darwin. A member has found information about the climate in both cities (see the graphs).

The club secretary has asked members to send in **proposals**. Your proposal should **compare** the weather in the two cities at different times of year, **recommend** which city to visit and when, and **explain** what activities the weather would allow.

Write your **proposal** in **220 to 260 words**.""",
  outline=O(('Introduction: aim of the proposal.', 'Mở đầu: mục đích đề xuất.'),
            ('Comparing the cities: Darwin hot all year, sunniest June to September; Melbourne cooler, sunniest December to February, grey mid year.', 'So sánh hai thành phố: Darwin nóng quanh năm, nhiều nắng tháng 6 đến 9; Melbourne mát hơn, nắng nhất tháng 12 đến 2, âm u giữa năm.'),
            ('Recommendation: Melbourne in January, or Darwin in July if the trip must be in the middle of the year.', 'Đề xuất: Melbourne vào tháng 1, hoặc Darwin vào tháng 7 nếu phải đi giữa năm.'),
            ('Activities: beaches, outdoor lessons, walking tours; pack for cool evenings.', 'Hoạt động: biển, học ngoài trời, đi bộ tham quan; mang áo ấm buổi tối.')),
  model="""Proposal for the club study trip to Australia

Introduction
This proposal compares the climate of Melbourne and Darwin in order to recommend the best destination and timing for our two-week study trip.

Comparing the two cities
The two cities have very different climates. Darwin is warm all year round, with average temperatures between about 18°C and 30°C, and it is at its sunniest from June to September, when it enjoys around 11 hours of sunshine a day. Melbourne is much cooler, ranging from roughly 6°C to 18°C, and its sunshine pattern is the reverse of Darwin's: it is brightest from December to February, with up to 10 hours a day, but rather grey in the middle of the year.

Recommendation
If our trip takes place during the winter holidays in January, I would recommend Melbourne. At that time it offers long sunny days without extreme heat. If, however, the trip has to be in July, Darwin would be the better choice, as Melbourne would be cold and dull, whereas Darwin would be sunny and pleasantly warm, though not at its hottest.

Possible activities
Good weather would allow us to spend much of our time outdoors. In Melbourne we could combine language classes with walking tours of the city, visits to the beach and trips along the coast. In Darwin, we could visit national parks and outdoor markets. In either case, members should pack a light jacket, since evenings can be cool.""",
  notes=('A proposal looks forward and persuades: the writer makes a conditional recommendation (if the trip is in January..., if it has to be in July...); climate data are interpreted for a practical purpose; about 250 words.', 'Đề xuất hướng tới tương lai và thuyết phục: người viết đưa khuyến nghị có điều kiện (if the trip is in January..., if it has to be in July...); số liệu khí hậu được diễn giải cho mục đích thực tế; khoảng 250 từ.')),
 dict(key='alone', name='Report: Living alone and our community', kind='Report',
  prompt="""A local council is planning services for people who live alone. As a volunteer researcher, you have found historical data on the number of people living alone in the USA (see the chart).

Write a **report** for the council in which you **outline** the main trends shown in the data, **suggest** what problems people living alone may face, and **recommend** services the council could provide.

Write your **report** in **220 to 260 words**.""",
  outline=O(('Introduction: purpose and data.', 'Mở đầu: mục đích và số liệu.'),
            ('Main trends: stable until 1950, then sharp rise, especially among people aged 47 to 64.', 'Xu hướng chính: ổn định đến 1950 rồi tăng mạnh, nhất là nhóm 47 đến 64.'),
            ('Possible problems: loneliness, health emergencies, cost of running a home alone.', 'Vấn đề có thể gặp: cô đơn, sự cố sức khỏe, chi phí sống một mình.'),
            ('Recommendations: community hubs, check-in calls, shared housing schemes, targeted at older residents.', 'Đề xuất: trung tâm cộng đồng, gọi điện hỏi thăm, mô hình nhà ở chung, ưu tiên người lớn tuổi.')),
  model="""Report on people living alone

Introduction
The purpose of this report is to outline long-term trends in the number of people living alone, using data from the USA between 1850 and 2000, and to suggest how the council might respond.

Main trends
For a century, the number of people living alone changed very little, with most age groups remaining between two and three million. After 1950, however, figures rose in every age group. The most dramatic growth was among older adults: by 2000 there were 17 million people aged 55 to 64 living alone and 13 million aged 47 to 54, several times more than in 1850. Although these figures come from another country, similar trends have been reported in many places.

Possible problems
People who live alone can enjoy independence, but they may also face difficulties. Loneliness is perhaps the most serious, as it has been linked to poor mental and physical health. Older people in particular may have no one to help them in an emergency, such as a fall. In addition, running a home on a single income can be expensive.

Recommendations
Firstly, the council could set up community hubs offering affordable meals and social activities, which would give residents a reason to meet others. Secondly, a volunteer telephone service could check regularly on older people living alone. Finally, the council might support home-sharing schemes, in which older homeowners rent a room to students in return for help around the house. These services should mainly target residents over 45, the group most likely to live alone.""",
  notes=('Acknowledges the limitation of foreign data, a sign of a mature report writer; problems and recommendations are clearly linked; a balanced view (independence versus loneliness); about 260 words.', 'Thừa nhận hạn chế của số liệu nước ngoài, dấu hiệu người viết báo cáo chín chắn; vấn đề và đề xuất gắn kết chặt chẽ; nhìn nhận cân bằng (tự do và cô đơn); khoảng 260 từ.')),
 dict(key='health', name='Report: Lessons from four healthcare systems', kind='Report',
  prompt="""You are studying public policy, and your tutor has asked the class to examine survey data on satisfaction with healthcare in four countries (see the graph).

Write a **report** for your tutor in which you **describe** the main patterns in the data, **suggest** possible reasons for the changes in one country, and **recommend** what other countries might learn from the results.

Write your **report** in **220 to 260 words**.""",
  outline=O(('Introduction: purpose, countries and years.', 'Mở đầu: mục đích, các nước và mốc năm.'),
            ('Main patterns: Netherlands stable high, Canada sharp fall then recovery, UK slow rise, US lowest.', 'Xu hướng chính: Hà Lan ổn định ở mức cao, Canada giảm mạnh rồi phục hồi, Anh tăng chậm, Mỹ thấp nhất.'),
            ('Possible reasons for Canada: spending cuts in the 1990s, longer waiting times, later reinvestment.', 'Lý do có thể ở Canada: cắt giảm chi tiêu thập niên 1990, thời gian chờ dài hơn, sau đó tái đầu tư.'),
            ('Recommendations: stable long-term funding, measure satisfaction regularly, learn from the Netherlands.', 'Đề xuất: ngân sách ổn định dài hạn, đo mức hài lòng định kỳ, học hỏi Hà Lan.')),
  model="""Report on satisfaction with healthcare systems

Introduction
This report analyses survey data on public satisfaction with healthcare in Canada, the UK, the Netherlands and the US in 1991, 1998 and 2007, and considers what lessons might be drawn from it.

Main patterns
The Netherlands showed the most consistent results, with just under half of its population satisfied in all three years. In contrast, Canada experienced remarkable volatility: satisfaction fell from 58%, the highest figure recorded, to only 19% in 1998, before recovering to 40%. The UK saw a modest but steady improvement from 23% to 29%, while the US remained by far the lowest, with only around one person in ten satisfied.

Possible reasons for the changes in Canada
It is not possible to identify causes from these figures alone, but one plausible explanation is that public spending on healthcare was reduced during the 1990s, which may have led to longer waiting times and staff shortages. The later recovery could reflect renewed investment once these problems attracted public attention. Further research would be needed to confirm this.

Recommendations
Three lessons seem worth considering. Firstly, sudden changes in funding appear risky, as public confidence can collapse much faster than it can be rebuilt. Secondly, governments should measure satisfaction regularly, so that problems are noticed early. Finally, countries with low satisfaction, such as the US, might study the Dutch system, whose stability suggests that it has found a sustainable balance between cost and quality.""",
  notes=('Careful academic hedging (it is not possible to identify causes, one plausible explanation, further research would be needed) suits a report for a tutor; recommendations are framed as lessons; about 255 words.', 'Rào đón học thuật cẩn thận (không thể xác định nguyên nhân, một cách giải thích hợp lý, cần nghiên cứu thêm) phù hợp báo cáo gửi giảng viên; đề xuất được trình bày như bài học; khoảng 255 từ.')),
 dict(key='estate', name='Proposal: Improving the estate plan', kind='Proposal',
  prompt="""Your local council has published plans to redevelop a housing estate near your home (see the maps) and has invited residents to send in **proposals**.

Your proposal should **briefly describe** the main changes in the plan, **identify** one advantage and one disadvantage of the plan, and **suggest** how the plan could be improved.

Write your **proposal** in **220 to 260 words**.""",
  outline=O(('Introduction: purpose of the proposal.', 'Mở đầu: mục đích đề xuất.'),
            ('Main changes: woodland cut from 6,000 to 250 trees, more smaller houses, new road, lake, tennis courts, flower garden.', 'Thay đổi chính: rừng giảm từ 6.000 còn 250 cây, nhiều nhà nhỏ hơn, đường mới, hồ, sân tennis, vườn hoa.'),
            ('Advantage: more affordable homes and leisure facilities. Disadvantage: loss of almost all trees and wildlife habitat.', 'Ưu điểm: nhiều nhà vừa túi tiền hơn và tiện ích giải trí. Nhược điểm: mất gần hết cây xanh và môi trường sống của động vật.'),
            ('Suggestions: keep a wider belt of woodland, plant trees in the parkland, add a children\'s play area and cycle path.', 'Gợi ý: giữ dải rừng rộng hơn, trồng cây trong công viên, thêm khu vui chơi trẻ em và đường xe đạp.')),
  model="""Proposal for improving the housing estate plan

Introduction
This proposal responds to the council's plan to redevelop the housing estate. It summarises the main changes, considers their strengths and weaknesses, and suggests some improvements.

The main changes
At present, the estate consists of a small number of large four-bedroom houses set among woodland of around 6,000 trees. Under the plan, all but 250 of these trees would be removed. The existing houses would be replaced by a greater number of smaller homes arranged around a flower garden, and a new road, a lake, tennis courts and an area of parkland would be added.

An advantage and a disadvantage
The plan has one clear benefit: it would provide many more homes of different sizes, which young families and older people on lower incomes could afford. The new leisure facilities would also give residents somewhere to meet and exercise. However, the loss of almost the entire woodland is a serious drawback. The trees provide shade, absorb pollution and support a wide range of wildlife, and once they have been cut down they cannot quickly be replaced.

Suggestions for improvement
I would propose three changes. Firstly, a wider belt of existing woodland should be kept, for example along the eastern and western edges as well as the north. Secondly, new trees should be planted throughout the parkland. Finally, the plan would benefit from a children's play area and a cycle path linking the estate to the main road, which would make it more attractive to families while reducing car use.""",
  notes=('Covers all three content points in clearly headed sections; the evaluation is balanced and specific; suggestions are concrete and justified, which is what makes a proposal persuasive; about 260 words.', 'Đủ ba ý yêu cầu trong các mục có tiêu đề rõ; đánh giá cân bằng và cụ thể; gợi ý rõ ràng có lý do, điều làm đề xuất thuyết phục; khoảng 260 từ.')),
]

def wc_note(note, model):
    n = round(len(model.split()) / 5) * 5
    return {'en': re.sub(r'about \d+ words', f'about {n} words', note[0]), 'vi': re.sub(r'khoảng \d+ từ', f'khoảng {n} từ', note[1])}

def build():
    man_p = os.path.join(ROOT, 'content', 'manifest.json'); man = json.load(open(man_p, encoding='utf-8'))
    man['tests'] = [m for m in man['tests'] if m.get('collection') != COL]
    entries = []
    for i, it in enumerate(IELTS, 1):
        tid = f'ielts-chart6-2612-{i:02d}'
        task = {'title': 'Writing Task 1', 'minWords': 150, 'minutes': 20, 'prompt': it['prompt'] + T1_TAIL, 'charts': CH[it['key']],
                'outline': it['outline'], 'modelBand': 'Band 8.0', 'model': it['model'], 'notes': wc_note(it['notes'], it['model'])}
        title = f'{LABEL} · Task 1 · {it["name"]}'
        json.dump({'id': tid, 'exam': 'ielts', 'title': title, 'writing': {'minutes': 20, 'tasks': [task]}}, open(os.path.join(ROOT, 'content', 'tests', tid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        entries.append({'id': tid, 'exam': 'ielts', 'kind': 'writing', 'title': title, 'level': LABEL, 'stage': 2, 'file': f'tests/{tid}.json', 'added': ADDED, 'status': 'new', 'source': 'claude',
                        'collection': COL, 'collectionLabel': LABEL, 'task': 1, 'vis': it['vis']})
        print(tid, len(it['model'].split()))
    for i, it in enumerate(CAM, 1):
        tid = f'cam-chart6-2612-{i:02d}'
        task = {'title': f'Part 2 · {it["kind"]}', 'minWords': 220, 'minutes': 45, 'prompt': it['prompt'], 'charts': CH[it['key']],
                'outline': it['outline'], 'modelBand': 'C1 Advanced · Grade A', 'model': it['model'], 'notes': wc_note(it['notes'], it['model'])}
        title = f'{LABEL} · {it["name"]}'
        json.dump({'id': tid, 'exam': 'cambridge', 'title': title, 'writing': {'minutes': 45, 'tasks': [task]}}, open(os.path.join(ROOT, 'content', 'tests', tid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        entries.append({'id': tid, 'exam': 'cambridge', 'kind': 'writing', 'title': title, 'level': LABEL, 'stage': 3, 'file': f'tests/{tid}.json', 'added': ADDED, 'status': 'new', 'source': 'claude',
                        'collection': COL, 'collectionLabel': LABEL, 'task': 2, 'vis': it['key'] == 'estate' and 'map' or next(x['vis'] for x in IELTS if x['key'] == it['key'])})
        print(tid, len(it['model'].split()))
    man['tests'] += entries
    json.dump(man, open(man_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    build()
