from camstyle_common import *

WRITING = {"minutes": 60, "tasks": [
    {
        "title": "Writing Task 1", "minWords": 150, "minutes": 20,
        "prompt": "The pie charts below show how the average household in one country spent its income in 1995 and 2020.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant. *(Illustrative data.)*",
        "charts": [
            {"type": "pie", "title": "Household spending, 1995 and 2020 (%)", "pies": [
                {"title": "1995", "slices": [["Housing", 24], ["Food", 28], ["Transport", 14], ["Leisure", 10], ["Clothing", 12], ["Other", 12]]},
                {"title": "2020", "slices": [["Housing", 35], ["Food", 17], ["Transport", 15], ["Leisure", 16], ["Clothing", 5], ["Other", 12]]},
            ]}
        ],
        "outline": outline(
            ("Introduction: paraphrase — proportion of household income spent on six categories, 1995 vs 2020.", "Mở bài: diễn đạt lại — tỷ lệ thu nhập hộ gia đình chi cho sáu nhóm, năm 1995 và 2020."),
            ("Overview: housing replaced food as the largest expense; leisure grew while clothing shrank; transport and other stable.", "Tổng quan: nhà ở thay thực phẩm thành khoản lớn nhất; giải trí tăng, quần áo giảm; đi lại và khoản khác ổn định."),
            ("Body 1: housing 24% → 35%, food 28% → 17%.", "Thân bài 1: nhà ở 24% → 35%, thực phẩm 28% → 17%."),
            ("Body 2: leisure 10% → 16%, clothing 12% → 5%, transport 14% → 15%, other unchanged at 12%.", "Thân bài 2: giải trí 10% → 16%, quần áo 12% → 5%, đi lại 14% → 15%, khoản khác giữ 12%."),
        ),
        "modelBand": "Band 8.0",
        "model": "The two pie charts illustrate how the typical household in one country divided its spending between six categories in 1995 and 2020.\n\nOverall, the most noticeable change was that housing replaced food as the biggest household expense. Spending on leisure also became considerably more important, whereas the share devoted to clothing fell sharply. The proportions spent on transport and other items remained almost unchanged.\n\nIn 1995, food accounted for the largest share of the budget, at 28%, followed by housing at 24%. Twenty-five years later, this order had been reversed: housing costs had risen to more than a third of all spending (35%), while the figure for food had dropped to 17%.\n\nAmong the smaller categories, leisure increased from a tenth of household spending to 16%, making it the third-largest item by 2020. Clothing, by contrast, saw the steepest relative decline, falling from 12% to just 5%. Transport rose only marginally, from 14% to 15%, and the proportion spent on other goods and services stayed at 12% in both years.",
        "notes": {"en": "Overview clearly states the reversal between housing and food; comparisons use varied language (reversed, steepest relative decline, rose only marginally); every figure is accurate; about 185 words.",
                  "vi": "Tổng quan nêu rõ sự đảo chiều giữa nhà ở và thực phẩm; so sánh dùng ngôn ngữ đa dạng (reversed, steepest relative decline, rose only marginally); mọi số liệu chính xác; khoảng 185 từ."},
    },
    {
        "title": "Writing Task 2", "minWords": 250, "minutes": 40,
        "prompt": "In many countries, an increasing number of people now work from home for at least part of the week.\n\nDo the advantages of this development outweigh the disadvantages?\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.",
        "outline": outline(
            ("Introduction: paraphrase the trend; position — advantages outweigh disadvantages for most office work, if managed well.", "Mở bài: diễn đạt lại xu hướng; lập trường — lợi nhiều hơn hại với phần lớn công việc văn phòng nếu được quản lý tốt."),
            ("Body 1: advantages — no commuting (time, money, emissions), flexibility for families, wider talent pool for employers.", "Thân bài 1: lợi ích — không phải đi lại (thời gian, tiền, khí thải), linh hoạt cho gia đình, doanh nghiệp tuyển được người ở xa."),
            ("Body 2: disadvantages — isolation, blurred work-life boundaries, harder for young staff to learn; these can be reduced by hybrid arrangements.", "Thân bài 2: bất lợi — cô lập, ranh giới công việc và đời sống mờ nhạt, nhân viên trẻ khó học hỏi; có thể giảm bằng mô hình kết hợp."),
            ("Conclusion: advantages outweigh disadvantages, especially with hybrid work.", "Kết bài: lợi nhiều hơn hại, nhất là khi làm việc kết hợp."),
        ),
        "modelBand": "Band 8.0",
        "model": "Over the past decade, and especially since the pandemic, working from home for part of the week has become normal for millions of office employees. Although this shift brings some genuine problems, I believe its benefits are greater, provided that employers organise it sensibly.\n\nThe most obvious advantage is the end of the daily commute. In large cities, workers may spend two hours or more travelling each day, which is not only tiring and expensive but also adds to traffic congestion and pollution. Working from home returns that time to employees, who can use it to rest, exercise or care for their families. Flexibility is particularly valuable for parents of young children and for people with disabilities, who may find a full office week difficult. Employers benefit too, since they can recruit talented staff who live far away and reduce the cost of renting office space.\n\nNevertheless, remote work has clear drawbacks. Many people feel isolated without colleagues around them, and the boundary between work and private life can disappear when a laptop is always on the kitchen table. Younger employees may suffer most, because they learn a great deal simply by watching and listening to more experienced colleagues. However, these problems are largely solved by a hybrid model, in which staff spend two or three days in the office for meetings, training and social contact, and the remaining days at home for focused work.\n\nIn conclusion, while working from home can lead to loneliness and weaker professional development, these risks can be managed. Given the savings in time, money and environmental impact, I am convinced that the advantages outweigh the disadvantages.",
        "notes": {"en": "Answers the 'outweigh' question directly in the introduction and conclusion; disadvantages are acknowledged and then answered with a solution (hybrid model), which strengthens the position; accurate collocations (daily commute, focused work, professional development); about 300 words.",
                  "vi": "Trả lời trực tiếp câu hỏi 'outweigh' ở mở bài và kết bài; thừa nhận bất lợi rồi đưa giải pháp (mô hình kết hợp) giúp lập trường thuyết phục hơn; kết hợp từ chính xác (daily commute, focused work, professional development); khoảng 300 từ."},
    },
]}

