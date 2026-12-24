from camstyle_common import *

WRITING = {"minutes": 60, "tasks": [
    {
        "title": "Writing Task 1", "minWords": 150, "minutes": 20,
        "prompt": "The diagram below shows how used paper is recycled to make new paper products.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.",
        "charts": [{"type": "flow", "title": "Recycling used paper", "steps": [
            {"t": "Used paper collected from homes and offices"},
            {"t": "Taken to a recycling plant and sorted by grade"},
            {"t": "Mixed with water and chemicals in a pulper", "note": "fibres separated"},
            {"t": "Pulp screened to remove plastic, staples and glue"},
            {"t": "De-inked", "note": "air bubbles carry ink to the surface"},
            {"t": "Pulp bleached (optional) and mixed with new fibres"},
            {"t": "Spread onto mesh; water drained and pressed out"},
            {"t": "Dried on heated rollers and wound into large rolls"},
        ], "branches": [
            {"title": "High-grade paper", "steps": ["Office and printing paper"]},
            {"title": "Low-grade paper", "steps": ["Cardboard", "Egg boxes"]},
        ]}],
        "outline": outline(
            ("Introduction: paraphrase — how used paper is turned into new paper products.", "Mở bài: diễn đạt lại — giấy đã qua sử dụng được biến thành sản phẩm giấy mới như thế nào."),
            ("Overview: eight main stages from collection to rolls; two main groups of end products; mainly a cleaning and reforming process.", "Tổng quan: tám giai đoạn chính từ thu gom đến cuộn giấy; hai nhóm sản phẩm cuối; chủ yếu là quá trình làm sạch và tạo hình lại."),
            ("Body 1: collection, sorting, pulping, screening, de-inking.", "Thân bài 1: thu gom, phân loại, nghiền bột, sàng lọc, khử mực."),
            ("Body 2: bleaching and adding new fibres, forming on mesh, pressing, drying, rolling; uses of high- and low-grade paper.", "Thân bài 2: tẩy trắng và thêm sợi mới, tạo tấm trên lưới, ép, sấy, cuộn; công dụng của giấy loại cao và loại thấp."),
        ),
        "modelBand": "Band 8.0",
        "model": "The diagram illustrates the process by which waste paper is recycled and made into new paper products.\n\nOverall, there are eight main stages, beginning with the collection of used paper and ending with the production of large rolls of new paper. Most of the process involves cleaning the paper fibres and then reforming them into sheets, and the finished paper is used for two broad types of product depending on its quality.\n\nFirst, used paper is collected from homes and offices and transported to a recycling plant, where it is sorted according to its grade. It is then placed in a pulper and mixed with water and chemicals, which break the paper down and separate the fibres. Next, the pulp is screened to remove unwanted materials such as plastic, staples and glue, after which it is de-inked: air bubbles are passed through the mixture and carry the ink to the surface, where it can be removed.\n\nAt the next stage, the pulp may be bleached, and it is combined with some new fibres to strengthen it. The mixture is then spread onto a mesh so that water can drain away, and the remaining moisture is pressed out. Finally, the paper is dried on heated rollers and wound into large rolls. High-grade recycled paper is used for office and printing paper, while lower grades are turned into cardboard and egg boxes.",
        "notes": {"en": "Clear overview with number of stages, start and end points; consistent passive voice appropriate for a process; good sequencing devices (first, then, next, after which, at the next stage, finally); about 220 words.",
                  "vi": "Tổng quan rõ số giai đoạn, điểm bắt đầu và kết thúc; dùng câu bị động nhất quán, phù hợp với mô tả quy trình; từ nối trình tự tốt (first, then, next, after which, at the next stage, finally); khoảng 220 từ."},
    },
    {
        "title": "Writing Task 2", "minWords": 250, "minutes": 40,
        "prompt": "Traffic congestion is becoming a serious problem in many cities around the world.\n\nWhat are the main causes of this problem, and what measures could be taken to solve it?\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.",
        "outline": outline(
            ("Introduction: paraphrase; preview — rising vehicle ownership and poor planning are the main causes; better public transport and pricing are key solutions.", "Mở bài: diễn đạt lại; nêu trước — số lượng xe tăng và quy hoạch kém là nguyên nhân chính; giao thông công cộng tốt hơn và thu phí là giải pháp then chốt."),
            ("Body 1: causes — rising incomes and cheap motorbikes/cars; cities spreading outwards; inadequate public transport.", "Thân bài 1: nguyên nhân — thu nhập tăng, xe máy/ô tô rẻ; đô thị mở rộng ra ngoại ô; giao thông công cộng chưa đáp ứng."),
            ("Body 2: solutions — invest in metro/bus rapid transit; congestion charges (e.g. London, Singapore); mixed-use planning and flexible working hours.", "Thân bài 2: giải pháp — đầu tư metro/xe buýt nhanh; thu phí ùn tắc (London, Singapore); quy hoạch hỗn hợp và giờ làm linh hoạt."),
            ("Conclusion: combine investment with incentives; building more roads alone is not a solution.", "Kết bài: kết hợp đầu tư với biện pháp khuyến khích; chỉ mở thêm đường không phải là giải pháp."),
        ),
        "modelBand": "Band 8.0",
        "model": "In cities from Jakarta to Lagos, commuters now spend hours each week sitting in traffic. This problem has several interconnected causes, but I believe it can be significantly reduced if governments combine investment in public transport with measures that make driving less attractive.\n\nThe most fundamental cause is the rapid growth in the number of private vehicles. As incomes rise, more families can afford a car or motorbike, which offers comfort, convenience and a sense of status. At the same time, many cities have expanded outwards, with new housing built far from workplaces, so that long journeys become unavoidable. Where public transport is slow, overcrowded or unreliable, people naturally choose to drive, and the roads quickly fill beyond their capacity.\n\nTo tackle these problems, the first priority should be high-quality public transport. Metro lines and bus rapid transit systems, in which buses run in their own lanes, can move far more people than private cars using the same space. However, investment alone is rarely enough, because drivers seldom give up their vehicles voluntarily. Congestion charging, as used in London and Singapore, makes people pay to drive into the centre at busy times, and both cities have seen traffic fall noticeably as a result. In the longer term, planners should encourage mixed-use neighbourhoods where homes, shops and offices are close together, and employers can help by allowing flexible hours or remote work, which spreads demand across the day.\n\nIn conclusion, traffic congestion results mainly from rising vehicle ownership, urban sprawl and inadequate public transport. Simply building more roads tends to attract even more traffic, so a combination of better alternatives and financial incentives offers the most realistic solution.",
        "notes": {"en": "Both parts of the question (causes and solutions) are addressed in balanced paragraphs; each solution is linked to a cause; specific examples (London, Singapore, bus rapid transit) support the argument; about 310 words.",
                  "vi": "Trả lời đủ hai phần của đề (nguyên nhân và giải pháp) với các đoạn cân đối; mỗi giải pháp gắn với một nguyên nhân; ví dụ cụ thể (London, Singapore, xe buýt nhanh) củng cố lập luận; khoảng 310 từ."},
    },
]}

