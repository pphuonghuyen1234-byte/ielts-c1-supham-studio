"""Bộ đề dự đoán IELTS Writing Quý 1/2027: 16 Task 1 + 4 Task 2.
Đề bài lấy theo bộ dự đoán người dùng cung cấp; số liệu đọc lại từ biểu đồ và vẽ lại bằng bộ vẽ của web;
bài mẫu, dàn ý và nhận xét do Claude tự viết (không chép bài mẫu hay hình có bản quyền)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from forecast_svgs import SMOKERY, ZOO, DAM
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T1_TAIL = '\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.'
T2_TAIL = '\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words.'
MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

def O(*pairs): return [{'en': e, 'vi': v} for e, v in pairs]

T1 = []
T1.append(dict(slug='pineapple', vis='process', name='Pineapples & pineapple products',
 prompt='The diagram below shows the process of growing and preparing pineapples and pineapple products.',
 charts=[{'type': 'flow', 'title': 'Growing and preparing pineapples',
  'steps': [{'t': 'Crowns planted 26 cm apart', 'note': 'temperature 23–30°C'}, {'t': 'Plants grow for 7 months'}, {'t': 'Sprayed with ethylene'},
            {'t': 'Grow for a further 5 months', 'note': 'fruit about 30 cm tall, 2 kg'}, {'t': 'Harvested, washed and sorted by size'}],
  'branches': [{'title': 'Small fruit', 'steps': ['Crown cut off', 'Skin peeled', 'Extractor', 'Juice']},
               {'title': 'Medium fruit', 'steps': ['Crown cut off', 'Skin peeled', 'Sliced / cut into pieces', 'Canned']},
               {'title': 'Large fruit', 'steps': ['Coated in wax', 'Packed in crates', 'Exported by ship']}]}],
 outline=O(('Introduction: paraphrase — how pineapples are grown and turned into three products.', 'Mở bài: diễn đạt lại — cách trồng dứa và chế biến thành ba sản phẩm.'),
           ('Overview: two phases (12-month cultivation, then processing); fruit is sorted by size into three lines.', 'Tổng quan: hai giai đoạn (trồng 12 tháng rồi chế biến); quả được phân loại theo kích cỡ thành ba dây chuyền.'),
           ('Body 1: cultivation — 26 cm spacing, 23–30°C, 7 months, ethylene, 5 more months, 30 cm / 2 kg.', 'Thân bài 1: giai đoạn trồng — cách nhau 26 cm, 23–30°C, 7 tháng, phun ethylene, thêm 5 tháng, cao 30 cm / nặng 2 kg.'),
           ('Body 2: processing — small → juice, medium → canned, large → waxed, crated, exported. Use the passive voice and sequencers.', 'Thân bài 2: chế biến — nhỏ → nước ép, vừa → đóng hộp, lớn → phủ sáp, đóng thùng, xuất khẩu. Dùng câu bị động và từ nối trình tự.')),
 model="""The diagram illustrates how pineapples are grown and then turned into three different products: juice, canned fruit and fresh fruit for export.

Overall, the process has two broad phases: a year-long period of cultivation in the field, followed by a processing stage in which the fruit is sorted by size and sent down one of three separate production lines.

To begin with, pineapple crowns are planted in rows 26 centimetres apart and left to grow in temperatures of between 23 and 30°C. After seven months, the young plants are sprayed with ethylene, which triggers flowering and fruit formation. They then need a further five months to mature, by which time each pineapple stands around 30 centimetres tall and weighs roughly 2 kilograms.

Once harvested, the fruit is washed and graded according to size. The smallest pineapples have their crowns cut off and their skins removed before being fed into an extractor to make juice. Medium-sized fruit undergoes the same initial preparation but is then sliced and cut into pieces to be canned. The largest pineapples, by contrast, receive minimal processing: they are simply coated in wax, packed into crates and shipped overseas.""",
 notes=('Clear two-phase overview; every stage and figure from the diagram is included; consistent passive voice (*are planted, is washed, are fed*); varied sequencers (*to begin with, once harvested, by contrast*); about 200 words.', 'Tổng quan rõ hai giai đoạn; đủ mọi bước và số liệu trong sơ đồ; dùng bị động nhất quán (*are planted, is washed, are fed*); từ nối trình tự đa dạng (*to begin with, once harvested, by contrast*); khoảng 200 từ.')))

T1.append(dict(slug='trains', vis='line', name='Train passengers & punctuality 2000–2009',
 prompt='The first graph shows the number of train passengers from 2000 to 2009; the second compares the percentage of trains running on time with the target in the same period.',
 charts=[{'type': 'line', 'title': 'Number of train passengers, 2000–2009', 'unit': 'billion passengers', 'min': 0, 'max': 60, 'ticks': 6,
          'labels': [str(y) for y in range(2000, 2010)], 'series': [{'name': 'Passengers', 'values': [37, 40, 43, 37, 42, 48, 45, 42, 40, 44]}]},
         {'type': 'line', 'title': 'Percentage of trains running on time compared with the target', 'unit': '%', 'min': 89, 'max': 98, 'ticks': 9,
          'labels': [str(y) for y in range(2000, 2010)],
          'series': [{'name': 'Trains on time', 'values': [92, 93.6, 95.1, 95.8, 96.1, 94, 92, 93, 97, 97], 'color': '#102B50'},
                     {'name': 'Target (95%)', 'values': [95] * 10, 'dashed': True, 'color': '#C9A13B'}]}],
 outline=O(('Introduction: paraphrase both graphs (passengers in billions; punctuality vs a 95% target).', 'Mở bài: diễn đạt lại cả hai biểu đồ (hành khách tính bằng tỷ; tỷ lệ đúng giờ so với mục tiêu 95%).'),
           ('Overview: passengers fluctuated but ended higher; punctuality was volatile, missed the target in several years, ended well above it.', 'Tổng quan: số hành khách dao động nhưng cuối kỳ cao hơn; tỷ lệ đúng giờ biến động mạnh, nhiều năm dưới mục tiêu, cuối kỳ vượt rõ.'),
           ('Body 1: passengers — 37bn (2000) → 43bn (2002) → 37bn (2003) → peak ~48bn (2005) → 40bn (2008) → 44bn (2009).', 'Thân bài 1: hành khách — 37 tỷ (2000) → 43 tỷ (2002) → 37 tỷ (2003) → đỉnh ~48 tỷ (2005) → 40 tỷ (2008) → 44 tỷ (2009).'),
           ('Body 2: punctuality — 92% → above 95% from 2002 to 2004 → low of 92% (2006) → 97% in 2008–2009; compare with the target.', 'Thân bài 2: đúng giờ — 92% → trên 95% từ 2002 đến 2004 → đáy 92% (2006) → 97% năm 2008–2009; so sánh với mục tiêu.')),
 model="""The two line graphs show how many people travelled by train in a particular country between 2000 and 2009, and what percentage of trains ran on time over the same period compared with a target of 95%.

Overall, passenger numbers fluctuated within a fairly narrow range but ended the decade higher than they began. Punctuality was far more volatile, falling short of the target in several years before finishing comfortably above it.

In 2000, about 37 billion journeys were made by rail. This figure rose to roughly 43 billion in 2002, dipped back to around 37 billion the following year and then climbed to a peak of nearly 48 billion in 2005. Numbers eased to about 40 billion by 2008 before recovering to approximately 44 billion in 2009.

As for punctuality, only 92% of trains ran on time in 2000, well short of the 95% standard. Performance improved steadily, reaching the target in 2002 and peaking at just over 96% in 2004. However, it then deteriorated sharply to a low of 92% in 2006. A strong recovery followed, and in both 2008 and 2009 some 97% of trains arrived on time, two percentage points above the target.""",
 notes=('Separate paragraphs for each graph; overview compares the two trends; accurate approximations (*roughly, nearly, just over*); precise reference to the target line; about 210 words.', 'Mỗi biểu đồ một đoạn; tổng quan so sánh hai xu hướng; ước lượng chính xác (*roughly, nearly, just over*); so sánh rõ với đường mục tiêu; khoảng 210 từ.')))

T1.append(dict(slug='bananas', vis='line', name='Price of bananas in four countries 1994–2004',
 prompt='The graph below gives information about the price of bananas in four countries between 1994 and 2004.',
 charts=[{'type': 'line', 'title': 'Price of bananas, 1994–2004', 'unit': 'US$ per kg', 'min': 0, 'max': 3, 'ticks': 6,
          'labels': [str(y) for y in range(1994, 2005)],
          'series': [{'name': 'Japan', 'values': [1.90, 2.90, 2.02, 1.90, 2.02, 2.20, 2.07, 1.62, 2.07, 2.14, 2.50], 'color': '#3A8F5C'},
                     {'name': 'France', 'values': [1.67, 1.67, 1.67, 1.67, 1.57, 1.75, 1.30, 1.75, 1.67, 1.00, 1.55], 'color': '#E0A03A'},
                     {'name': 'Germany', 'values': [1.38, 1.29, 1.52, 1.46, 1.33, 1.52, 1.24, 1.38, 1.20, 1.20, 1.20], 'color': '#D2555A'},
                     {'name': 'USA', 'values': [0.88, 1.17, 1.17, 1.07, 1.17, 1.10, 1.10, 1.10, 1.10, 1.10, 1.10], 'color': '#8A97A8'}]}],
 outline=O(('Introduction: price per kilogram in Japan, France, Germany and the USA, 1994–2004.', 'Mở bài: giá chuối mỗi kg ở Nhật, Pháp, Đức và Mỹ, 1994–2004.'),
           ('Overview: Japan highest almost throughout, USA usually lowest; USA and Germany stable, Japan and France erratic.', 'Tổng quan: Nhật gần như luôn cao nhất, Mỹ thường thấp nhất; Mỹ và Đức ổn định, Nhật và Pháp biến động.'),
           ('Body 1: Japan — $1.90 → spike $2.90 (1995) → $1.90–2.20 → $1.60 (2001) → $2.50.', 'Thân bài 1: Nhật — 1,90$ → vọt lên 2,90$ (1995) → 1,90–2,20$ → 1,60$ (2001) → 2,50$.'),
           ('Body 2: France (stable then volatile; above Japan in 2001; $1.00 in 2003), Germany ($1.20–1.50), USA (~$1.10).', 'Thân bài 2: Pháp (ổn định rồi biến động; vượt Nhật năm 2001; 1,00$ năm 2003), Đức (1,20–1,50$), Mỹ (~1,10$).')),
 model="""The line graph compares the price of a kilogram of bananas in Japan, France, Germany and the USA from 1994 to 2004.

