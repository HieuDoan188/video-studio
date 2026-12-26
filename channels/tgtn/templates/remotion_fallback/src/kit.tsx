// Bộ dựng dùng chung cho kênh "Thế giới tự nhiên" (Remotion). Mọi chuyển động neo theo frame.
import React from "react";
import {
  AbsoluteFill, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, random, Easing,
} from "remotion";

export const FPS = 30;
export const OFFSET = 0.5; // giây: lời đọc bắt đầu sau tiếng mở màn

export type Word = { t: number; d: number; w: string; s?: string }; // s = nhãn nhân vật đang nói
export type Line = { scene: number; start: number; end: number; text: string; words: Word[] };
export type Timing = { duration: number; scenes: { start: number; end: number }[]; lines: Line[] };

// ---------- phông chữ (có dấu tiếng Việt) ----------
export const FontFace: React.FC = () => (
  <style>{`
  @font-face{font-family:'MS';src:url('${staticFile("Montserrat.ttf")}') format('truetype');font-weight:100 900;}
  @font-face{font-family:'IN';src:url('${staticFile("Inter.otf")}') format('opentype');font-weight:600;}
  `}</style>
);

// ---------- bố cục theo khổ ----------
export type Lay = {
  W: number; H: number; v: boolean;
  kicker: [number, number]; steps: { x: number; y: number; w: number };
  head: { x: number; y: number; size: number; w: number };
  box: { x: number; y: number; w: number; h: number }; // vùng hình chính
  cap: { y: number; size: number; w: number };
};
export const layout = (W: number, H: number): Lay =>
  H > W
    ? { // 9:16 — tránh 20% trên & 25% dưới (giao diện app che)
        W, H, v: true, kicker: [540, 300], steps: { x: 60, y: 340, w: 960 },
        head: { x: 540, y: 520, size: 66, w: 960 },
        box: { x: 40, y: 600, w: 1000, h: 600 },
        cap: { y: 1350, size: 66, w: 960 },
      }
    : {
        W, H, v: false, kicker: [70, 70], steps: { x: 1000, y: 40, w: 880 },
        head: { x: 960, y: 175, size: 58, w: 1500 },
        box: { x: 210, y: 220, w: 1500, h: 620 },
        cap: { y: 965, size: 50, w: 1500 },
      };

// ---------- thời gian ----------
export const makeT = (T: Timing) => {
  const L = (i: number) => (T.lines[i].start + OFFSET) * FPS; // frame bắt đầu câu i (chỉ số toàn cục)
  const E = (i: number) => (T.lines[i].end + OFFSET) * FPS;
  const S = (s: number) => (T.scenes[s].start + (s ? OFFSET : 0)) * FPS;
  const SE = (s: number) => (T.scenes[s].end + OFFSET) * FPS;
  // frame lúc đọc tới chữ chứa `needle` trong câu i
  const W = (i: number, needle: string, nth = 0) => {
    const ws = T.lines[i].words.filter((w) => w.w.toLowerCase().includes(needle.toLowerCase()));
    const w = ws[Math.min(nth, ws.length - 1)];
    return w ? (w.t + OFFSET) * FPS : L(i);
  };
  return { L, E, S, SE, W };
};

export const ease = (f: number, a: number, b: number, from = 0, to = 1) =>
  interpolate(f, [a, b], [from, to], {
    extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.bezier(0.22, 1, 0.36, 1),
  });
export const pop = (f: number, at: number, fps = FPS) =>
  spring({ frame: f - at, fps, config: { damping: 12, stiffness: 160, mass: 0.6 } });

// ---------- nền trời đêm ----------
export const Sky: React.FC<{ accent?: string }> = ({ accent = "#3b2a7a" }) => {
  const f = useCurrentFrame();
  const { width: W, height: H } = useVideoConfig();
  const stars = Array.from({ length: 90 }, (_, i) => ({
    x: random(`sx${i}`) * W, y: random(`sy${i}`) * H, r: 0.8 + random(`sr${i}`) * 2.2, p: random(`sp${i}`) * 6.28,
  }));
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 30%, ${accent} 0%, #141a3d 45%, #070a1c 100%)` }}>
      <svg width={W} height={H}>
        {stars.map((s, i) => (
          <circle key={i} cx={s.x} cy={s.y} r={s.r} fill="#fff"
            opacity={0.25 + 0.35 * (0.5 + 0.5 * Math.sin(f / 18 + s.p))} />
        ))}
      </svg>
    </AbsoluteFill>
  );
};

