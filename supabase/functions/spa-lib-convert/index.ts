// C1 STUDIO · Chuyển PDF đề (admin đăng) thành đề làm trên máy bằng Gemini.
// Chỉ tài khoản quản trị gọi được. Cần secret GEMINI_API_KEY (tùy chọn GEMINI_MODEL).
// Đầu vào: { pdf: base64 (chỉ các trang đề), skill: "listening"|"reading", exam, firstPage }
// Đầu ra: { test: { parts: [...] }, warnings: [...] } — KHÔNG chứa đáp án (đáp án do admin nhập riêng).
import { createClient } from "jsr:@supabase/supabase-js@2";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { ...CORS, "Content-Type": "application/json" } });

const GROUP = {
  type: "object",
  properties: {
    type: { type: "string", enum: ["gap", "mcq", "multi", "match", "tfng", "ynng"] },
    title: { type: "string" },
    instruction: { type: "string" },
    wordLimit: { type: "string" },
    stem: { type: "string" },
    page: { type: "integer" },
    needsImage: { type: "boolean" },
    options: { type: "array", items: { type: "object", properties: { key: { type: "string" }, text: { type: "string" } }, required: ["key", "text"] } },
    items: {
      type: "array",
      items: {
        type: "object",
        properties: {
          n: { type: "array", items: { type: "integer" } },
          q: { type: "string" },
          options: { type: "array", items: { type: "string" } },
        },
        required: ["n", "q"],
      },
    },
  },
  required: ["type", "instruction", "items"],
};
const SCHEMA = {
  type: "object",
  properties: {
    parts: {
      type: "array",
      items: {
        type: "object",
        properties: {
          title: { type: "string" },
          context: { type: "string" },
          subtitle: { type: "string" },
          paragraphs: { type: "array", items: { type: "object", properties: { label: { type: "string" }, text: { type: "string" } }, required: ["text"] } },
          groups: { type: "array", items: GROUP },
        },
        required: ["title", "groups"],
      },
    },
    warnings: { type: "array", items: { type: "string" } },
  },
  required: ["parts", "warnings"],
};

function prompt(skill: string, exam: string, firstPage: number) {
  return `You convert a scanned or digital English exam paper (${exam === "cambridge" ? "Cambridge English" : "IELTS"} ${skill}) into structured JSON for an online test player.
The attached PDF contains ONLY the question pages. Its first page is page ${firstPage} of the original book; report "page" using ORIGINAL page numbers (attached page 1 = ${firstPage}).

Rules:
- Transcribe text exactly as printed. Do not invent, summarise or answer anything. Do NOT include answers.
- ${skill === "listening" ? 'One element of "parts" per Part/Section (title like "Part 1 · Questions 1–10"). Put any short scene description in "context". No paragraphs.' : 'One element of "parts" per Reading Passage (title like "Reading Passage 1 · Questions 1–13"). Put the full passage text in "paragraphs", one object per paragraph, with "label" set to the paragraph letter (A, B, C…) only if the paper labels paragraphs. Put a passage subtitle/intro line in "subtitle".'}
- Each question block becomes a group. Types:
  gap = note/form/table/sentence/summary/flow-chart completion and short-answer questions. Each item's "q" is the line with the blank written as ________ (keep surrounding words). If the block has a heading (e.g. a form title) put it in "title". Put the "Write NO MORE THAN…/ONE WORD…" text in "wordLimit". For summary completion with a word box, use type "match" instead with the box words as options (keys A, B, C…).
  mcq = choose ONE letter; each item has "options" (the option texts WITHOUT the leading letter).
  multi = choose TWO/THREE letters for several question numbers at once; ONE item with "n" listing all those numbers (e.g. [21,22]) and "options".
  match = matching (headings, features, people, places on a map/plan, sentence endings, paragraph information…). Put the lettered/numbered list in group "options" (key + text; for headings use i, ii, iii… as keys; for "which paragraph" use A, B, C… with text "Paragraph A"). Each item is one question.
  tfng = TRUE/FALSE/NOT GIVEN statements. ynng = YES/NO/NOT GIVEN statements.
- "n" is always an array of the question number(s) printed on the paper.
- Set "page" to the original page number where the group's questions appear.
- If the group depends on a map, plan, diagram, picture or a table layout that text cannot show, set "needsImage": true (the player will show the original page) and still list every item.
- Every question number visible on these pages must appear exactly once.
- Add short English notes to "warnings" for anything unclear (unreadable text, missing numbers, unusual task types).`;
}