Overall, bananas were most expensive in Japan for almost the entire period, while the USA was generally the cheapest market. Prices in the USA and Germany changed relatively little, whereas those in Japan and France were considerably more erratic.

Japan started at about $1.90 per kilogram and saw a dramatic spike to $2.90 in 1995, the highest price recorded on the graph. The figure then fell back to around $2.00 and hovered between $1.90 and $2.20 until 2000, before dropping to roughly $1.60 in 2001. After this, it rose steadily to finish at $2.50.

In France, prices remained flat at around $1.65 until 1997 and then fluctuated markedly: they fell to $1.30 in 2000, briefly overtook Japan at $1.75 in 2001 and slumped to a low of $1.00 in 2003, before recovering to about $1.55. German prices moved between $1.20 and $1.50, ending at $1.20, slightly below where they began. In the USA, the price rose from just under $0.90 to about $1.15 in 1995 and stayed at around $1.10 for the rest of the decade, which meant that France was briefly the cheapest of the four in 2003.""",
 notes=('Overview identifies both the ranking and the stability of each line; countries grouped logically; exceptions noted (France above Japan in 2001, cheapest in 2003); about 230 words.', 'Tổng quan nêu cả thứ hạng lẫn độ ổn định của từng đường; nhóm các nước hợp lý; nêu ngoại lệ (Pháp vượt Nhật năm 2001, rẻ nhất năm 2003); khoảng 230 từ.')))

T1.append(dict(slug='women-managers', vis='table', name='Women in the workforce & management',
 prompt='The table below gives information on the percentage of women in the workforce and the proportion of female managers across five countries.',
 charts=[{'type': 'table', 'title': 'Women in the workforce and in management (%)', 'columns': ['Country', 'Women as % of workforce', 'Women as % of managers'],
          'rows': [['Australia', 42, 43], ['Egypt', 20, 12], ['Sri Lanka', 41, 9], ['Japan', 48, 17], ['United States', 46, 43]]}],
 outline=O(('Introduction: compare women’s share of all jobs with their share of management in five countries.', 'Mở bài: so sánh tỷ lệ nữ trong lực lượng lao động với tỷ lệ nữ quản lý ở năm nước.'),
           ('Overview: women under-represented in management everywhere except Australia; tiny gap in Australia and the US, huge gap in Sri Lanka and Japan.', 'Tổng quan: nữ quản lý thấp hơn ở mọi nước trừ Úc; chênh lệch rất nhỏ ở Úc và Mỹ, rất lớn ở Sri Lanka và Nhật.'),
           ('Body 1: workforce figures — Japan 48%, US 46%, Australia 42%, Sri Lanka 41%, Egypt 20%.', 'Thân bài 1: tỷ lệ trong lực lượng lao động — Nhật 48%, Mỹ 46%, Úc 42%, Sri Lanka 41%, Ai Cập 20%.'),
           ('Body 2: management — Australia 43% and US 43% vs Japan 17%, Sri Lanka 9%, Egypt 12%; stress the gaps.', 'Thân bài 2: quản lý — Úc 43% và Mỹ 43% so với Nhật 17%, Sri Lanka 9%, Ai Cập 12%; nhấn mạnh độ chênh.')),
 model="""The table compares the proportion of women in the workforce with the proportion of managers who are women in Australia, Egypt, Sri Lanka, Japan and the United States.

Overall, in every country except Australia, women held a smaller share of management positions than of jobs in general. The gap was negligible in Australia and the US but very wide in Sri Lanka and Japan, while Egypt had the lowest female participation in the workforce.

Japan had the highest share of women in its workforce, at 48%, followed by the US (46%), Australia (42%) and Sri Lanka (41%). Egypt lagged far behind, with women making up only a fifth of all workers.

The picture for management was very different. In Australia, women accounted for 43% of managers, actually one point more than their share of the workforce, and the US figure was the same at 43%. By contrast, only 17% of managers in Japan were women, despite women making up nearly half of its workforce. The disparity was even more striking in Sri Lanka, where women held just 9% of managerial roles compared with 41% of all jobs. In Egypt, the proportion fell from 20% of the workforce to 12% of managers.""",
 notes=('The key comparison (workforce vs management) drives the overview; figures are grouped rather than listed row by row; precise contrastive language (*by contrast, despite, even more striking*); about 210 words.', 'So sánh cốt lõi (lao động và quản lý) dẫn dắt phần tổng quan; số liệu được nhóm thay vì liệt kê từng dòng; ngôn ngữ đối chiếu chính xác (*by contrast, despite, even more striking*); khoảng 210 từ.')))

T1.append(dict(slug='smokery', vis='diagram', name='Structure of a home smokery',
 prompt='The diagram below describes the structure of a home smokery and how it works.',
 charts=[{'type': 'svg', 'title': 'A home smokery', 'svg': SMOKERY, 'footnote': 'Vẽ lại theo đề: 3 ngăn dưới mặt đất (gió vào · đốt củi · dẫn khói) và hộp hun khói phía trên.'}],
 outline=O(('Introduction: paraphrase — design and operation of a home smokery.', 'Mở bài: diễn đạt lại — cấu tạo và cách vận hành lò hun khói tại nhà.'),
           ('Overview: an underground section of three linked chambers that produces smoke, plus an above-ground box where food is smoked.', 'Tổng quan: phần dưới đất gồm ba ngăn nối nhau tạo khói và hộp trên mặt đất để hun thực phẩm.'),
           ('Body 1: structure — air chamber with lid, fire chamber with lid and logs, smoke chamber under the box, connecting pipe, box with rail.', 'Thân bài 1: cấu tạo — ngăn gió có nắp, ngăn đốt có nắp và củi, ngăn khói dưới hộp, ống nối, hộp có thanh treo.'),
           ('Body 2: operation — open lid → air flows in → logs burn → smoke through pipe → rises into box → fish and meat smoked.', 'Thân bài 2: vận hành — mở nắp → không khí vào → củi cháy → khói qua ống → bốc lên hộp → cá và thịt được hun.')),
 model="""The diagram shows how a home smokery is built and how it is used to smoke food.

Overall, the smokery consists of an underground section, made up of three linked chambers in which smoke is produced and channelled, and an above-ground box where the food is hung and smoked.

Below ground level, the first chamber is an air inlet covered by a hinged lid, while the second, also fitted with a lid, contains logs that serve as fuel. The third chamber lies directly beneath the smoking box and is connected to the fire chamber by an angled pipe. Above ground sits a tall box with a rail near the top, from which items such as fish and joints of meat are suspended.