// ---------- pháo hoa ----------
export const Burst: React.FC<{
  cx: number; cy: number; at: number; R?: number; colors?: string[]; n?: number; seed?: string; pre?: number;
}> = ({ cx, cy, at, R = 260, colors = ["#ffd166", "#ff5d8f", "#7bdff2"], n = 64, seed = "b", pre = 0 }) => {
  const f = useCurrentFrame();
  const age = (f - at) / FPS + pre; // pre>0: khung đầu đã nở dở (kiểu "đang tạm dừng")
  if (age < 0 || age > 3.2) return null;
  const parts = Array.from({ length: n }, (_, i) => {
    const a = (i / n) * Math.PI * 2 + random(`${seed}a${i}`) * 0.12;
    const sp = 0.75 + random(`${seed}s${i}`) * 0.35;
    return { a, sp, c: colors[i % colors.length] };
  });
  const pos = (t: number, p: { a: number; sp: number }) => {
    const r = R * p.sp * (1 - Math.exp(-3.2 * t));
    return [cx + Math.cos(p.a) * r, cy + Math.sin(p.a) * r + 70 * t * t];
  };
  const fade = interpolate(age, [0, 0.15, 1.6, 3.2], [0, 1, 0.85, 0], { extrapolateRight: "clamp" });
  const flash = interpolate(age, [0, 0.08, 0.5], [0, 1, 0], { extrapolateRight: "clamp" });
  return (
    <g>
      <circle cx={cx} cy={cy} r={R * 0.55} fill="#fff6d8" opacity={flash * 0.55} />
      {parts.map((p, i) => {
        const [x, y] = pos(age, p);
        const [x0, y0] = pos(Math.max(0, age - 0.22), p);
        return (
          <g key={i} opacity={fade}>
            <line x1={x0} y1={y0} x2={x} y2={y} stroke={p.c} strokeWidth={5} strokeLinecap="round" opacity={0.55} />
            <circle cx={x} cy={y} r={6} fill={p.c} />
          </g>
        );
      })}
    </g>
  );
};

// ---------- chữ ----------
export const T: React.FC<{
  x: number; y: number; size: number; children: React.ReactNode; color?: string; w?: number;
  weight?: number; align?: "center" | "left" | "right"; op?: number; scale?: number; font?: string; stroke?: boolean;
}> = ({ x, y, size, children, color = "#fff", w = 900, weight = 800, align = "center", op = 1, scale = 1, font = "MS", stroke }) => (
  <div style={{
    position: "absolute", left: align === "center" ? x - w / 2 : align === "left" ? x : x - w, top: y - size * 0.62,
    width: w, textAlign: align, fontFamily: font, fontWeight: weight, fontSize: size, lineHeight: 1.18,
    color, opacity: op, transform: `scale(${scale})`, transformOrigin: "center",
    textShadow: stroke ? "0 4px 0 rgba(0,0,0,.55), 0 0 18px rgba(0,0,0,.6)" : "0 3px 12px rgba(0,0,0,.45)",
  }}>{children}</div>
);

// tiêu đề cảnh đổi theo câu đang đọc
export const Heading: React.FC<{ lay: Lay; seq: [number, string][] }> = ({ lay, seq }) => {
  const f = useCurrentFrame();
  let cur = -1;
  seq.forEach(([at], i) => { if (f >= at) cur = i; });
  if (cur < 0) return null;
  const [at, txt] = seq[cur];
  const k = ease(f, at, at + 10);
  return <T x={lay.head.x} y={lay.head.y + (1 - k) * 24} size={lay.head.size} w={lay.head.w} op={k} color="#fff">{txt}</T>;
};

// nhãn chủ đề (đổi theo tập)
export const Kicker: React.FC<{ lay: Lay; text: string; color: string }> = ({ lay, text, color }) => (
  <div style={{
    position: "absolute", left: lay.v ? lay.kicker[0] - 400 : lay.kicker[0], top: lay.kicker[1] - 24, width: lay.v ? 800 : 900,
    textAlign: lay.v ? "center" : "left", fontFamily: "MS", fontWeight: 800, fontSize: lay.v ? 30 : 28, letterSpacing: 4, color,
  }}>{text}</div>
);

