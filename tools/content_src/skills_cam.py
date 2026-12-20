import json
B = lambda en, vi: {"en": en, "vi": vi}

cam = {"exam": "cambridge", "skills": {
"reading": {
  "title": "C1 Advanced — Reading and Use of English (8 parts, 56 questions, 1 h 30 min)",
  "overview": B("The paper combines grammar/vocabulary tasks (Parts 1–4) with reading tasks (Parts 5–8). Parts 1–3 score 1 mark per question; Part 4 up to 2 marks; Parts 5–7 score 2 marks; Part 8 scores 1 mark. Results are reported on the Cambridge English Scale (160–210 for C1 Advanced).",
                "Bài thi kết hợp phần ngữ pháp/từ vựng (Phần 1–4) và đọc hiểu (Phần 5–8). Phần 1–3 mỗi câu 1 điểm; Phần 4 tối đa 2 điểm; Phần 5–7 mỗi câu 2 điểm; Phần 8 mỗi câu 1 điểm. Kết quả báo theo thang Cambridge English Scale (160–210 với C1 Advanced)."),
  "format": {"head": ["Part", "Task", "Items", "Focus"], "rows": [
    ["1", "Multiple-choice cloze", "8", "Collocation, fixed phrases, shades of meaning"], ["2", "Open cloze", "8", "Grammar words: prepositions, auxiliaries, linkers"],
    ["3", "Word formation", "8", "Prefixes, suffixes, internal changes"], ["4", "Key word transformation", "6", "Rewriting with a given word (3–6 words)"],
    ["5", "Multiple choice (long text)", "6", "Detail, opinion, attitude, implication"], ["6", "Cross-text multiple matching", "4", "Comparing opinions across 4 short texts"],
    ["7", "Gapped text", "6", "Text structure, cohesion and coherence"], ["8", "Multiple matching", "10", "Locating specific information"]]},
  "types": [
    {"name": "Part 1 — Multiple-choice cloze", "practice": "c-p1",
     "what": B("Choose the word (A–D) that fits each gap. All four options usually have similar meanings; only one fits the **collocation, preposition or grammar** around the gap.",
               "Chọn từ (A–D) điền vào chỗ trống. Bốn phương án thường gần nghĩa; chỉ một phương án hợp **kết hợp từ, giới từ hoặc ngữ pháp** quanh chỗ trống."),
     "steps": [B("Read the whole text first for meaning.", "Đọc toàn bài trước để nắm nghĩa."), B("Look at the words *after* the gap: dependent prepositions often decide the answer (*prone to, in charge of*).", "Nhìn các từ *sau* chỗ trống: giới từ đi kèm thường quyết định đáp án (*prone to, in charge of*).")],
     "traps": [B("Picking the most 'advanced' word rather than the one that collocates.", "Chọn từ nghe 'cao cấp' nhất thay vì từ kết hợp đúng.")]},
    {"name": "Part 2 — Open cloze", "practice": "c-p2",
     "what": B("Write **one word** in each gap. Answers are mostly function words: articles, pronouns, auxiliaries, prepositions, conjunctions, parts of phrasal verbs and fixed phrases.",
               "Điền **một từ** vào mỗi chỗ trống. Đáp án phần lớn là hư từ: mạo từ, đại từ, trợ động từ, giới từ, liên từ, tiểu từ của cụm động từ và cụm cố định."),
     "steps": [B("Decide what grammar is missing (a subject? a linker? a preposition?).", "Xác định thành phần ngữ pháp còn thiếu (chủ ngữ? từ nối? giới từ?)."), B("Check sentences with inversion and comparatives (*no sooner… than; the more… the more*).", "Kiểm tra câu đảo ngữ và so sánh (*no sooner… than; the more… the more*).")]},
    {"name": "Part 3 — Word formation", "practice": "c-p3",
     "what": B("Change the word in capitals to fit the gap. You may need a prefix (often negative), a suffix, a plural, or an internal change (*long → length*).",
               "Biến đổi từ in hoa cho phù hợp chỗ trống. Có thể cần tiền tố (thường mang nghĩa phủ định), hậu tố, số nhiều hoặc biến đổi bên trong từ (*long → length*)."),
     "steps": [B("Identify the word class needed, then the meaning (positive/negative), then number.", "Xác định từ loại cần dùng, rồi nghĩa (khẳng định/phủ định), rồi số ít/số nhiều.")],
     "traps": [B("Forgetting a negative prefix the context needs (*un-, in-, dis-, mis-, ir-*).", "Quên tiền tố phủ định mà ngữ cảnh yêu cầu (*un-, in-, dis-, mis-, ir-*).")]},
    {"name": "Part 4 — Key word transformation", "practice": "c-p4",
     "what": B("Complete the second sentence so it means the same as the first, using the given word **unchanged** and **3–6 words** in total. Marks are split: usually 1 mark for each of two parts of the answer.",
               "Hoàn thành câu thứ hai sao cho cùng nghĩa câu thứ nhất, dùng từ cho sẵn **không đổi dạng** và tổng cộng **3–6 từ**. Điểm chia làm hai phần, thường mỗi phần 1 điểm."),
     "steps": [B("Identify what is being tested: passive, reported speech, inversion, a phrasal verb or a fixed phrase.", "Xác định điểm ngữ pháp được kiểm tra: bị động, câu tường thuật, đảo ngữ, cụm động từ hay cụm cố định."), B("Count words; contractions count as two words.", "Đếm từ; dạng rút gọn tính là hai từ.")]},
    {"name": "Part 5 — Multiple choice (long text)", "practice": "c-p5",
     "what": B("A long text with 6 four-option questions on detail, opinion, tone, purpose, implication and reference words.",
               "Một bài dài với 6 câu hỏi bốn phương án về chi tiết, quan điểm, giọng điệu, mục đích, hàm ý và từ quy chiếu.")},
    {"name": "Part 6 — Cross-text multiple matching", "practice": "c-p6",
     "what": B("Four short texts by different writers on one topic. Questions ask which writer **shares or differs from** another's opinion on a specific point.",
               "Bốn đoạn ngắn của bốn người viết về cùng một chủ đề. Câu hỏi yêu cầu tìm người viết **có cùng hoặc khác** quan điểm với người khác về một điểm cụ thể."),
     "steps": [B("Summarise each writer's view on each sub-topic in a small grid before answering.", "Tóm tắt quan điểm của từng người về từng tiểu chủ đề vào một bảng nhỏ trước khi trả lời.")]},
    {"name": "Part 7 — Gapped text", "practice": "c-p7",
     "what": B("Six paragraphs have been removed from a text; choose from seven (one extra). Follow **reference words**, time sequence and argument flow.",
               "Sáu đoạn bị lấy ra khỏi bài; chọn từ bảy đoạn (thừa một). Bám theo **từ quy chiếu**, trình tự thời gian và mạch lập luận.")},
    {"name": "Part 8 — Multiple matching", "practice": "c-p8",
     "what": B("Ten questions; match each to a section of the text (A–E). Questions are paraphrases, so scan for meaning, not words.",
               "Mười câu hỏi; nối mỗi câu với một phần của bài (A–E). Câu hỏi được diễn đạt lại nên cần quét theo ý, không theo từ.")}
  ]},
"listening": {
  "title": "C1 Advanced — Listening (4 parts, 30 questions, about 40 minutes)",
  "overview": B("Each recording is heard **twice**. Speakers use a range of accents. Part 1: three short extracts with two questions each. Part 2: a monologue with sentence completion. Part 3: an interview or discussion with multiple choice. Part 4: five short monologues with two matching tasks.",
                "Mỗi bản ghi được nghe **hai lần**. Người nói có nhiều giọng khác nhau. Phần 1: ba đoạn ngắn, mỗi đoạn hai câu hỏi. Phần 2: độc thoại, hoàn thành câu. Phần 3: phỏng vấn/thảo luận, trắc nghiệm. Phần 4: năm đoạn độc thoại ngắn với hai nhiệm vụ nối."),
  "format": {"head": ["Part", "Task", "Items"], "rows": [["1", "Multiple choice — 3 short extracts", "6"], ["2", "Sentence completion", "8"], ["3", "Multiple choice — long interview", "6"], ["4", "Multiple matching — 5 speakers, 2 tasks", "10"]]},
  "types": [
    {"name": "Part 1 — Short extracts", "practice": "c-l1", "what": B("Questions test feeling, attitude, opinion, agreement and purpose — listen to *how* things are said.", "Câu hỏi kiểm tra cảm xúc, thái độ, quan điểm, sự đồng tình và mục đích — chú ý *cách* nói.")},
    {"name": "Part 2 — Sentence completion", "practice": "c-l2", "what": B("Write the exact words you hear (1–3 words). The sentences paraphrase the talk, but the answer word is the speaker's word.", "Viết đúng từ nghe được (1–3 từ). Câu đề diễn đạt lại bài nói, nhưng từ điền là từ của người nói."), "traps": [B("A plausible word is mentioned first and then corrected.", "Một từ hợp lý được nói trước rồi bị sửa lại.")]},
    {"name": "Part 3 — Interview", "practice": "c-l3", "what": B("Long interview; questions focus on opinions and attitudes, often implied.", "Bài phỏng vấn dài; câu hỏi tập trung vào quan điểm, thái độ, thường được ngụ ý.")},
    {"name": "Part 4 — Multiple matching", "practice": "c-l4", "what": B("Five speakers; Task 1 and Task 2 each have 8 options (A–H). You can answer both tasks on the first or second listening.", "Năm người nói; Nhiệm vụ 1 và 2 mỗi nhiệm vụ có 8 lựa chọn (A–H). Có thể làm cả hai nhiệm vụ trong lần nghe thứ nhất hoặc thứ hai.")}
  ]},
"writing": {
  "title": "C1 Advanced — Writing (2 parts, 1 h 30 min, 220–260 words each)",
  "overview": B("**Part 1** is compulsory: an **essay** based on input notes — discuss two of three given points and say which is more important, giving reasons. **Part 2**: choose one of three tasks — **email/letter, proposal, report or review**.",
                "**Phần 1** bắt buộc: **bài luận** dựa trên ghi chú cho sẵn — bàn về hai trong ba ý và nêu ý nào quan trọng hơn, kèm lý do. **Phần 2**: chọn một trong ba đề — **email/thư, đề xuất (proposal), báo cáo (report) hoặc bài đánh giá (review)**."),
  "criteria": [
    {"name": "Content", "en": "All content is relevant and the target reader is fully informed.", "vi": "Mọi nội dung đều liên quan, người đọc mục tiêu được cung cấp đủ thông tin."},
    {"name": "Communicative Achievement", "en": "The conventions of the task type (register, layout, purpose) are used effectively to hold the reader's attention.", "vi": "Dùng hiệu quả quy ước của thể loại (văn phong, bố cục, mục đích) để giữ sự chú ý của người đọc."},
    {"name": "Organisation", "en": "Well organised and coherent, with a variety of cohesive devices and organisational patterns.", "vi": "Bố cục tốt, mạch lạc, đa dạng phương tiện liên kết và cách tổ chức ý."},
    {"name": "Language", "en": "A range of vocabulary, including less common lexis, and a range of simple and complex grammar used with control and flexibility.", "vi": "Vốn từ đa dạng, có từ ít phổ biến; ngữ pháp đơn giản và phức tạp được dùng chính xác, linh hoạt."}],
  "types": [
    {"name": "Essay (Part 1)", "what": B("Choose **two** of the three points, evaluate them, and conclude which is more important or effective. Neutral–formal register.", "Chọn **hai** trong ba ý, đánh giá và kết luận ý nào quan trọng/hiệu quả hơn. Văn phong trung tính – trang trọng.")},
    {"name": "Proposal / Report", "what": B("Use headings. A report describes and evaluates a past or current situation; a proposal recommends future action and tries to persuade.", "Dùng tiêu đề mục. Report mô tả và đánh giá tình hình đã/đang diễn ra; proposal đề xuất hành động trong tương lai và thuyết phục người đọc.")},
    {"name": "Review / Email or letter", "what": B("A review describes and evaluates (with a recommendation); an email/letter must match the relationship with the reader in register.", "Review mô tả, đánh giá và đưa khuyến nghị; email/thư phải có văn phong phù hợp với quan hệ với người đọc.")}
  ]},
"speaking": {
  "title": "C1 Advanced — Speaking (4 parts, 15 minutes, two candidates)",
  "overview": B("Part 1: interview (2 min). Part 2: long turn — compare two of three pictures for about **1 minute**, then comment briefly on your partner's pictures. Part 3: collaborative task — discuss a question with prompts for 2 minutes, then reach a decision in 1 minute. Part 4: discussion on related topics.",
                "Phần 1: phỏng vấn (2 phút). Phần 2: nói dài — so sánh hai trong ba bức tranh khoảng **1 phút**, rồi nhận xét ngắn về tranh của bạn thi cùng. Phần 3: nhiệm vụ hợp tác — thảo luận một câu hỏi với các gợi ý trong 2 phút, rồi đi đến quyết định trong 1 phút. Phần 4: thảo luận các chủ đề liên quan."),
  "criteria": [
    {"name": "Grammatical Resource", "en": "Range and control of simple and complex forms.", "vi": "Độ đa dạng và độ chính xác của cấu trúc đơn giản và phức tạp."},
    {"name": "Lexical Resource", "en": "Range of vocabulary to give and exchange views on unfamiliar topics.", "vi": "Vốn từ để trình bày và trao đổi quan điểm về chủ đề không quen thuộc."},
    {"name": "Discourse Management", "en": "Extended stretches of language, coherent and well organised, with relevant contributions.", "vi": "Nói được đoạn dài, mạch lạc, tổ chức tốt, nội dung liên quan."},
    {"name": "Pronunciation", "en": "Intelligibility, intonation, stress and individual sounds.", "vi": "Độ dễ hiểu, ngữ điệu, trọng âm và âm riêng lẻ."},
    {"name": "Interactive Communication", "en": "Initiating, responding, developing the interaction and negotiating towards an outcome.", "vi": "Mở lời, phản hồi, phát triển tương tác và thương lượng đi đến kết quả."}],
  "types": [
    {"name": "Part 2 — Comparing pictures", "what": B("Compare, then **speculate** about the questions above the pictures (*They might be feeling… It looks as if…*). Do not just describe.", "So sánh rồi **suy đoán** theo câu hỏi phía trên tranh (*They might be feeling… It looks as if…*). Đừng chỉ mô tả.")},
    {"name": "Part 3 — Collaborative task", "what": B("Interact: invite your partner's view, build on it, disagree politely, and work towards a decision.", "Tương tác: mời bạn nêu ý, phát triển ý của bạn, phản đối lịch sự và cùng đi tới quyết định.")}
  ]}
}}
json.dump(cam, open('/home/claude/ielts-c1-supham-studio/content/skills/cambridge.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('cam skills ok')