To operate the smokery, the lid of the first chamber is raised so that fresh air can flow down and along the bottom of the structure into the fire chamber, supplying the oxygen needed for the logs to burn. As the wood burns, it produces smoke, which travels up through the pipe and into the third chamber. From there, the smoke rises into the box above, where it surrounds the hanging food and gradually flavours and preserves it.""",
 notes=('Describes structure first, then operation — the clearest order for a diagram that shows both; accurate location language (*below ground level, directly beneath, above ground*); about 205 words.', 'Tả cấu tạo trước rồi đến cách vận hành — trình tự rõ nhất cho sơ đồ thể hiện cả hai; từ chỉ vị trí chính xác (*below ground level, directly beneath, above ground*); khoảng 205 từ.')))

T1.append(dict(slug='medical-care', vis='table', name='Medical care in three European countries',
 prompt='The table shows information about medical care in three different European countries between 1980 and 2000.',
 charts=[{'type': 'table', 'title': 'Medical care in Austria, France and Sweden', 'groupFirst': True, 'columns': ['Indicator', 'Country', '1980', '1990', '2000'],
          'rows': [['Physicians (per 1,000 people)', 'Austria', 0.8, 0.9, 1.0], ['Physicians (per 1,000 people)', 'France', 2.4, 2.2, 1.3], ['Physicians (per 1,000 people)', 'Sweden', 3.6, 3.0, 3.8],
                   ['Hospital beds (per 1,000 people)', 'Austria', 1.4, 3.1, 3.7], ['Hospital beds (per 1,000 people)', 'France', 0.2, 0.8, 1.6], ['Hospital beds (per 1,000 people)', 'Sweden', 6.4, 6.4, 6.9],
                   ['Average stay in hospital (days)', 'Austria', 18, 6, 18], ['Average stay in hospital (days)', 'France', 9, 7, 5], ['Average stay in hospital (days)', 'Sweden', 23, 18, 21]]}],
 outline=O(('Introduction: three indicators (doctors, beds, length of stay) in Austria, France and Sweden in 1980, 1990 and 2000.', 'Mở bài: ba chỉ số (bác sĩ, giường bệnh, số ngày nằm viện) ở Áo, Pháp, Thụy Điển năm 1980, 1990, 2000.'),
           ('Overview: Sweden highest on every measure; beds rose everywhere; France the only country where doctors and stays both fell.', 'Tổng quan: Thụy Điển cao nhất ở mọi chỉ số; giường bệnh tăng ở cả ba nước; Pháp là nước duy nhất giảm cả bác sĩ lẫn ngày nằm viện.'),
           ('Body 1: doctors and beds — Sweden 3.6→3.8 and 6.4→6.9; Austria 0.8→1.0 and 1.4→3.7; France 2.4→1.3 and 0.2→1.6.', 'Thân bài 1: bác sĩ và giường — Thụy Điển 3,6→3,8 và 6,4→6,9; Áo 0,8→1,0 và 1,4→3,7; Pháp 2,4→1,3 và 0,2→1,6.'),
           ('Body 2: hospital stays — France 9→5; Sweden 23→18→21; Austria 18→6→18.', 'Thân bài 2: ngày nằm viện — Pháp 9→5; Thụy Điển 23→18→21; Áo 18→6→18.')),
 model="""The table presents three indicators of healthcare provision — the number of doctors and hospital beds per 1,000 people, and the average length of a hospital stay in days — in Austria, France and Sweden in 1980, 1990 and 2000.

Overall, Sweden had the best-resourced system on every measure, with the most doctors and beds and the longest hospital stays. Bed numbers rose in all three countries, while France stood out as the only nation where both the number of doctors and the length of stays fell consistently.

Sweden had 3.6 doctors per 1,000 people in 1980, and despite a dip to 3.0 in 1990, this rose to 3.8 by 2000. Austria's figure increased slightly from 0.8 to 1.0, whereas France's almost halved, from 2.4 to 1.3. In terms of hospital beds, Sweden remained far ahead, with between 6.4 and 6.9 per 1,000 people. Austria's provision more than doubled from 1.4 to 3.7, and France's rose eightfold, from 0.2 to 1.6.

Turning to hospital stays, French patients spent progressively less time in hospital, with the average falling from 9 days to 5. Swedish stays were the longest, dipping from 23 days to 18 before rising to 21. Austria's pattern was the most unusual: its average fell sharply from 18 days to 6 in 1990, then returned to 18 in 2000.""",
 notes=('Handles a dense table by combining two related indicators in one paragraph; proportional language (*almost halved, more than doubled, rose eightfold*); every country covered for every indicator; about 235 words.', 'Xử lý bảng nhiều số bằng cách gộp hai chỉ số liên quan vào một đoạn; dùng ngôn ngữ tỷ lệ (*almost halved, more than doubled, rose eightfold*); đủ mọi nước cho mọi chỉ số; khoảng 235 từ.')))

T1.append(dict(slug='brisbane-canberra', vis='line', name='Temperature & rainfall in two Australian cities',
 prompt='The graph and chart below give information on the average daily maximum and minimum temperature in degrees Celsius and the average number of days with rainfall each month for two Australian cities.',
 charts=[{'type': 'line', 'title': 'Average daily temperatures in Brisbane and Canberra', 'unit': '°C', 'min': 0, 'max': 35, 'ticks': 7, 'labels': MONTHS,
          'series': [{'name': 'Brisbane – maximum', 'values': [28, 30, 24, 19.5, 22, 19.5, 19.3, 21, 23, 27, 28, 29], 'color': '#E0A03A'},
                     {'name': 'Canberra – maximum', 'values': [27, 27, 24, 18.5, 15, 11.3, 10.3, 13, 15.6, 20, 24, 27], 'color': '#D2555A'},
                     {'name': 'Brisbane – minimum', 'values': [21.4, 20, 18.7, 16.2, 12.4, 10.4, 9.9, 9.9, 14, 16.8, 18.7, 20], 'color': '#3D6FD1'},
                     {'name': 'Canberra – minimum', 'values': [12.3, 12.3, 11, 7.6, 3.2, 1.2, 1.2, 2.3, 3.6, 6.3, 9.1, 12.3], 'color': '#159C9A'}]},
         {'type': 'bar', 'title': 'Average number of days with rainfall', 'unit': 'days', 'min': 0, 'max': 16, 'ticks': 8, 'labels': MONTHS,
          'series': [{'name': 'Brisbane', 'values': [13, 14, 14, 12, 10, 7, 7, 7, 7, 8, 10, 12], 'color': '#A9C8E8'},
                     {'name': 'Canberra', 'values': [7, 7, 8, 7, 7, 10, 10, 10, 8, 10, 7, 7], 'color': '#3D6FD1'}]}],
 outline=O(('Introduction: monthly maximum/minimum temperatures and rainy days in Brisbane and Canberra.', 'Mở bài: nhiệt độ cao nhất/thấp nhất theo tháng và số ngày mưa ở Brisbane và Canberra.'),
           ('Overview: Brisbane warmer all year (especially in winter); both coolest in June–July; Brisbane wetter in summer, Canberra in winter.', 'Tổng quan: Brisbane ấm hơn quanh năm (nhất là mùa đông); cả hai lạnh nhất tháng 6–7; Brisbane mưa nhiều mùa hè, Canberra mùa đông.'),
           ('Body 1: temperatures — Brisbane max 30°C (Feb) to ~19–22°C (Apr–Jul); Canberra max ~10°C in July; minima: Brisbane ≥ 10°C, Canberra down to 1°C.', 'Thân bài 1: nhiệt độ — Brisbane cao nhất 30°C (th.2) xuống ~19–22°C (th.4–7); Canberra cao nhất chỉ ~10°C tháng 7; thấp nhất: Brisbane ≥ 10°C, Canberra xuống 1°C.'),
           ('Body 2: rainfall — Brisbane 12–14 days Dec–Apr vs Canberra 7–8; reversed Jun–Oct (Canberra ~10, Brisbane 7–8).', 'Thân bài 2: lượng mưa — Brisbane 12–14 ngày từ th.12 đến th.4 so với Canberra 7–8; đảo ngược từ th.6 đến th.10 (Canberra ~10, Brisbane 7–8).')),
 model="""The line graph shows the average daily maximum and minimum temperatures in Brisbane and Canberra for each month of the year, while the bar chart compares the average number of days with rain in each city.

Overall, Brisbane is warmer than Canberra all year round, especially in winter, although both cities are hottest at the beginning and end of the year and coolest in June and July. Brisbane is wetter in the summer months, whereas Canberra has more rainy days in winter and early spring.

Brisbane's maximum temperatures peak at about 30°C in February and hover between roughly 19 and 22°C from April to July, before climbing back to 29°C in December. Canberra's maxima are similar in summer, at around 27°C, but drop much further, to only about 10°C in July. The contrast is even clearer at night: Brisbane's minimum never falls much below 10°C, whereas Canberra's drops from around 12°C in summer to just 1°C in June and July.

Turning to rainfall, Brisbane has 12 to 14 rainy days a month from December to April, compared with only seven or eight in Canberra. This pattern reverses from June to October, when Canberra records about ten wet days in most months, while Brisbane has only seven or eight.""",
 notes=('Two different visuals integrated in one overview; seasonal grouping instead of month-by-month listing; present simple used correctly for general climate facts; about 220 words.', 'Kết hợp hai loại biểu đồ trong một đoạn tổng quan; nhóm theo mùa thay vì liệt kê từng tháng; dùng thì hiện tại đơn đúng cho số liệu khí hậu chung; khoảng 220 từ.')))