SPEAKING = {"minutes": 14, "parts": [
    {"title": "Part 1 · Introduction and interview (4–5 minutes)", "intro": "The examiner asks about familiar topics. Answer in 2–3 sentences.", "questions": [
        Q("Do you like taking photos?", "Yes, though I'm far from a professional. I mostly take photos of food and of places I visit, just so I can remember them later. I think my phone has about ten thousand pictures on it at the moment."),
        Q("Do you prefer taking photos of people or of places?", "Places, definitely. People often feel awkward in front of a camera, including me, whereas a quiet street or a sunset doesn't mind how long you take to get the shot right."),
        Q("Do you ever print your photos?", "Hardly ever, which is a bit of a shame. My grandparents have albums full of printed photographs, and looking through them is really special. Maybe I should print my favourite ones from each year."),
        Q("What's the weather usually like where you live?", "It's hot and humid for most of the year, with a long rainy season in the summer. We do get a short cooler period around the New Year, which is my favourite time of year."),
        Q("Does the weather ever affect your plans?", "All the time. During the rainy season a sudden storm can make the roads flood in minutes, so I always check the forecast before I go out and keep a raincoat in my bag."),
    ]},
    {"title": "Part 2 · Long turn (3–4 minutes)", "intro": "You have 1 minute to prepare. Then speak for 1–2 minutes.", "cue": {
        "topic": "Describe a time when you helped someone.",
        "points": ["who you helped", "what the situation was", "how you helped them"],
        "final": "and explain how you felt about helping this person.",
        "model": "I'd like to describe a time last year when I helped an elderly man who was lost at a bus station.\n\nIt was a Saturday afternoon and I was waiting for a bus back to my university. I noticed a man in his seventies who kept walking up and down, looking at a piece of paper and then at the departure boards. He seemed quite confused and a little upset, and nobody else was paying any attention to him, so I went over and asked whether he needed any help.\n\nIt turned out he was trying to visit his daughter, who had recently moved to a new area, and he'd written down the name of the district but not the bus number. His phone battery had also died, so he couldn't call her. I lent him my phone so he could ring his daughter, and then I looked up the route on a map app. His bus was leaving from a completely different part of the station, so I walked him there and made sure he got on the right one.\n\nAfterwards I felt genuinely happy, probably more than I expected. It only took about twenty minutes, but it obviously made a big difference to him. He kept thanking me and even tried to give me some money, which I refused. It also made me think about my own grandparents and how easy it is for older people to feel lost in busy, modern places. Since then I've tried to be a bit more aware of people around me who might need help.",
    }},
    {"title": "Part 3 · Discussion (4–5 minutes)", "intro": "Give an opinion, explain it, and consider other points of view.", "questions": [
        Q("Why are some people more willing to help strangers than others?", "Personality plays a part, but I think upbringing matters even more. Children who see their parents helping neighbours tend to do the same as adults. Circumstances matter too: in a crowded place people often assume someone else will help, so they do nothing."),
        Q("Do you think people today are less helpful than in the past?", "I'm not sure they're less kind, but life in cities is more anonymous, so people know their neighbours less well. On the other hand, technology has created new ways of helping, such as online fundraising, so in some ways people help more widely than before."),
        Q("Should schools teach children to volunteer?", "I think it's a good idea, as long as it isn't simply compulsory hours that students resent. Well-organised projects, like helping at a local library or an animal shelter, can teach empathy and responsibility in a way that classroom lessons can't."),
        Q("What role should governments play in helping people in need?", "Governments have to provide the basic safety net, such as healthcare and support for the unemployed, because charities can't do that on a national scale. But I think they can also encourage community action, for example by giving small grants to local volunteer groups."),
    ]},
]}
