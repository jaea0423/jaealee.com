// =====================================================================
// Supabase Edge Function: translate
// 상하이 가족여행 페이지(jaealee.com/family/trip/2027/shanghai/)의 번역 전용
//
// 하는 일: 한국어 문장을 받아 OpenAI(GPT)로 간체 중국어 + 병음을 만들어 돌려줌
//   요청  POST { "text": "이 근처에 약국 있나요?" }
//   응답  200  { "zh": "这附近有药店吗？", "pinyin": "zhè fùjìn yǒu yàodiàn ma?" }
//
// 왜 서버를 거치나: OpenAI 키를 웹페이지에 넣으면 누구나 소스 보기로 복사할 수 있음.
//                  키는 Supabase 비밀값(secret)에만 두고, 페이지는 이 함수만 부름.
//
// 남용 막기 (가족 암호 없이)
//   - 번역만 함: 지시문 고정 + 결과 형식(zh, pinyin) 고정 + 입력 300자 · 출력 400토큰 제한
//   - 허용 주소(jaealee.com)에서 온 요청만 받음
//   - 횟수 제한: 같은 접속(IP) 10분 20회 · 하루 150회, 전체 하루 1,500회 (translate_log 표로 셈)
//   - OpenAI 키 자체에 월 $5 한도 · 60일 만료
//   - 모든 요청을 translate_log에 남김 (IP는 해시로만) → 여행 뒤 이상한 사용이 있었는지 확인
//
// 필요한 비밀값 (대시보드 Edge Functions > Secrets)
//   OPENAI_API_KEY  (필수) 이 페이지 전용으로 새로 만든 OpenAI 키
//   OPENAI_MODEL    (선택) 기본값 gpt-6-luna (가장 저렴하고 빠른 모델)
//   FAMILY_CODE     (선택) 설정하면 x-family-code 헤더가 맞아야만 번역 (지금은 안 씀)
//   SUPABASE_URL · SUPABASE_SERVICE_ROLE_KEY 는 Supabase가 자동으로 넣어 줌 (기록 표 쓰기용)
//
// 배포: 대시보드에서 이 코드를 함수 이름 translate로 배포하고, 함수 설정의 'Verify JWT'는 끔
//       (car-contact 함수와 같은 방식)
// 기록 표 만들기: supabase/functions/translate/translate_log.sql 을 SQL Editor에서 한 번 실행
// =====================================================================

import { createClient } from "jsr:@supabase/supabase-js@2";

// 브라우저에서 호출을 허용할 주소. 다른 사이트의 페이지가 이 함수를 쓰지 못하게 제한
// (단, 브라우저 밖 도구는 Origin을 속일 수 있으므로 횟수 제한과 OpenAI 키 한도가 함께 막음)
const ALLOWED_ORIGINS = ["https://jaealee.com", "https://www.jaealee.com"];
const MAX_LEN = 300; // 한 번에 번역할 최대 글자 수 → 긴 글로 사용량을 많이 쓰는 것 방지
const LIMIT_IP_10MIN = 20, LIMIT_IP_DAY = 150, LIMIT_ALL_DAY = 1500;   // 횟수 제한

// 기록 표(translate_log)에 쓰는 관리자 연결. 페이지에는 이 키가 없음
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, {
  auth: { persistSession: false },
});

// IP는 그대로 저장하지 않고 해시 앞 16자리만 (같은 사람인지 구분용)
async function ipHash(req: Request) {
  const ip = (req.headers.get("x-forwarded-for") ?? "").split(",")[0].trim() || "unknown";
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode("shanghai2027:" + ip));
  return [...new Uint8Array(buf)].slice(0, 8).map((b) => b.toString(16).padStart(2, "0")).join("");
}

// 기록 실패가 번역을 막지 않게, 오류는 로그에만
async function log(ip_hash: string, origin: string | null, chars: number, status: string) {
  const { error } = await db.from("translate_log").insert({ ip_hash, origin, chars, status });
  if (error) console.error("log failed", error.message);
}

// 기간 안의 요청 수 (ip_hash가 없으면 전체)
async function countSince(minutes: number, ip_hash?: string) {
  let q = db.from("translate_log").select("id", { count: "exact", head: true })
    .gte("created_at", new Date(Date.now() - minutes * 60_000).toISOString());
  if (ip_hash) q = q.eq("ip_hash", ip_hash);
  const { count, error } = await q;
  if (error) { console.error("count failed", error.message); return 0; }   // 셀 수 없으면 막지 않음
  return count ?? 0;
}

function cors(origin: string | null) {
  const allow = origin && ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0];
  return {
    "Access-Control-Allow-Origin": allow,
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-family-code",
    "Vary": "Origin",
  };
}