T1.append(dict(slug='zoo-map', vis='map', name='Changes to a zoo in Australia (1960 – now)',
 prompt='The maps below show the changes that have taken place at a zoo in Australia between 1960 and now.',
 charts=[{'type': 'svg', 'title': 'A zoo in Australia: 1960 and now', 'svg': ZOO, 'footnote': 'Bản đồ vẽ lại theo đề; phía trên mỗi bản đồ là hướng Bắc.'}],
 outline=O(('Introduction: paraphrase — changes to the zoo from 1960 to the present.', 'Mở bài: diễn đạt lại — những thay đổi của vườn thú từ 1960 đến nay.'),
           ('Overview: zoo modernised (two entrances, ferry, cable car); some exhibits removed or moved; Australian animals and picnic area unchanged.', 'Tổng quan: vườn thú được hiện đại hóa (hai cổng, phà, cáp treo); một số khu bị bỏ hoặc dời; khu thú Úc và khu dã ngoại giữ nguyên.'),
           ('Body 1: 1960 — single path from the south; harbour NE; African & Australian animals W; chimpanzees, birds, seal show; small gift shop; picnic area E.', 'Thân bài 1: năm 1960 — một lối đi từ phía nam; bến cảng phía đông bắc; thú châu Phi và thú Úc phía tây; tinh tinh, chim, show hải cẩu; cửa hàng quà nhỏ; khu dã ngoại phía đông.'),
           ('Body 2: now — harbour NW, ferry + north entrance, south entrance, African animals to centre, wild animals area, birds & chimps gone, bigger gift shop, cable car.', 'Thân bài 2: hiện nay — bến cảng tây bắc, phà + cổng phía bắc, cổng phía nam, thú châu Phi dời vào giữa, khu thú hoang dã, bỏ chim và tinh tinh, cửa hàng quà lớn hơn, cáp treo.')),
 model="""The two maps show how the layout of a zoo in Australia has changed between 1960 and the present day.

Overall, the zoo has been significantly modernised, with two entrances, a ferry link and a cable car added, while some animal exhibits have been removed or relocated. Several features, such as the Australian animals area and the picnic area, have remained largely unchanged.

In 1960, a single winding path ran from the southern edge of the zoo north towards the harbour, which was located in the north-east corner. The west of the site contained enclosures for African animals and Australian animals, while the centre and north-east were occupied by a chimpanzee enclosure, a bird area and a seal show. A small gift shop stood near the southern boundary, and a picnic area covered the eastern side.

Today, the harbour is in the north-west, and a ferry arrives on the northern side next to a new entrance. A second entrance has been built on the southern edge where the path begins. The African animals have been moved to the centre, next to the seal show, and their old enclosure has become a wild animals area. The birds and chimpanzees have gone, the gift shop has been replaced by a larger building, and a cable car now runs from near the northern entrance across the zoo towards the south-east.""",
 notes=('Past simple for 1960 and present perfect / present simple for today; compass directions used throughout; overview captures the overall trend (modernisation) rather than single details; about 235 words.', 'Dùng quá khứ đơn cho năm 1960 và hiện tại hoàn thành / hiện tại đơn cho hiện nay; dùng phương hướng nhất quán; tổng quan nêu xu hướng chung (hiện đại hóa) thay vì chi tiết lẻ; khoảng 235 từ.')))

T1.append(dict(slug='library-survey', vis='pie', name='University library survey (pie charts)',
 prompt='The charts below show the results of a survey conducted by a university library to find out the opinions of full-time and part-time students about its services.',
 charts=[{'type': 'pie', 'title': 'How happy are you with the IT support offered?', 'pies': [{'title': 'Full-time students', 'slices': [['Not at all', 15], ['Quite happy', 31], ['Very happy', 54]]}, {'title': 'Part-time students', 'slices': [['Not at all', 45], ['Quite happy', 35], ['Very happy', 20]]}]},
         {'type': 'pie', 'title': 'How happy are you with the current opening hours?', 'pies': [{'title': 'Full-time students', 'slices': [['Not at all', 1], ['Quite happy', 12], ['Very happy', 87]]}, {'title': 'Part-time students', 'slices': [['Not at all', 5], ['Quite happy', 23], ['Very happy', 72]]}]}],
 outline=O(('Introduction: satisfaction of full-time and part-time students with IT support and opening hours.', 'Mở bài: mức hài lòng của sinh viên toàn thời gian và bán thời gian với hỗ trợ CNTT và giờ mở cửa.'),
           ('Overview: full-time students more satisfied with both; opening hours rated far better than IT support; part-time students unhappy with IT.', 'Tổng quan: sinh viên toàn thời gian hài lòng hơn ở cả hai dịch vụ; giờ mở cửa được đánh giá tốt hơn nhiều; sinh viên bán thời gian không hài lòng với CNTT.'),
           ('Body 1: IT support — FT 54/31/15 vs PT 20/35/45 (almost reversed).', 'Thân bài 1: hỗ trợ CNTT — toàn thời gian 54/31/15 so với bán thời gian 20/35/45 (gần như ngược lại).'),
           ('Body 2: opening hours — FT 87/12/1 vs PT 72/23/5.', 'Thân bài 2: giờ mở cửa — toàn thời gian 87/12/1 so với bán thời gian 72/23/5.')),
 model="""The pie charts show how satisfied full-time and part-time students were with two services offered by a university library: IT support and opening hours.

Overall, full-time students were more satisfied than part-time students with both services. Opening hours received far more positive ratings than IT support from both groups, and IT support was a particular source of dissatisfaction for part-time students.

Regarding IT support, more than half of full-time students (54%) said they were very happy, and a further 31% were quite happy, leaving only 15% who were not happy at all. Among part-time students, however, the situation was almost reversed: the largest group, 45%, were not at all happy, 35% were quite happy and just one in five were very happy.

Opening hours were much more popular. An overwhelming 87% of full-time students were very happy with them and 12% were quite happy, meaning that only 1% were dissatisfied. Part-time students were also largely positive, with 72% very happy and 23% quite happy, although the proportion who were not happy at all was slightly higher, at 5%.""",
 notes=('Compares the two groups within each service, which is the most meaningful comparison; varied ways of expressing proportions (*more than half, one in five, an overwhelming 87%*); about 195 words.', 'So sánh hai nhóm trong từng dịch vụ — cách so sánh có ý nghĩa nhất; diễn đạt tỷ lệ đa dạng (*more than half, one in five, an overwhelming 87%*); khoảng 195 từ.')))

T1.append(dict(slug='solar-water', vis='process', name='Drinking water made with solar power',
 prompt='The process below shows how drinking water is made using solar power.',
 charts=[{'type': 'flow', 'title': 'How drinking water is produced',
  'steps': [{'t': 'Sunlight reaches the solar panel'}, {'t': 'Converter', 'note': 'produces electricity'}, {'t': 'Electricity powers a pump', 'note': 'pump sits in an underground well'},
            {'t': 'Water pumped up a pipe into a water tank', 'note': 'tank stands on a wooden platform'}, {'t': 'Water passes through a filter inside the tank'},
            {'t': 'Drinking water flows out through a tap', 'note': 'into a moveable container'}]}],
 outline=O(('Introduction: paraphrase — producing drinking water with a solar-powered system.', 'Mở bài: diễn đạt lại — tạo nước uống bằng hệ thống dùng năng lượng mặt trời.'),
           ('Overview: linear process in four stages — generating electricity, pumping, storing, filtering/collecting.', 'Tổng quan: quy trình tuyến tính gồm bốn giai đoạn — tạo điện, bơm, chứa, lọc và lấy nước.'),
           ('Body 1: solar panel → converter → electricity → pump in an underground well → pipe → tank on a raised wooden platform.', 'Thân bài 1: tấm pin mặt trời → bộ chuyển đổi → điện → bơm trong giếng ngầm → ống → bể trên giá gỗ.'),
           ('Body 2: filter removes impurities → outlet pipe and tap → moveable container.', 'Thân bài 2: bộ lọc loại tạp chất → ống ra và vòi → bình chứa di động.')),
 model="""The diagram illustrates how a solar-powered system is used to produce drinking water from an underground source.

Overall, the process is a linear one with four main stages: generating electricity from sunlight, pumping water from a well, storing it in an elevated tank, and filtering it before it is collected.

First, sunlight falls on a solar panel, which captures its energy. This energy passes to a converter, and the electricity produced is carried by a cable down to a pump located at the bottom of an underground well. Powered by this electricity, the pump draws water up a vertical pipe and along to a water tank. The tank is positioned on a raised wooden platform, so that water can later flow out of it without any further pumping.

Inside the tank, the water passes through a filter, which removes impurities and makes it safe to drink. The clean water then leaves the tank through an outlet pipe fitted with a tap. When the tap is opened, the water flows down into a moveable container placed on the ground beneath it, ready to be carried away and used.""",
 notes=('Overview names the stages, so the body can follow them in order; passive voice and relative clauses (*which captures, which removes*) keep the description compact; about 195 words.', 'Tổng quan nêu tên các giai đoạn để thân bài đi theo đúng thứ tự; câu bị động và mệnh đề quan hệ (*which captures, which removes*) giúp mô tả gọn; khoảng 195 từ.')))