SPEAKING = {"minutes": 14, "parts": [
    {"title": "Part 1 · Introduction and interview (4–5 minutes)", "intro": "The examiner asks about familiar topics. Answer in 2–3 sentences.", "questions": [
        Q("Do you enjoy reading?", "Yes, I do, although I read less than I'd like to during term time. I mostly read non-fiction, especially books about psychology and history, but in the holidays I try to get through a couple of novels."),
        Q("Do you prefer reading on paper or on a screen?", "On paper, without a doubt. I find I remember more when I read a printed book, and it's nice to have a break from screens after a day of studying online."),
        Q("What did you like to read when you were a child?", "Mainly comics and adventure stories. My older brother had a big collection of comics, and I used to borrow them without asking, which caused a few arguments."),
        Q("Do you know your neighbours well?", "Fairly well. I live in a small building, and most of us have been there for several years, so we chat in the corridor and sometimes share food during festivals."),
        Q("Is it important to have good relationships with neighbours?", "I think so, especially in an emergency. If you need someone to water your plants or keep an eye on your flat while you're away, it really helps to know the people next door."),
    ]},
    {"title": "Part 2 · Long turn (3–4 minutes)", "intro": "You have 1 minute to prepare. Then speak for 1–2 minutes.", "cue": {
        "topic": "Describe a building that you think is beautiful.",
        "points": ["where it is", "what it looks like", "how often you see it"],
        "final": "and explain why you think it is beautiful.",
        "model": "The building I'd like to describe is the old central post office in the city where I study. It's right in the middle of the historic district, next to a cathedral and a busy square.\n\nIt was built more than a hundred years ago, and it's painted a soft yellow colour with white decorations around the windows and doors. From the outside it looks quite grand, with tall arched windows and a large clock above the main entrance. But the best part is inside: there's an enormous hall with a high curved ceiling made of iron and glass, so it's full of natural light. Along the walls there are two huge painted maps of the region from the time it was built, and the old wooden telephone booths are still there, although nobody uses them now.\n\nI pass it almost every week, because it's on my way to a café where I often study, and I sometimes go inside just to sit for a few minutes, as it's surprisingly peaceful despite all the tourists.\n\nI think it's beautiful for a couple of reasons. Partly it's the design itself — the combination of the light, the curved ceiling and the old details feels very elegant. But it's also the fact that it's still a working post office. A lot of historic buildings end up as museums, which is fine, but I like that people still use this one for ordinary everyday things like sending parcels. It makes the history feel alive rather than frozen.",
    }},
    {"title": "Part 3 · Discussion (4–5 minutes)", "intro": "Give an opinion, explain it, and consider other points of view.", "questions": [
        Q("Should governments spend money preserving old buildings?", "Generally, yes, because historic buildings give a city its character and connect people to their past. That said, preservation can be extremely expensive, so I think governments need to prioritise buildings that have real historical or architectural value, and find new uses for them so they pay for themselves."),
        Q("Do modern buildings in your country look too similar?", "In many new urban areas, I'd say they do. A lot of apartment blocks are built quickly to the same basic design, because it's cheaper. On the other hand, there are some very creative modern buildings, especially public ones like libraries and museums, so it's not all bad."),
        Q("Who should decide what new buildings look like — architects or local residents?", "Ideally both. Architects have the technical knowledge, but residents are the ones who live with the result every day. I think public consultation should be a normal part of planning for any large building, even if the final decision rests with experts."),
        Q("How might buildings change in the future because of climate change?", "I imagine we'll see much more emphasis on energy efficiency — better insulation, solar panels and natural ventilation. In hot countries, architects may return to traditional techniques, such as thick walls and shaded courtyards, which kept buildings cool long before air conditioning existed."),
    ]},
]}