// thanh 4 bước của chuỗi nhân quả
export const Steps: React.FC<{ lay: Lay; steps: [string, number][]; color: string }> = ({ lay, steps, color }) => {
  const f = useCurrentFrame();
  const n = steps.length, gap = 12, w = (lay.steps.w - gap * (n - 1)) / n;
  let cur = -1;
  steps.forEach(([, at], i) => { if (f >= at) cur = i; });
  return (
    <>
      {steps.map(([lab, at], i) => {
        const on = f >= at, now = i === cur;
        const k = ease(f, at, at + 12);
        return (
          <div key={i} style={{
            position: "absolute", left: lay.steps.x + i * (w + gap), top: lay.steps.y, width: w, height: lay.v ? 100 : 78,
            borderRadius: 18, background: on ? (now ? color : `${color}55`) : "rgba(255,255,255,.08)",
            border: `2px solid ${on ? color : "rgba(255,255,255,.18)"}`, transform: `scale(${now ? 1 + 0.06 * k : 1})`,
            display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center", padding: "0 8px",
            fontFamily: "MS", fontWeight: 800, fontSize: lay.v ? 27 : 23, lineHeight: 1.1,
            color: on ? (now ? "#10132b" : "#fff") : "rgba(255,255,255,.45)",
          }}>
            <span style={{ opacity: 0.8, marginRight: 6 }}>{i + 1}</span>{lab}
          </div>
        );
      })}
    </>
  );
};

// ---------- phụ đề từng chữ kiểu TikTok ----------
type Page = { start: number; end: number; words: Word[] };
export const buildPages = (T0: Timing, maxWords = 5): Page[] => {
  // tách theo dấu câu và người nói, rồi chia đều để không rớt một chữ lẻ
  const pages: Page[] = [];
  T0.lines.forEach((ln) => {
    const ph: Word[][] = []; let cur: Word[] = [];
    ln.words.forEach((w, j) => { cur.push(w); const nx = ln.words[j + 1]; if (!nx || nx.s !== w.s || /[,.:!?…]$/.test(w.w)) { ph.push(cur); cur = []; } });
    const mg: Word[][] = [];
    ph.forEach((p) => { const l = mg[mg.length - 1]; if (l && l[0].s === p[0].s && (l.length === 1 || p.length === 1) && l.length + p.length <= maxWords) l.push(...p); else mg.push([...p]); });
    mg.forEach((p) => { const n = Math.ceil(p.length / maxWords); let i = 0; for (let k = 0; k < n; k++) { const m = Math.ceil((p.length - i) / (n - k)); const q = p.slice(i, i + m); i += m; pages.push({ start: q[0].t, end: q[q.length - 1].t + q[q.length - 1].d, words: q }); } });
  });
  return pages;
};
export const Captions: React.FC<{ lay: Lay; pages: Page[]; hi?: string }> = ({ lay, pages, hi = "#ffd166" }) => {
  const f = useCurrentFrame();
  const t = f / FPS - OFFSET;
  const p = pages.find((pg, i) => t >= pg.start - 0.05 && t < (pages[i + 1] ? Math.min(pages[i + 1].start - 0.05, pg.end + 0.6) : pg.end + 0.6));
  if (!p) return null;
  const k = ease(t * FPS, (p.start - 0.05) * FPS, (p.start + 0.12) * FPS);
  return (
    <div style={{
      position: "absolute", left: (lay.W - lay.cap.w) / 2, top: lay.cap.y - lay.cap.size, width: lay.cap.w, textAlign: "center",
      fontFamily: "MS", fontWeight: 900, fontSize: lay.cap.size, lineHeight: 1.2, transform: `translateY(${(1 - k) * 14}px)`, opacity: k,
    }}>
      {p.words[0].s ? <div style={{ position: "absolute", left: 0, right: 0, top: lay.cap.size * 1.42, fontSize: 32, letterSpacing: 2 }}><span style={{ background: "#ff5d7a", color: "#fff", borderRadius: 18, padding: "6px 22px" }}>{p.words[0].s}</span></div> : null}
      {p.words.map((w, i) => {
        const on = t >= w.t && t < w.t + w.d + 0.08;
        const past = t >= w.t;
        return (
          <span key={i} style={{
            display: "inline-block", margin: "0 0.28em", color: on ? (w.s ? "#ff9db0" : hi) : past ? "#fff" : "rgba(255,255,255,.72)",
            transform: `scale(${on ? 1.12 : 1})`,
            textShadow: "0 5px 0 rgba(0,0,0,.6), 0 0 14px rgba(0,0,0,.8), -2px -2px 0 #000, 2px -2px 0 #000, -2px 2px 0 #000, 2px 2px 0 #000",
          }}>{w.w.replace(/[,.:]$/, "")}</span>
        );
      })}
    </div>
  );
};

// nguồn nhỏ ở góc vùng hình
export const Src: React.FC<{ lay: Lay; text: string; op?: number }> = ({ lay, text, op = 1 }) => (
  <div style={{
    position: "absolute", left: lay.box.x + 10, top: lay.v ? lay.box.y + lay.box.h + 34 : lay.box.y + lay.box.h + 4, width: lay.box.w - 20, textAlign: "right",
    fontFamily: "IN", fontWeight: 600, fontSize: lay.v ? 22 : 20, color: "rgba(255,255,255,.6)", opacity: op,
  }}>{text}</div>
);