T1.append(dict(slug='soft-cheese', vis='process', name='Making soft cheese',
 prompt='The diagram below shows the process of making soft cheese.',
 charts=[{'type': 'flow', 'title': 'Making soft cheese',
  'steps': [{'t': 'Mixing', 'note': 'water + milk, stirred'}, {'t': 'Cooling', 'note': '5°C for 2 hours, stirred'}, {'t': 'Fermentation', 'note': 'salt added · heated to 35°C for 6 hours'},
            {'t': 'Evaporation', 'note': 'heated to 100°C for 8 hours · steam escapes · liquid becomes thick'}, {'t': 'Cooling', 'note': '5°C for 6 hours'}],
  'branches': [{'title': 'Filter (top)', 'steps': ['Soft cheese']}, {'title': 'Filter (bottom)', 'steps': ['Waste water']}],
  'footnote': 'Liquid → thick liquid · mix: stages 1–2 · heat: stages 3–4'}],
 outline=O(('Introduction: paraphrase — the stages in making soft cheese.', 'Mở bài: diễn đạt lại — các bước làm phô mai mềm.'),
           ('Overview: five stages from mixing milk and water to separating cheese and waste water; alternating cooling and heating; liquid becomes thick.', 'Tổng quan: năm bước từ trộn sữa với nước đến tách phô mai và nước thải; làm lạnh và đun xen kẽ; chất lỏng đặc dần.'),
           ('Body 1: mixing → cooling 5°C / 2 h → salt + fermentation 35°C / 6 h.', 'Thân bài 1: trộn → làm lạnh 5°C / 2 giờ → thêm muối + lên men 35°C / 6 giờ.'),
           ('Body 2: evaporation 100°C / 8 h (steam out, thicker) → cooling 5°C / 6 h → filter: soft cheese vs waste water.', 'Thân bài 2: bay hơi 100°C / 8 giờ (hơi nước thoát ra, đặc hơn) → làm lạnh 5°C / 6 giờ → lọc: phô mai mềm và nước thải.')),
 model="""The flow chart shows the stages involved in making soft cheese.

Overall, there are five main stages, beginning with the mixing of milk and water and ending with the separation of soft cheese from waste water. Throughout the process, the mixture is alternately cooled and heated, and it gradually changes from a liquid into a thick liquid.

At the start, milk and water are combined and stirred together. The mixture is then cooled to 5°C for two hours while being stirred continuously. Next, salt is added, and the liquid is heated to 35°C and kept at that temperature for six hours so that it can ferment.

After fermentation, the mixture enters the evaporation stage, in which it is heated to 100°C for eight hours. As a result, water escapes in the form of steam, and the remaining liquid becomes noticeably thicker.

In the final stage, the thick liquid is cooled to 5°C for six hours and then filtered. The solid soft cheese, which is the finished product, is collected at the top, while the waste water is drained away through a filter at the bottom.""",
 notes=('All temperatures and durations reported accurately; cause–effect language (*as a result, so that*) explains why steps happen; paragraphing follows the cooling–heating sequence; about 195 words.', 'Báo cáo chính xác mọi nhiệt độ và thời gian; dùng ngôn ngữ nhân quả (*as a result, so that*) để giải thích từng bước; chia đoạn theo chuỗi làm lạnh – đun nóng; khoảng 195 từ.')))

T1.append(dict(slug='australian-exports', vis='line', name='Australian exports to four countries 1990–2012',
 prompt='The graph below shows the percentage of Australian exports to four countries from 1990 to 2012.',
 charts=[{'type': 'line', 'title': 'Share of Australian exports, 1990–2012', 'unit': '% of exports', 'min': 0, 'max': 30, 'ticks': 6, 'labels': ['1990', '1995', '2000', '2005', '2010', '2012'],
          'series': [{'name': 'Japan', 'values': [26.5, 20, 18, 18, 16.8, 16.8], 'color': '#D2555A'}, {'name': 'US', 'values': [11.4, 8, 11.4, 8.3, 5, 6.6], 'color': '#E0A03A'},
                     {'name': 'China', 'values': [1.6, 2.7, 5, 11.7, 25.1, 27.8], 'color': '#159C9A'}, {'name': 'India', 'values': [0.6, 0.6, 0.6, 5, 7.3, 5], 'color': '#8A97A8'}]}],
 outline=O(('Introduction: share of Australia’s exports going to Japan, the US, China and India, 1990–2012.', 'Mở bài: tỷ trọng xuất khẩu của Úc sang Nhật, Mỹ, Trung Quốc và Ấn Độ, 1990–2012.'),
           ('Overview: Japan first at the start, overtaken by China; Japan and US declined, China and India rose.', 'Tổng quan: Nhật đứng đầu lúc đầu rồi bị Trung Quốc vượt; Nhật và Mỹ giảm, Trung Quốc và Ấn Độ tăng.'),
           ('Body 1: 1990 figures, then Japan 26% → 18% (2000) → 17%; US fluctuating 11% → 8% → 11% → 5% → ~7%.', 'Thân bài 1: số liệu năm 1990, sau đó Nhật 26% → 18% (2000) → 17%; Mỹ dao động 11% → 8% → 11% → 5% → ~7%.'),
           ('Body 2: China 2% → 5% (2000) → surge, overtakes Japan in the late 2000s → 28%; India <1% → 7% (2010) → 5%.', 'Thân bài 2: Trung Quốc 2% → 5% (2000) → tăng vọt, vượt Nhật cuối thập niên 2000 → 28%; Ấn Độ <1% → 7% (2010) → 5%.')),
 model="""The line graph shows the proportion of Australia's exports that went to Japan, the USA, China and India between 1990 and 2012.

Overall, Japan was Australia's most important export market at the start of the period, but it was overtaken by China, whose share grew dramatically. The shares of exports going to Japan and the USA generally declined, whereas those of China and India increased.

In 1990, Japan received about 26% of Australian exports, more than double the figure for the USA (around 11%), while China and India accounted for only around 2% and 1% respectively. Over the following years, Japan's share fell steadily to 18% by 2000 and then levelled off at about 17% from 2010. The US figure fluctuated, dropping to 8% in 1995, returning to 11% in 2000 and then sliding to 5% in 2010, before recovering slightly to almost 7% in 2012.

China's share, by contrast, rose slowly to 5% in 2000 and then surged, overtaking Japan in the second half of the decade and reaching 25% in 2010 and nearly 28% in 2012. India's share remained below 1% until 2000, then climbed to a peak of about 7% in 2010 before falling back to 5%.""",
 notes=('Pairs countries with similar trends (falling vs rising); identifies the key crossover point; accurate verbs for trends (*levelled off, slid, surged*); about 210 words.', 'Ghép các nước có xu hướng giống nhau (giảm và tăng); chỉ ra điểm giao cắt quan trọng; động từ xu hướng chính xác (*levelled off, slid, surged*); khoảng 210 từ.')))

T1.append(dict(slug='hydro-dam', vis='map', name='An area before & after a hydroelectric dam',
 prompt='The maps below show the changes in an area after the construction of a hydroelectric power dam.',
 charts=[{'type': 'svg', 'title': 'The area in 1990 and 2010', 'svg': DAM, 'footnote': 'Bản đồ vẽ lại theo đề; phía trên là hướng Bắc.'}],
 outline=O(('Introduction: the area in 1990 and 2010, before and after the dam.', 'Mở bài: khu vực năm 1990 và 2010, trước và sau khi xây đập.'),
           ('Overview: natural, rural landscape → reservoir, dam and power infrastructure; natural and historical features lost; village relocated.', 'Tổng quan: cảnh quan tự nhiên, nông thôn → hồ chứa, đập và hạ tầng điện; mất các yếu tố tự nhiên và di tích; làng bị di dời.'),
           ('Body 1: 1990 — river N–S, mountains; forest, ancient structure, rare species to the west; irrigated farmland and village to the east.', 'Thân bài 1: 1990 — sông chảy bắc–nam, núi bao quanh; rừng, công trình cổ, loài quý hiếm ở phía tây; ruộng có tưới tiêu và làng ở phía đông.'),
           ('Body 2: 2010 — dam + lake in the north (boating, fish); forest, structure and farmland gone; pylons west; hotel east of lake; village moved south.', 'Thân bài 2: 2010 — đập + hồ ở phía bắc (thuyền, cá); rừng, công trình cổ và ruộng biến mất; cột điện phía tây; khách sạn phía đông hồ; làng dời xuống phía nam.')),
 model="""The maps compare an area before and after a hydroelectric dam was built, showing the situation in 1990 and in 2010.

Overall, the area was transformed from a largely natural, rural landscape into one dominated by a reservoir, a dam and power infrastructure. Most of the original natural and historical features disappeared, and the village was relocated.

In 1990, a river flowed from north to south through the middle of the area, which was surrounded by mountains. To the west of the river were a forest, an ancient structure and a habitat for rare plants and animals. On the eastern bank, there was an area of irrigated farmland, with a small village beside it.

By 2010, a dam had been constructed across the river, and the land to the north of it had been flooded to create a large lake, which is now used for boating and contains fish. As a result, the forest, the ancient structure and the farmland no longer exist. The former habitat for rare species on the west bank has been replaced by rows of electricity pylons, while a hotel has been built to the east of the lake. The village has also moved further south, to the east of the river below the dam.""",
 notes=('Past perfect (*had been constructed, had been flooded*) shows what had happened by 2010; cause and effect linked (*as a result*); clear compass references; about 210 words.', 'Dùng quá khứ hoàn thành (*had been constructed, had been flooded*) cho những gì đã xảy ra trước năm 2010; nối nguyên nhân – kết quả (*as a result*); phương hướng rõ ràng; khoảng 210 từ.')))

