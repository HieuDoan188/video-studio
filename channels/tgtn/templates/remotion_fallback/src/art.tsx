// Bộ hình "bản 4": phủ kín khung, máy quay, chiều sâu, chữ động lớn. Dùng chung cho mọi tập.
import React from "react";
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, interpolate, Easing } from "remotion";

const EZ = Easing.bezier(0.45, 0, 0.2, 1);

// ---------- máy quay: keyframes [frame, scale, tâmX, tâmY] ----------
export type CamKey = [number, number, number, number];
export const camAt = (f: number, keys: CamKey[]) => {
  if (f <= keys[0][0]) return keys[0];
  for (let i = 0; i < keys.length - 1; i++) {
    const [a, s0, x0, y0] = keys[i], [b, s1, x1, y1] = keys[i + 1];
    if (f <= b) {
      const k = EZ(Math.min(1, Math.max(0, (f - a) / Math.max(1, b - a))));
      // nội suy scale theo log để zoom sâu mượt
      const s = Math.exp(Math.log(s0) + (Math.log(s1) - Math.log(s0)) * k);
      return [f, s, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k] as CamKey;
    }
  }
  return keys[keys.length - 1];
};
export const Cam: React.FC<{ keys: CamKey[]; children: React.ReactNode }> = ({ keys, children }) => {
  const f = useCurrentFrame();
  const { width: W, height: H } = useVideoConfig();
  const [, s, x, y] = camAt(f, keys);
  return (
    <AbsoluteFill style={{ transform: `translate(${W / 2}px,${H / 2}px) scale(${s}) translate(${-x}px,${-y}px)`, transformOrigin: "0 0" }}>
      {children}
    </AbsoluteFill>
  );
};

