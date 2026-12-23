import { BolnaWebCall } from "https://cdn.jsdelivr.net/npm/@bolna/web-call/+esm";

document.documentElement.classList.add("js");
const AGENT_ID = "7cbab7e2-6249-44fe-bec8-3a2cee872f4e";
const PUBLIC_KEY = "pk_a81b6c8fae69d07e8af9c1e00e9280b6"; // public widget key: can only start web calls from this site
const $ = (s) => document.querySelector(s);
const stage = $(".stage"), stateEl = $("#state"), runEl = $("#run"), timeEl = $("#elapsed");
const startBtn = $("#start"), endBtn = $("#end"), muteBtn = $("#mute"), feed = $("#feed"), lock = $(".lock"), tagState = $("#tag-state");
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

const labels = { idle: "standby", connecting: "acquiring line", ringing: "acquiring line", active: "contact established", ended: "contact closed", error: "signal lost" };
let level = 0, target = 0, t0 = 0, timer = 0;

function setState(s) {
  stage.dataset.s = s; stateEl.dataset.s = s;
  stateEl.textContent = labels[s] || s; tagState.textContent = labels[s] || s;
  const live = s === "connecting" || s === "ringing" || s === "active";
  startBtn.hidden = live; endBtn.hidden = !live; muteBtn.hidden = s !== "active";
  if (s === "active" && !timer) { t0 = Date.now(); timer = setInterval(tick, 500); }
  if (!live) { clearInterval(timer); timer = 0; target = 0; }
}
function tick() { const s = Math.floor((Date.now() - t0) / 1000); timeEl.textContent = String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); }

const call = new BolnaWebCall({ publicKey: PUBLIC_KEY, agentId: AGENT_ID, transcript: "interim" });
call.on("state-change", (s) => { setState(s); const id = call.getRunId(); if (id) runEl.textContent = id.slice(0, 8); });
call.on("volume-level", (v) => { target = v; });
call.on("error", (e) => { setState("error"); stateEl.textContent = e && e.code === "microphone_denied" ? "microphone blocked" : e && e.code === "at_capacity" ? "all lines busy" : "signal lost"; });
call.on("transcript", () => {
  const lines = call.getTranscript();
  if (!lines.length) return;
  feed.replaceChildren(...lines.slice(-14).map((l) => {
    const li = document.createElement("li"); li.dataset.role = l.role; li.dataset.interim = String(!!l.interim);
    const who = document.createElement("span"); who.className = "who"; who.textContent = l.role === "assistant" ? "riya" : "passenger";
    const tx = document.createElement("span"); tx.textContent = l.text || "";
    li.append(who, tx); return li;
  }));
  feed.scrollTop = feed.scrollHeight;
});

startBtn.addEventListener("click", async () => {
  feed.replaceChildren(Object.assign(document.createElement("li"), { className: "empty", textContent: "line open. say your PNR and last name." }));
  setState("connecting");
  try { await call.start(); } catch (e) { setState("error"); }
});
endBtn.addEventListener("click", () => call.stop());
muteBtn.addEventListener("click", () => { const m = !call.isMuted(); call.setMuted(m); muteBtn.textContent = m ? "unmute" : "mute"; muteBtn.setAttribute("aria-pressed", String(m)); });

/* voice rings */
const cv = $("#voice"), ctx = cv.getContext("2d");
function fit() { const r = cv.getBoundingClientRect(), d = devicePixelRatio || 1; cv.width = r.width * d; cv.height = r.height * d; ctx.setTransform(d, 0, 0, d, 0, 0); }
addEventListener("resize", fit); fit();
new ResizeObserver(() => { fit(); if (reduce) draw(performance.now()); }).observe(cv);
const css = getComputedStyle(document.documentElement);
const cSignal = css.getPropertyValue("--c-signal").trim(), cHi = css.getPropertyValue("--c-indigo-hi").trim(), cRule = css.getPropertyValue("--c-rule-2").trim();
function draw(t) {
  level += (target - level) * 0.18;
  const w = cv.clientWidth, h = cv.clientHeight, cx = w / 2, cy = h / 2, base = lock.offsetWidth * 0.34;
  ctx.clearRect(0, 0, w, h);
  const active = stage.dataset.s === "active", N = 96;
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2 - Math.PI / 2;
    const n = Math.sin(i * 0.9 + t * 0.003) * 0.5 + Math.sin(i * 0.37 - t * 0.002) * 0.5;
    const amp = active ? 4 + level * base * 0.55 * (0.55 + 0.45 * Math.abs(n)) : 3 + 3 * Math.abs(n);
    ctx.strokeStyle = active && level > 0.04 ? cSignal : cRule; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * base, cy + Math.sin(a) * base); ctx.lineTo(cx + Math.cos(a) * (base + amp), cy + Math.sin(a) * (base + amp)); ctx.stroke();
  }
  ctx.strokeStyle = cHi; ctx.lineWidth = 1; ctx.beginPath(); ctx.arc(cx, cy, base - 10, 0, Math.PI * 2); ctx.stroke();
  ctx.fillStyle = cHi; const R = base * 1.36, a0 = t * 0.0002;
  for (let k = 0; k < 120; k++) { const a = a0 + (k / 150) * Math.PI * 2; ctx.fillRect(cx + Math.cos(a) * R - 1, cy + Math.sin(a) * R - 1, 2, 2); }
  lock.style.setProperty("--lock", String(1 + level * 0.12));
  if (!reduce) requestAnimationFrame(draw);
}
requestAnimationFrame(draw);
setState("idle");