T1.append(dict(slug='mountain-zones', vis='diagram', name='Temperature zones: tropical vs temperate mountains',
 prompt='The diagram shows differences in temperature zones between tropical mountains and temperate mountains.',
 charts=[{'type': 'zones', 'title': 'Temperature zones on tropical and temperate mountains', 'unit': 'altitude (m)',
          'mountains': [{'name': 'Tropical mountains', 'peak': 5400, 'zones': [
              {'name': 'Warm zone', 'from': 0, 'to': 700, 'note': 'many tropical crops'}, {'name': 'Temperate zone', 'from': 700, 'to': 1700, 'note': 'coffee & cocoa'},
              {'name': 'Cool zone', 'from': 1700, 'to': 3000, 'note': 'grain possible'}, {'name': 'Forest', 'from': 3000, 'to': 4000, 'note': 'to limit of pines & firs'},
              {'name': 'Alpine meadows', 'from': 4000, 'to': 4350}, {'name': 'Permanent snow', 'from': 4350, 'to': 5400}]},
            {'name': 'Temperate mountains', 'peak': 4400, 'zones': [
              {'name': 'Cool zone', 'from': 0, 'to': 1500, 'note': 'grains, potatoes, flax'}, {'name': 'Forest', 'from': 1500, 'to': 1850, 'note': 'to limit of spruce'},
              {'name': 'Alpine meadows', 'from': 1850, 'to': 2900}, {'name': 'Permanent snow', 'from': 2900, 'to': 4400}]}],
          'footnote': 'Độ cao làm tròn theo hình gốc (1 m ≈ 3,3 ft); ranh giới cây lá rộng nằm ở đáy vùng rừng.'}],
 outline=O(('Introduction: compare altitude zones on tropical and temperate mountains.', 'Mở bài: so sánh các vùng theo độ cao trên núi nhiệt đới và núi ôn đới.'),
           ('Overview: tropical mountains higher with six zones vs four; every zone begins much higher in the tropics.', 'Tổng quan: núi nhiệt đới cao hơn, có sáu vùng so với bốn; mỗi vùng ở núi nhiệt đới bắt đầu cao hơn nhiều.'),
           ('Body 1: tropical — warm 0–700 m, temperate 700–1,700, cool to 3,000, forest to 4,000, meadows, snow above ~4,350 m.', 'Thân bài 1: nhiệt đới — vùng ấm 0–700 m, ôn hòa 700–1.700, mát đến 3.000, rừng đến 4.000, đồng cỏ, tuyết trên ~4.350 m.'),
           ('Body 2: temperate — cool 0–1,500 m (grains, potatoes, flax), thin forest to ~1,850, meadows to ~2,900, then permanent snow.', 'Thân bài 2: ôn đới — vùng mát 0–1.500 m (ngũ cốc, khoai tây, lanh), dải rừng mỏng đến ~1.850, đồng cỏ đến ~2.900, rồi tuyết vĩnh cửu.')),
 model="""The diagram compares the vegetation and temperature zones found at different altitudes on tropical mountains and temperate mountains.

Overall, tropical mountains are higher and contain six distinct zones, compared with only four on temperate mountains. Each type of zone also begins at a considerably higher altitude in the tropics, so crops can be grown, and trees can survive, much further up the slopes.

On tropical mountains, the lowest 700 metres form a warm zone suitable for many tropical crops. Above this, a temperate zone used for coffee and cocoa plantations extends to about 1,700 metres, followed by a cool zone, where grain can be grown, up to around 3,000 metres. Forest then covers the slopes until roughly 4,000 metres, the limit for pines and firs, after which there is a narrow band of alpine meadows. Permanent snow lies above the snow line at about 4,350 metres.

Temperate mountains, by contrast, have no warm or temperate zones. A cool zone used for grains, potatoes and flax stretches from the base to about 1,500 metres, topped by a thin forest belt that ends where spruce trees can no longer grow, at around 1,850 metres. Alpine meadows occupy the area up to the snow line at roughly 2,900 metres, above which the summit is covered in permanent snow.""",
 notes=('One paragraph per mountain type, moving upwards in altitude; comparison is made explicit in the overview and with *by contrast*; varied location verbs (*extends, covers, stretches, occupy*); about 225 words.', 'Mỗi loại núi một đoạn, đi từ thấp lên cao; so sánh thể hiện rõ ở tổng quan và bằng *by contrast*; động từ chỉ vị trí đa dạng (*extends, covers, stretches, occupy*); khoảng 225 từ.')))

T1.append(dict(slug='ireland', vis='line', name='Unemployment & emigration in Ireland 1988–2008',
 prompt='The chart below shows the unemployment rate and the number of people leaving Ireland from 1988 to 2008.',
 charts=[{'type': 'line', 'title': 'Unemployment rate and people leaving Ireland, 1988–2008', 'unit': 'Unemployment rate (%)', 'unit2': 'People leaving', 'min': 0, 'max': 18, 'ticks': 9, 'min2': 0, 'max2': 72000,
          'labels': [str(y) for y in range(1988, 2009, 2)],
          'series': [{'name': 'People leaving Ireland', 'axis': 2, 'area': True, 'values': [60000, 54000, 35000, 36000, 30000, 29000, 27000, 26000, 27500, 39000, 50000], 'color': '#1F3A64'},
                     {'name': 'Unemployment rate', 'values': [16.8, 13, 15, 14, 11.6, 8, 5.2, 5.1, 5.1, 5.6, 6.1], 'dashed': True, 'color': '#E5C04A'}]}],
 outline=O(('Introduction: Ireland’s unemployment rate and the number of emigrants, 1988–2008.', 'Mở bài: tỷ lệ thất nghiệp và số người rời Ireland, 1988–2008.'),
           ('Overview: both fell for most of the period; after 2004 they diverged — emigration rose sharply, unemployment stayed low.', 'Tổng quan: cả hai giảm trong phần lớn giai đoạn; sau 2004 tách hướng — di cư tăng mạnh, thất nghiệp vẫn thấp.'),
           ('Body 1: 1988–1992 — 17% & 60,000 → 13% & 54,000 → 15% & 35,000.', 'Thân bài 1: 1988–1992 — 17% & 60.000 → 13% & 54.000 → 15% & 35.000.'),
           ('Body 2: 1992–2004 steady fall to ~5% and ~27,000, then stable; 2004–2008 unemployment ~6%, emigration almost doubles to ~50,000.', 'Thân bài 2: 1992–2004 giảm đều xuống ~5% và ~27.000 rồi ổn định; 2004–2008 thất nghiệp ~6%, di cư gần gấp đôi lên ~50.000.')),
 model="""The chart illustrates the unemployment rate in Ireland and the number of people who left the country every two years between 1988 and 2008.

Overall, both figures fell considerably for most of the period, suggesting a link between joblessness and emigration. However, while unemployment remained low after 2000, emigration rose sharply again in the final years.

In 1988, around 17% of the workforce was unemployed, and approximately 60,000 people left Ireland. Both figures dropped over the next two years, to 13% and 54,000 respectively. Unemployment then rose slightly to 15% in 1992, while emigration fell steeply to about 35,000.

From 1992 to 2000, unemployment declined steadily to just over 5%, and the number of people leaving also continued to fall gradually, reaching about 27,000. For the following four years, both indicators remained broadly stable, with unemployment at roughly 5% and emigration at between 26,000 and 28,000.

After 2004, however, the two trends diverged. Unemployment edged up only slightly, to about 6% in 2008, whereas the number of people leaving Ireland almost doubled, climbing to approximately 50,000 by the end of the period.""",
 notes=('Handles a dual-axis chart by reporting the two measures side by side; clearly marks the turning point (*after 2004, the two trends diverged*); careful hedging (*suggesting a link*); about 200 words. Note: the year range is 1988–2008 as shown on the chart.', 'Xử lý biểu đồ hai trục bằng cách báo cáo song song hai chỉ số; nêu rõ điểm chuyển (*after 2004, the two trends diverged*); diễn đạt thận trọng (*suggesting a link*); khoảng 200 từ. Lưu ý: giai đoạn là 1988–2008 theo trục năm của biểu đồ.')))