async function callGemini(key: string, parts: unknown[]) {
  const envModel = Deno.env.get("GEMINI_MODEL");
  let models = [envModel, "gemini-flash-latest", "gemini-2.5-flash"].filter(Boolean) as string[];
  let lastErr = "";
  for (let round = 0; round < 2; round++) {
    for (const m of models) {
      const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${m}:generateContent`, {
        method: "POST",
        headers: { "Content-Type": "application/json", "x-goog-api-key": key },
        body: JSON.stringify({
          contents: [{ role: "user", parts }],
          generationConfig: { temperature: 0.1, maxOutputTokens: 60000, responseMimeType: "application/json", responseSchema: SCHEMA },
        }),
      });
      if (r.ok) {
        const d = await r.json();
        const txt = d?.candidates?.[0]?.content?.parts?.map((p: any) => p.text || "").join("") || "";
        try { return { model: m, result: JSON.parse(txt) }; } catch { lastErr = `${m}: kết quả không đọc được (có thể đề quá dài)`; continue; }
      }
      lastErr = `${m}: ${r.status}`;
      if (r.status === 429 || r.status === 401 || r.status === 403) break;
    }
    if (round === 0) {
      const l = await fetch("https://generativelanguage.googleapis.com/v1beta/models?pageSize=200", { headers: { "x-goog-api-key": key } });
      if (!l.ok) break;
      const all = ((await l.json()).models || [])
        .filter((x: any) => (x.supportedGenerationMethods || []).includes("generateContent") && /flash|pro/.test(x.name) && !/image|tts|live|lite|embed/.test(x.name))
        .map((x: any) => x.name.replace("models/", ""));
      models = all.filter((x: string) => !models.includes(x)).slice(0, 4);
      if (!models.length) break;
    }
  }
  throw new Error(lastErr || "gemini failed");
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json(405, { error: "method" });
  const key = Deno.env.get("GEMINI_API_KEY");
  if (!key) return json(503, { error: "no_key", message: "Máy chủ chưa có khóa Gemini (GEMINI_API_KEY) trong Supabase → Edge Functions → Secrets." });
  const auth = req.headers.get("Authorization") || "";
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_ANON_KEY")!, { global: { headers: { Authorization: auth } } });
  const { data: u } = await sb.auth.getUser();
  if (!u?.user) return json(401, { error: "auth", message: "Hãy đăng nhập." });
  const { data: admin } = await sb.rpc("spa_is_admin");
  if (admin !== true) return json(403, { error: "forbidden", message: "Chỉ tài khoản quản trị dùng được chức năng này." });

  let b: any;
  try { b = await req.json(); } catch { return json(400, { error: "body", message: "Dữ liệu gửi lên không hợp lệ." }); }
  const skill = b.skill === "reading" ? "reading" : "listening";
  const exam = b.exam === "cambridge" ? "cambridge" : "ielts";
  const firstPage = Math.max(1, parseInt(b.firstPage, 10) || 1);
  if (typeof b.pdf !== "string" || b.pdf.length < 100) return json(400, { error: "pdf", message: "Thiếu file PDF." });
  if (b.pdf.length > 26_000_000) return json(413, { error: "big", message: "Các trang đề quá nặng (tối đa khoảng 19 MB). Hãy chọn ít trang hơn." });

  try {
    const { model, result } = await callGemini(key, [
      { text: prompt(skill, exam, firstPage) },
      { inline_data: { mime_type: "application/pdf", data: b.pdf } },
    ]);
    console.log(JSON.stringify({ fn: "spa-lib-convert", user: u.user.id, model, skill, parts: result?.parts?.length || 0 }));
    return json(200, { model, test: { parts: result.parts || [] }, warnings: result.warnings || [] });
  } catch (e) {
    console.error(JSON.stringify({ fn: "spa-lib-convert", user: u.user.id, error: String(e) }));
    return json(502, { error: "ai", message: "AI chưa chuyển được đề lúc này. Thử lại sau ít phút. (" + String((e as Error).message || e).slice(0, 120) + ")" });
  }
});
