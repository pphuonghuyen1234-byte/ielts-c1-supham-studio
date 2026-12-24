// C1 STUDIO · Cửa nhận nội dung từ đội AI agent (GitHub Actions) vào hàng chờ duyệt.
// Xác thực bằng mã OIDC của GitHub Actions: chỉ nhận từ kho pphuonghuyen1234-byte/ielts-c1-supham-studio,
// nhánh main, tác vụ .github/workflows/ai-team.yml. Không cần khóa bí mật dùng chung.
// GET  → danh sách tiêu đề đã có (để agent tránh trùng). POST → thêm 1 mục trạng thái "pending".
import { createClient } from "jsr:@supabase/supabase-js@2";
import { createRemoteJWKSet, jwtVerify } from "npm:jose@5.9.6";

const REPO = "pphuonghuyen1234-byte/ielts-c1-supham-studio";
const JWKS = createRemoteJWKSet(new URL("https://token.actions.githubusercontent.com/.well-known/jwks"));
async function fromOurWorkflow(req: Request) {
  const t = (req.headers.get("authorization") || "").replace(/^Bearer\s+/i, "");
  if (!t) return false;
  try {
    const { payload } = await jwtVerify(t, JWKS, { issuer: "https://token.actions.githubusercontent.com", audience: "c1-studio-queue" });
    return payload.repository === REPO && payload.ref === "refs/heads/main" &&
      String(payload.job_workflow_ref || "").startsWith(`${REPO}/.github/workflows/ai-team.yml@`);
  } catch { return false; }
}

const json = (status: number, body: unknown) => new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });

function serviceKey() {
  const legacy = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY");
  if (legacy) return legacy;
  try { const m = JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") || "{}"); return m.default || Object.values(m)[0] || ""; } catch { return ""; }
}

Deno.serve(async (req) => {
  if (!(await fromOurWorkflow(req))) return json(401, { error: "unauthorized" });
  const key = serviceKey();
  if (!key) { console.error("no service key in env"); return json(500, { error: "config", message: "no service key" }); }
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, key, { auth: { persistSession: false, autoRefreshToken: false } });

  if (req.method === "GET") {
    const { data, error } = await sb.from("spa_content_queue").select("kind,title,target,status").order("created_at", { ascending: false }).limit(1000);
    if (error) { console.error("select", error.message); return json(500, { error: "db", message: error.message }); }
    return json(200, { items: data });
  }
  if (req.method !== "POST") return json(405, { error: "method" });

  const raw = await req.text();
  if (raw.length > 600_000) return json(413, { error: "too_big" });
  let b: any; try { b = JSON.parse(raw); } catch { return json(400, { error: "body" }); }
  if (!["chapter", "scenario"].includes(b.kind)) return json(400, { error: "kind" });
  if (typeof b.title !== "string" || !b.title.trim() || b.title.length > 300) return json(400, { error: "title" });
  if (!b.payload || typeof b.payload !== "object" || Array.isArray(b.payload)) return json(400, { error: "payload" });
  const row = {
    kind: b.kind, title: b.title.trim(), target: b.target && typeof b.target === "object" ? b.target : {},
    payload: b.payload, sources: Array.isArray(b.sources) ? b.sources.slice(0, 40) : [],
    review: b.review && typeof b.review === "object" ? b.review : {}, agent_log: Array.isArray(b.agent_log) ? b.agent_log.slice(0, 60) : [],
    status: "pending",
  };
  const { data, error } = await sb.from("spa_content_queue").insert(row).select("id").single();
  if (error) { console.error("insert", error.message); return json(500, { error: "db", message: error.message }); }
  console.log(JSON.stringify({ fn: "spa-queue-ingest", id: data.id, kind: row.kind }));
  return json(200, { id: data.id });
});