T1.append(dict(slug='sickness-absence', vis='line', name='Sickness absence in five European countries 1991–2001',
 prompt='The line graph below shows the percentage of workers in five European countries who took sickness absence from work each year from 1991 to 2001.',
 charts=[{'type': 'line', 'title': 'Percentage of workers with illness absence, 1991–2001', 'unit': '% of workers', 'min': 0, 'max': 6, 'ticks': 6, 'labels': [str(y) for y in range(1991, 2002)],
          'series': [{'name': 'Germany', 'values': [1.4, 1.65, 1.45, 1.65, 1.45, 1.7, 1.4, 1.7, 1.4, 1.65, 1.4], 'color': '#E0787D'},
                     {'name': 'Sweden', 'values': [3.0, 3.15, 3.0, 3.15, 2.95, 3.25, 3.55, 4.1, 4.3, 4.5, 4.65], 'color': '#5DB3B0'},
                     {'name': 'Netherlands', 'values': [4.6, 5.5, 5.3, 4.8, 4.35, 4.05, 4.35, 4.7, 4.9, 5.2, 5.45], 'color': '#1F5FA8'},
                     {'name': 'UK', 'values': [2.6, 2.35, 2.45, 2.3, 2.5, 2.3, 2.55, 2.3, 2.45, 2.3, 2.5], 'color': '#E5B04A'},
                     {'name': 'France', 'values': [5.0, 5.2, 4.15, 3.9, 3.5, 3.15, 3.1, 3.05, 2.95, 2.95, 2.95], 'color': '#8FB3DA'}]}],
 outline=O(('Introduction: percentage of workers taking sick leave in five countries, 1991–2001.', 'Mở bài: tỷ lệ người lao động nghỉ ốm ở năm nước, 1991–2001.'),
           ('Overview: Netherlands highest for most of the period, Germany lowest; Sweden up, France down; UK and Germany fluctuating but little overall change.', 'Tổng quan: Hà Lan cao nhất phần lớn thời gian, Đức thấp nhất; Thụy Điển tăng, Pháp giảm; Anh và Đức dao động nhưng gần như không đổi.'),
           ('Body 1: Netherlands 4.6% → 5.5% → ~4% (1996) → ~5.5%; France ~5% (above NL in 1991) → ~3% from 1999.', 'Thân bài 1: Hà Lan 4,6% → 5,5% → ~4% (1996) → ~5,5%; Pháp ~5% (cao hơn Hà Lan năm 1991) → ~3% từ 1999.'),
           ('Body 2: Sweden ~3% until 1995 → 4.7%; UK 2.3–2.6%; Germany 1.4–1.7%.', 'Thân bài 2: Thụy Điển ~3% đến 1995 → 4,7%; Anh 2,3–2,6%; Đức 1,4–1,7%.')),
 model="""The line graph shows the percentage of workers in Germany, Sweden, the Netherlands, the UK and France who were absent from work because of illness each year from 1991 to 2001.

Overall, the Netherlands had the highest rate of sickness absence for most of the period, and Germany consistently had the lowest. The rates in Sweden and France moved in opposite directions, while those in the UK and Germany fluctuated slightly but showed little overall change.

The Dutch figure rose from about 4.6% in 1991 to a peak of 5.5% in 1992, then fell steadily to around 4% in 1996. After this, it climbed again, ending the period at almost 5.5%. France began with a rate of roughly 5%, which was actually higher than the Dutch figure in 1991, but its rate then declined continuously to about 3% from 1999 onwards.

Sweden followed the reverse pattern. Its rate stayed at around 3% until 1995 but then increased year after year to reach roughly 4.7% in 2001, making it the second highest. Meanwhile, the UK's figure moved within a narrow band of 2.3–2.6%, and Germany's alternated between about 1.4% and 1.7% throughout the decade.""",
 notes=('Overview correctly separates rising, falling and stable lines; detail on the five lines is organised by trend, not by country order in the legend; accurate small decimals; about 210 words.', 'Tổng quan tách đúng các đường tăng, giảm và ổn định; chi tiết năm đường được sắp theo xu hướng chứ không theo thứ tự chú giải; số thập phân chính xác; khoảng 210 từ.')))

T2 = []
T2.append(dict(slug='university-fees', name='Who should pay university fees?',
 prompt='In some countries, students pay their college or university fees, while in others, the government pays for them.\n\nDo you think the advantages of the government paying for university education outweigh the disadvantages?',
 outline=O(('Introduction: paraphrase both systems; thesis — benefits of state funding outweigh the costs.', 'Mở bài: diễn đạt lại hai cách chi trả; luận điểm — lợi ích của việc nhà nước chi trả lớn hơn bất lợi.'),
           ('Body 1 (disadvantages): heavy public cost (taxes, cuts to other services); risk of waste and low motivation.', 'Thân bài 1 (bất lợi): tốn kém ngân sách (thuế, cắt dịch vụ khác); nguy cơ lãng phí và thiếu động lực học.'),
           ('Body 2 (advantages): access by ability not income; educated workforce benefits the whole economy and repays through taxes.', 'Thân bài 2 (lợi ích): tiếp cận theo năng lực chứ không theo thu nhập; lực lượng lao động có trình độ mang lại lợi ích cho cả nền kinh tế và hoàn vốn qua thuế.'),
           ('Conclusion: restate the view; note that conditions (academic standards, first degree only) reduce the drawbacks.', 'Kết bài: nhắc lại quan điểm; nêu rằng có thể giảm bất lợi bằng điều kiện (tiêu chuẩn học tập, chỉ miễn phí bằng đầu tiên).')),
 model="""Whether higher education should be paid for by students or by the state is a long-running debate. In my view, although government-funded tuition is expensive and can be inefficient, its advantages for individuals and society are greater.

The main drawback of free university education is its cost. Funding tuition for an entire generation of students requires enormous public spending, and this money must come either from higher taxes or from cuts to other services, such as hospitals and public transport. There is also a risk of waste: when a degree costs nothing, some young people may enrol without clear goals, change courses repeatedly or drop out, so that public funds are spent without producing qualified graduates.

However, these problems are outweighed by two significant benefits. First, state funding makes access to university depend on ability rather than family income. Where students must pay high fees, talented applicants from poorer backgrounds are often discouraged from applying, or they leave education with debts that limit their choices for years. Free tuition removes this barrier and helps to reduce inequality between social groups. Second, a well-educated population benefits the whole country, not just the graduates themselves. Every nation needs large numbers of doctors, engineers, teachers and scientists, and graduates typically earn more and therefore pay more tax over their working lives. In this sense, the cost of tuition is better seen as an investment that the state gradually recovers. The concerns about cost and waste can also be managed, for example by offering free places only to students who meet academic standards or by funding only a first degree.

In conclusion, despite the heavy financial burden it places on governments, I believe that publicly funded university education is worthwhile, because it widens opportunity and strengthens the national economy.""",
 notes=('Clear position from the first paragraph; disadvantages acknowledged fairly before being outweighed; each advantage developed with explanation and consequence; a practical concession strengthens the argument; about 310 words.', 'Lập trường rõ ngay mở bài; nêu bất lợi công bằng trước khi phản biện; mỗi lợi ích được phát triển bằng giải thích và hệ quả; một nhượng bộ thực tế làm lập luận chặt hơn; khoảng 310 từ.')))

T2.append(dict(slug='international-cooperation', name='International cooperation: environment or business?',
 prompt='Some people think the main benefit of international cooperation is in the protection of the environment, while others think that the main benefits are in world business.\n\nDiscuss both views and give your own opinion.',
 outline=O(('Introduction: paraphrase both views; opinion — the environment is the most essential area.', 'Mở bài: diễn đạt lại hai quan điểm; ý kiến — môi trường là lĩnh vực thiết yếu nhất.'),
           ('Body 1 (business view): trade deals, foreign markets, investment; example of Vietnam after joining the WTO and signing free trade agreements.', 'Thân bài 1 (quan điểm kinh doanh): hiệp định thương mại, thị trường nước ngoài, đầu tư; ví dụ Việt Nam sau khi gia nhập WTO và ký các FTA.'),
           ('Body 2 (environment view): problems cross borders; no nation can act alone; Montreal Protocol as a success.', 'Thân bài 2 (quan điểm môi trường): vấn đề vượt biên giới; không nước nào tự giải quyết được; Nghị định thư Montreal là ví dụ thành công.'),
           ('Opinion + conclusion: business has its own incentives; the environment depends on shared rules and costs.', 'Ý kiến + kết bài: kinh doanh tự có động lực; môi trường phụ thuộc vào quy tắc và chi phí chung.')),
 model="""International cooperation now shapes almost every area of public life. Some people believe its greatest value lies in protecting the environment, while others think its main benefits are economic. Although cooperation clearly boosts world trade, I believe its most essential role is environmental protection.

Those who emphasise business point to the remarkable growth that cross-border agreements have produced. Trade deals reduce tariffs and simplify regulations, allowing companies to sell their products in foreign markets and attract overseas investment. Vietnam is a clear example: since joining the World Trade Organization and signing a series of free trade agreements, it has become a major manufacturing exporter, and millions of jobs have been created. From this perspective, cooperation is mainly a tool for raising living standards.

On the other hand, many people argue that the environment is where cooperation matters most, because environmental problems do not respect national borders. Greenhouse gases released in one country warm the entire planet, and plastic waste dumped in a single river can pollute oceans thousands of kilometres away. No nation, however powerful, can solve these problems alone. Agreements such as the Montreal Protocol, under which countries phased out chemicals that were damaging the ozone layer, show that coordinated action can produce real results.

In my opinion, the second view is more convincing. Businesses already have strong financial incentives to trade internationally, so commerce would continue to develop even with limited government cooperation. Environmental protection, by contrast, depends almost entirely on countries agreeing to common rules and sharing the costs, since no state wants to bear the burden alone while others benefit from its efforts.

In conclusion, while international cooperation brings undeniable economic advantages, its most important contribution is enabling nations to tackle shared environmental threats that they could never address individually.""",
 notes=('Both views are developed with a specific, accurate example each; the writer’s opinion is justified with a separate reason rather than repetition; formal, precise vocabulary (*phased out, coordinated action, bear the burden*); about 320 words.', 'Cả hai quan điểm đều được phát triển với ví dụ cụ thể, chính xác; ý kiến riêng được bảo vệ bằng lý do mới chứ không lặp lại; từ vựng trang trọng, chính xác (*phased out, coordinated action, bear the burden*); khoảng 320 từ.')))