function json(body: unknown, status: number, origin: string | null) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { ...cors(origin), "Content-Type": "application/json; charset=utf-8" },
  });
}

Deno.serve(async (req) => {
  const origin = req.headers.get("origin");

  // 브라우저가 본 요청 전에 보내는 사전 확인(preflight) 요청
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors(origin) });
  if (req.method !== "POST") return json({ error: "POST만 가능" }, 405, origin);

  const ip = await ipHash(req);

  // 허용 주소에서 온 요청만 (브라우저는 Origin을 속일 수 없음)
  if (!origin || !ALLOWED_ORIGINS.includes(origin)) {
    await log(ip, origin, 0, "bad_origin");
    return json({ error: "허용되지 않은 주소" }, 403, origin);
  }

  // 가족 암호 확인 (FAMILY_CODE를 설정한 경우에만)
  const familyCode = Deno.env.get("FAMILY_CODE");
  if (familyCode && req.headers.get("x-family-code") !== familyCode) {
    return json({ error: "가족 암호가 맞지 않습니다" }, 403, origin);
  }

  // 입력 검사
  let text = "";
  try {
    text = String((await req.json()).text ?? "").trim();
  } catch {
    return json({ error: "잘못된 요청 형식" }, 400, origin);
  }
  if (!text) return json({ error: "번역할 문장이 없습니다" }, 400, origin);
  if (text.length > MAX_LEN) return json({ error: `${MAX_LEN}자 이하로 입력해 주세요` }, 400, origin);

  // 횟수 제한 (같은 접속 10분 · 하루, 전체 하루)
  const [ip10, ipDay, allDay] = await Promise.all([countSince(10, ip), countSince(1440, ip), countSince(1440)]);
  if (ip10 >= LIMIT_IP_10MIN || ipDay >= LIMIT_IP_DAY || allDay >= LIMIT_ALL_DAY) {
    await log(ip, origin, text.length, "limited");
    return json({ error: "잠시 후 다시 시도해 주세요 (사용 횟수 제한)" }, 429, origin);
  }

  const key = Deno.env.get("OPENAI_API_KEY");
  if (!key) return json({ error: "서버에 OPENAI_API_KEY가 설정되지 않았습니다" }, 500, origin);
  const model = Deno.env.get("OPENAI_MODEL") ?? "gpt-6-luna";

  // Responses API + 구조화 출력(json_schema) → 중국어와 병음을 따로 받음
  const body = {
    model,
    reasoning: { effort: "none" }, // 번역은 생각할 필요가 적어 가장 빠르게
    max_output_tokens: 400,
    input: [
      {
        role: "system",
        content:
          "한국어를 중국 본토(상하이)에서 자연스럽게 쓰는 간체 중국어로 번역한다. " +
          "여행 중 현지인에게 말하거나 화면으로 보여주는 상황이니 짧고 공손하게. " +
          "pinyin은 성조 부호를 붙이고 단어 단위로 띄어 쓴다. 번역 외의 말은 덧붙이지 않는다.",
      },
      { role: "user", content: text },
    ],
    text: {
      format: {
        type: "json_schema",
        name: "translation",
        strict: true,
        schema: {
          type: "object",
          properties: { zh: { type: "string" }, pinyin: { type: "string" } },
          required: ["zh", "pinyin"],
          additionalProperties: false,
        },
      },
    },
  };

  try {
    const res = await fetch("https://api.openai.com/v1/responses", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Authorization": `Bearer ${key}` },
      body: JSON.stringify(body),
    });
    const data = await res.json();
    if (!res.ok) {
      // OpenAI 쪽 오류 내용은 서버 로그에만 남기고, 페이지에는 간단히 전달 (키 관련 정보 노출 방지)
      console.error("OpenAI error", res.status, JSON.stringify(data));
      await log(ip, origin, text.length, "openai_" + res.status);
      return json({ error: res.status === 429 ? "사용량 한도 초과, 잠시 후 다시" : "번역 서버 오류" }, 502, origin);
    }
    // 응답 output 중 message → output_text 를 찾아 JSON으로 읽음
    const msg = (data.output ?? []).find((o: { type: string }) => o.type === "message");
    const part = (msg?.content ?? []).find((c: { type: string }) => c.type === "output_text");
    const out = JSON.parse(part?.text ?? "{}");
    if (!out.zh) throw new Error("빈 응답");
    await log(ip, origin, text.length, "ok");
    return json({ zh: out.zh, pinyin: out.pinyin ?? "" }, 200, origin);
  } catch (e) {
    console.error("translate failed", e);
    await log(ip, origin, text.length, "error");
    return json({ error: "번역 실패" }, 500, origin);
  }
});
