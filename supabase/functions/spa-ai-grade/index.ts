// C1 STUDIO · AI chấm bài Viết / Nói bằng Gemini.
// Cần secret GEMINI_API_KEY (tùy chọn GEMINI_MODEL) trong Supabase → Edge Functions → Secrets.
import { createClient } from "jsr:@supabase/supabase-js@2";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (status: number, body: unknown) =>
  new Response(JSON.stringify(body), { status, headers: { ...CORS, "Content-Type": "application/json" } });

const CRIT: Record<string, string[]> = {
  "ielts-writing": ["Task Achievement / Response", "Coherence & Cohesion", "Lexical Resource", "Grammatical Range & Accuracy"],
  "ielts-speaking": ["Fluency & Coherence", "Lexical Resource", "Grammatical Range & Accuracy", "Pronunciation"],
  "cambridge-writing": ["Content", "Communicative Achievement", "Organisation", "Language"],
  "cambridge-speaking": ["Grammatical Resource", "Lexical Resource", "Discourse Management", "Pronunciation"],
};

function buildPrompt(b: any) {
  const exam = b.exam === "cambridge" ? "cambridge" : "ielts";
  const kind = b.kind === "speaking" ? "speaking" : "writing";
  const crit = CRIT[`${exam}-${kind}`];
  const scale = exam === "ielts"
    ? "IELTS band scale 0–9 in steps of 0.5 for each criterion and overall (for Writing Task 1+2 the app combines tasks itself; just grade this one task)"
    : "Cambridge C1 Advanced assessment scale 0–5 (whole numbers) for each criterion; overall = average rounded to 0.5";
  return `You are a strict, fair certified ${exam === "ielts" ? "IELTS" : "Cambridge C1 Advanced"} examiner.
Grade the candidate's ${kind} response below using the official public descriptors. Use the ${scale}.
Criteria, in this exact order: ${crit.join("; ")}.
Do NOT inflate scores. Responses under the word minimum or off-topic must be penalised as the descriptors require.
${kind === "speaking" ? "The candidate's answer is in the attached audio. Judge pronunciation and fluency from the audio itself and include a short transcript." : ""}
Write comments in Vietnamese (clear, encouraging, specific), keep quoted English examples in English.
Return 3 to 6 of the most important, concrete language errors taken verbatim from the response (wrong = exact text, right = corrected text, why = short Vietnamese explanation). If there are no real errors, return an empty list.

TASK: ${String(b.taskTitle || "").slice(0, 200)}
QUESTION / PROMPT:
${String(b.prompt || "").slice(0, 3000)}
${b.minWords ? `Minimum words: ${b.minWords}` : ""}
${kind === "writing" ? `CANDIDATE RESPONSE:\n${String(b.text || "").slice(0, 8000)}` : ""}`;
}

const SCHEMA = {
  type: "object",
  properties: {
    overall: { type: "number" },
    criteria: { type: "array", items: { type: "object", properties: { name: { type: "string" }, score: { type: "number" }, comment: { type: "string" } }, required: ["name", "score", "comment"] } },
    strengths: { type: "array", items: { type: "string" } },
    errors: { type: "array", items: { type: "object", properties: { wrong: { type: "string" }, right: { type: "string" }, why: { type: "string" } }, required: ["wrong", "right", "why"] } },
    next_steps: { type: "array", items: { type: "string" } },
    transcript: { type: "string" },
  },
  required: ["overall", "criteria", "strengths", "errors", "next_steps"],
};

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
          generationConfig: { temperature: 0.2, responseMimeType: "application/json", responseSchema: SCHEMA },
        }),
      });
      if (r.ok) {
        const d = await r.json();
        const txt = d?.candidates?.[0]?.content?.parts?.map((p: any) => p.text || "").join("") || "";
        try { return { model: m, result: JSON.parse(txt) }; } catch { lastErr = "bad json"; continue; }
      }
      lastErr = `${m}: ${r.status}`;
      if (r.status === 429 || r.status === 401 || r.status === 403) break;
    }
    if (round === 0) {
      // Tự tìm model flash còn dùng được
      const l = await fetch("https://generativelanguage.googleapis.com/v1beta/models?pageSize=200", { headers: { "x-goog-api-key": key } });
      if (!l.ok) break;
      const all = ((await l.json()).models || [])
        .filter((x: any) => (x.supportedGenerationMethods || []).includes("generateContent") && /flash/.test(x.name) && !/image|tts|live|lite/.test(x.name))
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
  if (!key) return json(503, { error: "no_key", message: "Máy chủ chưa có khóa Gemini (GEMINI_API_KEY)." });
  const auth = req.headers.get("Authorization") || "";
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_ANON_KEY")!, { global: { headers: { Authorization: auth } } });
  const { data: u } = await sb.auth.getUser();
  if (!u?.user) return json(401, { error: "auth", message: "Hãy đăng nhập để dùng AI chấm bài." });

  let b: any;
  try { b = await req.json(); } catch { return json(400, { error: "body" }); }
  const kind = b.kind === "speaking" ? "speaking" : "writing";
  if (kind === "writing") {
    const words = String(b.text || "").trim().split(/\s+/).filter(Boolean).length;
    if (words < 20) return json(400, { error: "short", message: "Bài quá ngắn (dưới 20 từ) để AI chấm." });
  } else {
    if (!b.audio || typeof b.audio !== "string") return json(400, { error: "audio", message: "Chưa có bản ghi âm." });
    if (b.audio.length > 8_000_000) return json(413, { error: "big", message: "Bản ghi quá dài (tối đa khoảng 4 phút)." });
  }

  const { data: left, error: qe } = await sb.rpc("spa_ai_quota_left");
  if (qe) return json(500, { error: "quota", message: "Không kiểm tra được lượt chấm." });
  if ((left ?? 0) <= 0) return json(429, { error: "quota", message: "Bạn đã dùng hết 10 lượt chấm AI hôm nay. Mai quay lại nhé!" });

  const parts: unknown[] = [{ text: buildPrompt(b) }];
  if (kind === "speaking") parts.push({ inline_data: { mime_type: String(b.mime || "audio/webm").split(";")[0], data: b.audio } });

  try {
    const { model, result } = await callGemini(key, parts);
    const { data: remaining } = await sb.rpc("spa_ai_take_quota");
    return json(200, { ...result, model, remaining });
  } catch (e) {
    console.error("gemini", String(e));
    return json(502, { error: "ai", message: "AI đang bận hoặc lỗi, chưa trừ lượt. Thử lại sau ít phút." });
  }
});