T2.append(dict(slug='work-life-balance', name='Work–life balance: problems and solutions',
 prompt='Many people believe in a balance between work and other parts of their lives, but few achieve it.\n\nWhat are the problems in trying to achieve this, and how can these problems be overcome?',
 outline=O(('Introduction: paraphrase; state that the essay examines obstacles and solutions.', 'Mở bài: diễn đạt lại; nêu bài viết sẽ phân tích trở ngại và giải pháp.'),
           ('Body 1 (problems): long-hours culture and always-on technology; financial pressure leading to overtime or second jobs.', 'Thân bài 1 (vấn đề): văn hóa làm thêm giờ và công nghệ khiến luôn trực tuyến; áp lực tài chính dẫn đến tăng ca hoặc làm thêm việc thứ hai.'),
           ('Body 2 (solutions): flexible work, right to disconnect, judging results not hours; personal planning; fair wages and limits on working hours.', 'Thân bài 2 (giải pháp): làm việc linh hoạt, quyền ngắt kết nối, đánh giá theo kết quả chứ không theo giờ; tự lập kế hoạch; lương công bằng và giới hạn giờ làm.'),
           ('Conclusion: summarise the problems and the shared responsibility of employers, individuals and governments.', 'Kết bài: tóm tắt vấn đề và trách nhiệm chung của doanh nghiệp, cá nhân và chính phủ.')),
 model="""Most people agree that a healthy balance between work and personal life is important, yet relatively few manage to achieve it. This essay will examine the main obstacles and suggest how they might be overcome.

The first problem is the culture of long working hours in many workplaces. Employees often feel that staying late and answering emails in the evening are signs of commitment, and those who leave on time may worry about being overlooked for promotion. Smartphones have made this worse by blurring the line between the office and the home, so that many people are never fully off duty. A second obstacle is financial pressure. With the rising cost of housing, education and healthcare, many workers take on overtime or a second job simply to cover their expenses, leaving little time or energy for family, exercise or rest.

These problems require action from employers, individuals and governments. Companies can introduce flexible working arrangements, such as remote work or adjustable start times, which allow staff to fit their jobs around family responsibilities. Some organisations have also adopted a "right to disconnect" policy, under which employees are not expected to read work messages outside office hours. At the same time, managers should judge staff on the quality of their results rather than the number of hours they spend at their desks. For their part, individuals can protect their personal time by setting clear priorities and planning their schedules realistically. Governments, meanwhile, can ease financial pressure by enforcing fair minimum wages and sensible limits on working hours.

In conclusion, demanding workplace cultures and economic pressures make work–life balance difficult to achieve, but flexible employment policies, better personal planning and supportive legislation can help people protect their well-being.""",
 notes=('Each problem is explained with its cause and effect; solutions are matched to the problems and assigned to different actors; cohesive devices are varied and natural (*for their part, meanwhile, at the same time*); about 300 words.', 'Mỗi vấn đề được giải thích kèm nguyên nhân và hệ quả; giải pháp khớp với từng vấn đề và chia cho từng đối tượng; từ nối đa dạng, tự nhiên (*for their part, meanwhile, at the same time*); khoảng 300 từ.')))

T2.append(dict(slug='violent-media', name='Violent films and computer games',
 prompt='Films and computer games containing violence are popular. Some people say they have a negative effect on society and should be banned. Others say they are just harmless relaxation.\n\nDiscuss both views and give your own opinion.',
 outline=O(('Introduction: paraphrase; opinion — no ban, but controlled access.', 'Mở bài: diễn đạt lại; ý kiến — không cấm, nhưng kiểm soát việc tiếp cận.'),
           ('Body 1 (ban): desensitisation, imitation by children, short-term aggression in some studies.', 'Thân bài 1 (nên cấm): chai sạn cảm xúc, trẻ em bắt chước, một số nghiên cứu cho thấy tăng hung hăng ngắn hạn.'),
           ('Body 2 (harmless): escapism; most adults distinguish fiction from reality; violence in stories since ancient times; artistic freedom.', 'Thân bài 2 (vô hại): giải trí thoát ly; đa số người lớn phân biệt được hư cấu và thực tế; bạo lực có trong truyện từ thời cổ; tự do sáng tạo.'),
           ('Opinion + conclusion: age ratings, warnings, parental controls, media literacy at school.', 'Ý kiến + kết bài: phân loại độ tuổi, cảnh báo nội dung, công cụ kiểm soát của phụ huynh, giáo dục truyền thông ở trường.')),
 model="""Films and video games that contain violence attract huge audiences. While some people argue that such entertainment harms society and should be banned, others regard it as a harmless way to relax. In my view, a complete ban would be unjustified, but access should be carefully controlled.

Those who support a ban believe that repeated exposure to violent images can affect behaviour and attitudes. They argue that viewers, especially children, may become desensitised to suffering and come to see aggression as a normal way of solving problems. Young people may also copy actions they see on screen, and some studies have found that playing violent games is linked with short-term increases in aggressive thoughts. Supporters of a ban therefore see these products as a risk to public safety that outweighs their entertainment value.

On the other hand, many people argue that violent fiction is simply a form of escapism. The vast majority of adults who watch action films or play combat games can easily distinguish fiction from reality and never behave violently. Violence has also been a feature of storytelling for thousands of years, from ancient myths to Shakespeare's tragedies, and it can be used to explore serious issues such as war and injustice. Banning such content would therefore restrict artistic freedom and punish millions of responsible consumers.

I believe the second view is largely correct, but that children need protection. Rather than imposing a ban, governments should enforce age ratings strictly and require clear content warnings, while parents should make use of the controls available on games consoles and streaming services. Schools can also help young people think critically about the media they consume.

In conclusion, violent films and games are not harmful enough to justify prohibition, but sensible regulation is necessary to protect vulnerable young audiences.""",
 notes=('Balanced discussion with cautious, accurate claims about research (*some studies, short-term*); opinion is nuanced (agree with one side with a condition) and supported by concrete measures; about 310 words.', 'Thảo luận cân bằng, nhận định thận trọng và chính xác về nghiên cứu (*some studies, short-term*); ý kiến có sắc thái (đồng ý một phía kèm điều kiện) và được hỗ trợ bằng biện pháp cụ thể; khoảng 310 từ.')))

def build():
    man_p = os.path.join(ROOT, 'content', 'manifest.json'); man = json.load(open(man_p, encoding='utf-8'))
    man['tests'] = [m for m in man['tests'] if m.get('collection') != 'forecast-2027q1']
    entries = []
    for kind, items in (('t1', T1), ('t2', T2)):
        for i, it in enumerate(items, 1):
            tid = f'ielts-forecast-2027q1-{kind}-{i:02d}'
            is1 = kind == 't1'
            task = {'title': 'Writing Task 1' if is1 else 'Writing Task 2', 'minWords': 150 if is1 else 250, 'minutes': 20 if is1 else 40,
                    'prompt': it['prompt'] + (T1_TAIL if is1 else T2_TAIL), 'outline': it['outline'], 'modelBand': 'Band 8.0', 'model': it['model'],
                    'notes': {'en': re.sub(r'about \d+ words', f'about {round(len(it["model"].split()) / 5) * 5} words', it['notes'][0]),
                              'vi': re.sub(r'khoảng \d+ từ', f'khoảng {round(len(it["model"].split()) / 5) * 5} từ', it['notes'][1])}}
            if is1: task['charts'] = it['charts']
            title = f"Dự đoán Q1/2027 · Task {'1' if is1 else '2'} · {it['name']}"
            test = {'id': tid, 'exam': 'ielts', 'title': title, 'writing': {'minutes': task['minutes'], 'tasks': [task]}}
            json.dump(test, open(os.path.join(ROOT, 'content', 'tests', tid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            entries.append({'id': tid, 'exam': 'ielts', 'kind': 'writing', 'title': title, 'level': 'Dự đoán Q1/2027', 'stage': 2 if is1 else 3,
                            'file': f'tests/{tid}.json', 'added': '2026-12-23', 'status': 'new', 'source': 'claude', 'collection': 'forecast-2027q1', 'collectionLabel': 'Dự đoán Q1/2027',
                            'task': 1 if is1 else 2, 'vis': it.get('vis', 'essay')})
            wc = len(it['model'].split())
            print(tid, wc, 'words')
    man['tests'] += entries
    json.dump(man, open(man_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(entries), 'tests added')

if __name__ == '__main__':
    build()