// ---------- lớp hoàn thiện: viền tối + hạt phim ----------
export const Finish: React.FC<{ vignette?: number }> = ({ vignette = 0.55 }) => {
  const f = useCurrentFrame();
  return (
    <>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,${vignette}) 100%)` }} />
      <AbsoluteFill style={{ opacity: 0.5, transform: `translate(${(f * 37) % 7 - 3}px,${(f * 53) % 9 - 4}px)` }}>
        <Img src={staticFile("grain.png")} style={{ width: "100%", height: "100%" }} />
      </AbsoluteFill>
    </>
  );
};

// ---------- chấm tiến độ chương (thay thanh 4 ô) ----------
export const Dots: React.FC<{ starts: number[]; color: string; y?: number }> = ({ starts, color, y = 250 }) => {
  const f = useCurrentFrame();
  const { width: W } = useVideoConfig();
  const n = starts.length, gap = 34;
  let cur = 0; starts.forEach((s, i) => { if (f >= s) cur = i; });
  return (
    <div style={{ position: "absolute", top: y, left: W / 2 - ((n - 1) * gap) / 2 - 40, width: (n - 1) * gap + 80, display: "flex", justifyContent: "center", gap: 14 }}>
      {starts.map((_, i) => (
        <div key={i} style={{ width: i === cur ? 44 : 14, height: 14, borderRadius: 7, background: i <= cur ? color : "rgba(255,255,255,.35)", transition: "none" }} />
      ))}
    </div>
  );
};

// ---------- chữ động cỡ lớn ----------
export const Big: React.FC<{
  at: number; until?: number; x: number; y: number; size: number; color?: string; children: React.ReactNode;
  w?: number; sub?: string; subColor?: string; rot?: number; panel?: boolean;
}> = ({ at, until = 1e9, x, y, size, color = "#fff", children, w = 1000, sub, subColor = "#fff", rot = 0, panel = false }) => {
  const f = useCurrentFrame();
  if (f < at || f > until + 8) return null;
  const k = interpolate(f - at, [0, 5, 9], [0.4, 1.12, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  const out = interpolate(f, [until, until + 8], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{
      position: "absolute", left: x - w / 2, top: y - size * 0.6, width: w, textAlign: "center", opacity: Math.min(1, (f - at) / 4) * out,
      transform: `scale(${k}) rotate(${rot}deg)`, fontFamily: "MS", fontWeight: 900, fontSize: size, lineHeight: 1.02, color,
      letterSpacing: -1, textShadow: "0 6px 0 rgba(0,0,0,.45), 0 0 30px rgba(0,0,0,.6), -3px -3px 0 #0b1020, 3px -3px 0 #0b1020, -3px 3px 0 #0b1020, 3px 3px 0 #0b1020",
      ...(panel ? { background: "rgba(8,14,32,.72)", borderRadius: 32, padding: "22px 18px" } : {}),
    }}>
      {children}
      {sub && <div style={{ fontSize: size * 0.32, fontWeight: 800, color: subColor, marginTop: 10, letterSpacing: 0 }}>{sub}</div>}
    </div>
  );
};

// ---------- cây cà chua (wilt 0 = tươi, 1 = héo) ----------
export const Tomato: React.FC<{ x: number; y: number; s?: number; wilt?: number; sway?: number; fruits?: boolean }> = ({ x, y, s = 1, wilt = 0, sway = 0, fruits = true }) => {
  const f = useCurrentFrame();
  const sw = Math.sin(f / 28 + sway) * 2.2 * (1 - wilt);
  const leafCol = (k: number) => {
    const g = [70 + 60 * wilt, 160 - 40 * wilt, 70 - 20 * wilt].map((v) => Math.round(v + k * 18));
    return `rgb(${g[0]},${g[1]},${g[2]})`;
  };
  const bend = 60 * wilt;
  // thân: đường cong từ gốc (0,0) lên ngọn (bend,-620)
  const stem = `M0,0 C ${-20},-200 ${30 + bend * 0.3},-380 ${bend},-620`;
  const nodes = [0.22, 0.38, 0.52, 0.66, 0.8];
  const pt = (t: number) => {
    // xấp xỉ điểm trên đường cong bậc 3
    const p0 = [0, 0], p1 = [-20, -200], p2 = [30 + bend * 0.3, -380], p3 = [bend, -620];
    const u = 1 - t;
    return [0, 1].map((j) => u * u * u * p0[j] + 3 * u * u * t * p1[j] + 3 * u * t * t * p2[j] + t * t * t * p3[j]);
  };
  const Leaf: React.FC<{ side: number; t: number; i: number }> = ({ side, t, i }) => {
    const [lx, ly] = pt(t);
    const ang = side * (35 + 55 * wilt) + sw * (i % 2 ? 1 : -1);
    const L = 190 - t * 70;
    return (
      <g transform={`translate(${lx},${ly}) rotate(${ang}) scale(${side},1)`}>
        <path d={`M0,0 Q ${L * 0.5},${-18} ${L},${8 + 50 * wilt}`} stroke="#3d7a3a" strokeWidth={6} fill="none" />
        {[0.3, 0.55, 0.8, 1].map((q, j) => (
          <g key={j} transform={`translate(${L * q},${(-10 + 30 * wilt) * q}) rotate(${-20 + 60 * wilt + j * 6})`}>
            <path d="M0,0 C 18,-26 52,-22 64,0 C 52,22 18,26 0,0Z" fill={leafCol(j % 2)} />
            <path d="M4,0 L58,0" stroke="rgba(0,0,0,.18)" strokeWidth={2} />
          </g>
        ))}
      </g>
    );
  };
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      {/* chậu */}
      <ellipse cx={0} cy={150} rx={190} ry={26} fill="rgba(0,0,0,.28)" />
      <path d="M-150,0 L150,0 L120,150 L-120,150Z" fill="#b5562f" />
      <rect x={-165} y={-22} width={330} height={40} rx={10} fill="#c8653a" />
      <ellipse cx={0} cy={-18} rx={150} ry={14} fill="#4a2f22" />
      <path d={stem} stroke="#3f8a3c" strokeWidth={16} fill="none" strokeLinecap="round" />
      <path d={stem} stroke="#7cc46a" strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.6} transform="translate(-4,0)" />
      {nodes.map((t, i) => <Leaf key={`a${i}`} side={i % 2 ? 1 : -1} t={t} i={i} />)}
      {nodes.slice(1).map((t, i) => <Leaf key={`b${i}`} side={i % 2 ? -1 : 1} t={t + 0.06} i={i + 3} />)}
      {fruits && [[0.46, 1, 52], [0.58, -1, 44], [0.72, 1, 38]].map(([t, side, r], i) => {
        const [fx, fy] = pt(t as number);
        const dx = (side as number) * (60 + 20 * wilt), dy = 60 + 40 * wilt;
        return (
          <g key={i}>
            <path d={`M${fx},${fy} Q ${fx + dx * 0.6},${fy + 10} ${fx + dx},${fy + dy - (r as number)}`} stroke="#3d7a3a" strokeWidth={5} fill="none" />
            <circle cx={fx + dx} cy={fy + dy} r={r as number} fill={wilt > 0.6 ? "#c9502f" : "#e8402f"} />
            <ellipse cx={fx + dx - (r as number) * 0.35} cy={fy + dy - (r as number) * 0.35} rx={(r as number) * 0.28} ry={(r as number) * 0.18} fill="rgba(255,255,255,.55)" />
            <path d={`M${fx + dx - 14},${fy + dy - (r as number) + 4} l14,-10 l14,10 l-14,-4z`} fill="#3d7a3a" />
          </g>
        );
      })}
    </g>
  );
};

// ---------- micro thu âm trên cần ----------
export const Mic: React.FC<{ x: number; y: number; s?: number; ang?: number; glow?: number }> = ({ x, y, s = 1, ang = -30, glow = 0 }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    <line x1={0} y1={0} x2={520} y2={-420} stroke="#2a2f3a" strokeWidth={18} strokeLinecap="round" />
    <line x1={0} y1={0} x2={520} y2={-420} stroke="#5b6476" strokeWidth={5} strokeLinecap="round" />
    <g transform={`rotate(${ang})`}>
      <circle cx={-70} cy={0} r={80 + 30 * glow} fill="#7bdff2" opacity={0.25 * glow} />
      <rect x={-130} y={-46} width={170} height={92} rx={46} fill="url(#micG)" stroke="#1d2230" strokeWidth={6} />
      {Array.from({ length: 9 }, (_, i) => <line key={i} x1={-112 + i * 15} y1={-40} x2={-112 + i * 15} y2={40} stroke="rgba(0,0,0,.35)" strokeWidth={3} />)}
      <rect x={30} y={-22} width={60} height={44} rx={10} fill="#2a2f3a" />
    </g>
    <defs>
      <linearGradient id="micG" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#d9dee8" /><stop offset="0.5" stopColor="#9aa3b5" /><stop offset="1" stopColor="#5b6476" />
      </linearGradient>
    </defs>
  </g>
);

// ---------- nhà kính (nền) ----------
export const Greenhouse: React.FC<{ W: number; H: number; tint?: string; night?: number }> = ({ W, H, tint = "#bfe8d0", night = 0 }) => {
  const f = useCurrentFrame();
  return (
    <g>
      <defs>
        <linearGradient id="ghSky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={night ? "#0e1730" : "#e9fbf1"} /><stop offset="0.55" stopColor={night ? "#1a2a4a" : tint} /><stop offset="1" stopColor={night ? "#0b1222" : "#5fae7e"} />
        </linearGradient>
        <radialGradient id="ghSun" cx="0.75" cy="0.15" r="0.6">
          <stop offset="0" stopColor={night ? "#9fb7ff" : "#fff7c2"} stopOpacity={night ? 0.25 : 0.9} /><stop offset="1" stopColor="#fff" stopOpacity={0} />
        </radialGradient>
      </defs>
      <rect x={-W} y={-H} width={W * 3} height={H * 3} fill="url(#ghSky)" />
      <rect x={-W} y={-H} width={W * 3} height={H * 3} fill="url(#ghSun)" />
      {/* khung kính */}
      {Array.from({ length: 13 }, (_, i) => (
        <line key={i} x1={-W + i * (W * 3 / 12)} y1={-H} x2={-W + i * (W * 3 / 12) + 120} y2={H * 2} stroke="rgba(255,255,255,.35)" strokeWidth={8} />
      ))}
      <path d={`M${-W},${H * 0.18} Q ${W / 2},${-H * 0.05} ${W * 2},${H * 0.18}`} stroke="rgba(255,255,255,.45)" strokeWidth={12} fill="none" />
      {/* hàng cây mờ phía xa (lệch nhẹ theo thời gian: thị sai) */}
      {Array.from({ length: 16 }, (_, i) => (
        <ellipse key={i} cx={-W + i * 230 + Math.sin(f / 90 + i) * 6} cy={H * 0.74} rx={120} ry={170} fill={night ? "#16324a" : "#4f9a6a"} opacity={0.45} />
      ))}
      <rect x={-W} y={H * 0.8} width={W * 3} height={H} fill={night ? "#0c1a28" : "#3f7f57"} />
    </g>
  );
};
