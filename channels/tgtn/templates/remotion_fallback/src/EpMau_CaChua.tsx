// Tập 16: Cây cà chua "kêu" khi khát (bản 4: phủ kín khung, máy quay, chữ động lớn)
import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, Loop, random } from "remotion";
import timing from "./data/timing.json";
import popsT from "./data/pops.json";
import { FPS, OFFSET, Timing, FontFace, layout, makeT, ease, pop, T, Captions, buildPages } from "./kit";
import { Cam, Finish, Dots, Big, Tomato, Mic, Greenhouse, CamKey } from "./art";

const TM = timing as Timing;
const { L, E, S, W } = makeT(TM);
const ACC = "#7bdff2"; // xanh siêu âm
const WARM = "#ffb347";
const PAGES = buildPages(TM, 4);
export const DUR = Math.ceil((TM.duration + OFFSET) * FPS);
export const WIDE_TAIL = 0;
const POPS0 = E(3) + 0.12 * FPS; // chuỗi tiếng bóp bóng xốp mô phỏng
const POPF = (popsT as number[]).map((t) => POPS0 + t * FPS);
const TITLE = "Cây cà chua biết kêu khi khát?";

const W0 = 1080, H0 = 1920;

// vòng siêu âm lan ra (im lặng: tai người không nghe)
const Rings: React.FC<{ x: number; y: number; every?: number; color?: string; seed?: string; maxR?: number }> = ({ x, y, every = 22, color = ACC, seed = "r", maxR = 320 }) => {
  const f = useCurrentFrame();
  return (
    <g>
      {Array.from({ length: 4 }, (_, i) => {
        const ph = ((f + i * every * 0.6 + random(seed + i) * every) % (every * 2.4)) / (every * 2.4);
        return <circle key={i} cx={x} cy={y} r={30 + ph * maxR} fill="none" stroke={color} strokeWidth={6 * (1 - ph) + 1} opacity={0.8 * (1 - ph)} />;
      })}
    </g>
  );
};

const Spark: React.FC<{ x: number; y: number; at: number; c?: string; s?: number }> = ({ x, y, at, c = ACC, s = 1 }) => {
  const f = useCurrentFrame();
  const a = (f - at) / FPS;
  if (a < 0 || a > 0.7) return null;
  const k = a / 0.7;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`} opacity={1 - k}>
      {Array.from({ length: 8 }, (_, i) => {
        const an = (i / 8) * Math.PI * 2;
        return <line key={i} x1={Math.cos(an) * (10 + 40 * k)} y1={Math.sin(an) * (10 + 40 * k)} x2={Math.cos(an) * (24 + 70 * k)} y2={Math.sin(an) * (24 + 70 * k)} stroke={c} strokeWidth={6} strokeLinecap="round" />;
      })}
    </g>
  );
};

const Recorder: React.FC<{ x: number; y: number }> = ({ x, y }) => {
  const f = useCurrentFrame();
  const pts = Array.from({ length: 60 }, (_, i) => {
    const t = f - (60 - i);
    const spike = random(`sp${Math.floor(t / 9)}`) > 0.72 && t % 9 < 3 ? 1 : 0;
    const v = Math.sin(t * 0.9) * 4 + (spike ? (random(`h${t}`) - 0.5) * 90 : (random(`n${t}`) - 0.5) * 8);
    return `${i * 4},${v}`;
  }).join(" ");
  return (
    <g transform={`translate(${x},${y})`}>
      <rect x={-20} y={-90} width={290} height={180} rx={22} fill="#1d2230" stroke="#3a4256" strokeWidth={4} />
      <rect x={0} y={-66} width={250} height={110} rx={10} fill="#0b1020" />
      <polyline points={pts} transform="translate(6,-12)" fill="none" stroke={ACC} strokeWidth={3} />
      <circle cx={18} cy={66} r={9} fill="#ff4d4d" opacity={0.5 + 0.5 * Math.sin(f / 6)} />
      <text x={36} y={74} fill="#fff" fontFamily="MS" fontWeight={800} fontSize={24}>REC · 40 kHz</text>
    </g>
  );
};

const Moth: React.FC<{ x: number; y: number; s?: number }> = ({ x, y, s = 1 }) => {
  const f = useCurrentFrame();
  const flap = Math.abs(Math.sin(f / 2.2));
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <ellipse cx={0} cy={0} rx={14} ry={46} fill="#8a6f55" />
      {[-1, 1].map((sd) => (
        <g key={sd} transform={`scale(${sd * (0.35 + 0.65 * flap)},1)`}>
          <path d="M8,-20 C 70,-80 120,-30 100,10 C 80,30 30,10 8,0Z" fill="#c9b08a" stroke="#8a6f55" strokeWidth={3} />
          <path d="M8,6 C 60,20 80,60 50,74 C 30,80 12,40 8,14Z" fill="#b39573" />
        </g>
      ))}
      <path d="M-4,-44 Q -30,-90 -50,-96 M4,-44 Q 30,-90 50,-96" stroke="#5c4a39" strokeWidth={4} fill="none" />
    </g>
  );
};

export const Ep16: React.FC = () => {
  const f = useCurrentFrame();
  const { width: Wd, height: Hd, durationInFrames: D } = useVideoConfig();
  const lay = layout(Wd, Hd);
  const nS = TM.scenes.length;
  const sStart = (s: number) => (s === 0 ? 0 : S(s));
  const sEnd = (s: number) => (s + 1 < nS ? S(s + 1) : D + 99);
  const vis = (s: number) => f >= sStart(s) - 6 && f < sEnd(s) + 6;
  const op = (s: number) => Math.min(s === 0 ? 1 : ease(f, sStart(s) - 6, sStart(s) + 6), 1 - ease(f, sEnd(s) - 6, sEnd(s) + 6));
  const loopBack = f >= L(16); // quay về cảnh mở đầu để vòng lặp liền

  // ---------- máy quay từng cảnh ----------
  const cam0: CamKey[] = [[0, 1.35, 600, 860], [3 * FPS, 1.0, 540, 960], [L(1), 1.0, 540, 960], [E(1), 1.08, 560, 930]];
  const cam1: CamKey[] = [[S(1), 1.7, 330, 960], [W(2, "siêu") - 4, 1.7, 330, 960], [W(2, "siêu") + 22, 1.7, 790, 960], [E(2), 1.0, 540, 960]];
  const cam2: CamKey[] = [[S(2), 1.0, 540, 960], [L(7), 1.0, 540, 960], [L(7) + 30, 1.18, 700, 980]];
  const stemX = 540 - 8, stemY = 960 + 140;
  const cam3o: CamKey[] = [[S(3), 1.0, 540, 960], [W(8, "nhìn"), 1.0, 540, 960], [W(8, "nhìn") + 2.2 * FPS, 10, stemX, stemY]];
  const innerK = ease(f, W(8, "nhìn") + 1.3 * FPS, W(8, "nhìn") + 2.1 * FPS);
  const cam3i: CamKey[] = [[W(8, "nhìn") + 1.3 * FPS, 1.5, 540, 960], [W(8, "nhìn") + 2.6 * FPS, 1.0, 540, 960], [W(9, "bọt"), 1.25, 540, 900], [L(10), 1.0, 540, 960]];
  const cam4: CamKey[] = [[S(4), 1.15, 540, 960], [L(13) - 1, 1.0, 540, 960], [L(13), 1.3, 700, 900], [E(13), 1.0, 540, 960]];
  const cam5: CamKey[] = [[S(5), 1.4, 540, 1200], [L(15), 1.0, 540, 960]];

  // ---------- cảnh 3: sợi nước căng & bọt khí ----------
  const bub = ease(f, W(9, "bọt"), W(9, "bọt") + 14);
  const snapF = W(9, "tách");
  const snapped = f >= snapF;
  const stretch = ease(f, W(9, "căng"), W(9, "căng") + 20);

  const titleK = 1 - ease(f, 1.0 * FPS, 1.5 * FPS);
  const endK = ease(f, D - 0.35 * FPS, D - 1);

  return (
    <AbsoluteFill style={{ background: "#0b1020" }}>
      <FontFace />
      {/* ---------- âm thanh ---------- */}
      <Sequence from={Math.round(OFFSET * FPS)}><Audio src={staticFile("narration.wav")} /></Sequence>
      <Loop durationInFrames={Math.floor(45.4 * FPS)}>
        <Audio src={staticFile("music.mp3")} volume={(fr) => 0.075 * Math.min(1, fr / 15)} />
      </Loop>
      <Sequence from={Math.round(POPS0)}><Audio src={staticFile("pops.wav")} volume={0.9} /></Sequence>
      {[1, 2, 4, 5].map((s) => <Sequence key={s} from={Math.round(S(s)) - 5}><Audio src={staticFile("whoosh.wav")} volume={0.2} /></Sequence>)}
      <Sequence from={Math.round(W(8, "nhìn"))}><Audio src={staticFile("whoosh.wav")} volume={0.35} playbackRate={0.6} /></Sequence>
      <Sequence from={Math.round(snapF)}><Audio src={staticFile("pop.wav")} volume={0.6} /></Sequence>
      <Sequence from={Math.round(L(15))}><Audio src={staticFile("pop.wav")} volume={0.3} /></Sequence>

      {/* ===== CẢNH 0 (và vòng lặp cuối): micro + cây ===== */}
      {(vis(0) || loopBack) && (
        <AbsoluteFill style={{ opacity: loopBack ? ease(f, L(16), L(16) + 8) : op(0) }}>
          <Cam keys={loopBack ? [[L(16), 1.2, 560, 900], [D, 1.35, 600, 860]] : cam0}>
            <svg width={W0} height={H0} style={{ overflow: "visible" }}>
              <Greenhouse W={W0} H={H0} />
              <Rings x={470} y={820} />
              <Tomato x={470} y={1210} s={1.05} wilt={0.25} />
              <Mic x={820} y={760} ang={-28} glow={0.5 + 0.5 * Math.sin(f / 5)} />
              <Recorder x={720} y={1110} />
            </svg>
          </Cam>
        </AbsoluteFill>
      )}

      {/* ===== CẢNH 1: siêu âm + bóng xốp ===== */}
      {vis(1) && (
        <AbsoluteFill style={{ opacity: op(1) }}>
          <Cam keys={cam1}>
            <svg width={W0} height={H0} style={{ overflow: "visible" }}>
              <rect x={-W0} y={-H0} width={W0 * 3} height={H0 * 3} fill="#0f1a33" />
              <radialGradient id="g1" cx="0.5" cy="0.45" r="0.6"><stop offset="0" stopColor="#1f3a66" /><stop offset="1" stopColor="#0f1a33" /></radialGradient>
              <rect x={-W0} y={-H0} width={W0 * 3} height={H0 * 3} fill="url(#g1)" />
              {f < L(3) && (
                <g>
                  {/* thang tần số */}
                  <rect x={60} y={930} width={640} height={70} rx={35} fill="#4cc38a" />
                  <rect x={700} y={930} width={320} height={70} rx={35} fill={ACC} />
                  <text x={380} y={978} fill="#0b1020" fontFamily="MS" fontWeight={900} fontSize={34} textAnchor="middle">TAI NGƯỜI NGHE ĐƯỢC</text>
                  <text x={860} y={978} fill="#0b1020" fontFamily="MS" fontWeight={900} fontSize={34} textAnchor="middle">TIẾNG CÂY</text>
                  {[[60, "20 Hz"], [700, "20.000 Hz"], [1010, "100.000 Hz"]].map(([x, t], i) => (
                    <g key={i}><line x1={x as number} y1={1010} x2={x as number} y2={1040} stroke="#fff" strokeWidth={4} />
                      <text x={x as number} y={1080} fill="#fff" fontFamily="MS" fontWeight={800} fontSize={28} textAnchor={i === 0 ? "start" : i === 2 ? "end" : "middle"}>{t as string}</text></g>
                  ))}
                  {/* tai */}
                  <g transform="translate(380,780) scale(1.3)">
                    <path d="M-20,-60 Q40,-70 45,-10 Q48,30 10,45 Q-5,52 -5,70 Q-30,70 -30,50 Q-30,25 -5,10 Q15,-5 5,-25 Q-10,-40 -30,-25" fill="#f2c79b" stroke="#c98d5c" strokeWidth={6} />
                  </g>
                  <g transform="translate(860,790)">
                    <Rings x={0} y={0} every={14} maxR={140} />
                    <path d="M-70,-70 L70,70" stroke="#ff4d6d" strokeWidth={12} strokeLinecap="round" opacity={ease(f, W(2, "cao"), W(2, "cao") + 8)} />
                  </g>
                </g>
              )}
              {f >= L(3) && f < L(4) && (
                <g>
                  {/* tấm bóng xốp: mỗi tiếng "tách" là một bóng vỡ */}
                  <rect x={140} y={620} width={800} height={600} rx={30} fill="rgba(220,240,255,.12)" stroke="rgba(255,255,255,.35)" strokeWidth={4} />
                  {Array.from({ length: 6 * 5 }, (_, i) => {
                    const cx = 220 + (i % 6) * 128, cy = 700 + Math.floor(i / 6) * 112;
                    const pi = [7, 14, 3, 22, 17, 9, 26].indexOf(i);
                    const popped = pi >= 0 && f >= POPF[pi];
                    return (
                      <g key={i}>
                        <circle cx={cx} cy={cy} r={popped ? 40 : 46} fill={popped ? "rgba(255,255,255,.06)" : "rgba(200,235,255,.35)"} stroke="rgba(255,255,255,.6)" strokeWidth={3} />
                        {!popped && <ellipse cx={cx - 14} cy={cy - 16} rx={12} ry={7} fill="rgba(255,255,255,.8)" />}
                        {pi >= 0 && <Spark x={cx} y={cy} at={POPF[pi]} s={1.2} />}
                      </g>
                    );
                  })}
                </g>
              )}
              {f >= L(4) && (
                <g>
                  {/* thước độ to: cây vs người nói chuyện */}
                  {[[300, "Tiếng cây", ACC], [780, "Người nói chuyện", WARM]].map(([x, t, c], i) => {
                    const h = 420 * ease(f, W(4, "to") + i * 6, W(4, "to") + 20 + i * 6);
                    return (
                      <g key={i}>
                        <rect x={(x as number) - 90} y={1160 - h} width={180} height={h} rx={20} fill={c as string} />
                        <text x={x as number} y={1230} fill="#fff" fontFamily="MS" fontWeight={900} fontSize={40} textAnchor="middle">{t as string}</text>
                      </g>
                    );
                  })}
                  <Tomato x={300} y={700} s={0.5} wilt={0.2} />
                  <g transform="translate(780,600)">
                    <path d="M-150,-90 h170 a30,30 0 0 1 30,30 v70 a30,30 0 0 1 -30,30 h-110 l-40,40 v-40 h-20 a30,30 0 0 1 -30,-30 v-70 a30,30 0 0 1 30,-30z" fill="#fff" />
                    <path d="M-10,-20 h130 a30,30 0 0 1 30,30 v60 a30,30 0 0 1 -30,30 h-20 v36 l-36,-36 h-74 a30,30 0 0 1 -30,-30 v-60 a30,30 0 0 1 30,-30z" fill={WARM} />
                    {[0, 1, 2].map((i) => <circle key={i} cx={-95 + i * 40} cy={-25} r={11} fill="#16203d" />)}
                  </g>
                </g>
              )}
            </svg>
          </Cam>
        </AbsoluteFill>
      )}

      {/* ===== CẢNH 2: đủ nước vs khát ===== */}
      {vis(2) && (
        <AbsoluteFill style={{ opacity: op(2) }}>
          <Cam keys={cam2}>
            <svg width={W0} height={H0} style={{ overflow: "visible" }}>
              <Greenhouse W={W0} H={H0} tint="#d8efe0" />
              <line x1={540} y1={300} x2={540} y2={1500} stroke="rgba(255,255,255,.7)" strokeWidth={6} strokeDasharray="20 16" />
              <Tomato x={280} y={1150} s={0.8} wilt={0} />
              <Tomato x={800} y={1150} s={0.8} wilt={0.75 * ease(f, W(7, "héo") - 10, W(7, "héo") + 40)} sway={2} />
              {/* tiếng tách: bên trái hiếm, bên phải dày dần */}
              {f >= L(6) && Array.from({ length: 3 }, (_, i) => <Spark key={`l${i}`} x={250 + i * 40} y={820 - i * 60} at={L(6) + 20 + i * 70} />)}
              {f >= L(6) && Array.from({ length: 26 }, (_, i) => {
                const t0 = L(6) + 10 + Math.pow(i / 26, 0.7) * (E(7) - L(6));
                return <Spark key={`r${i}`} x={720 + random(`x${i}`) * 180} y={760 + random(`y${i}`) * 260} at={t0} c={WARM} />;
              })}
            </svg>
          </Cam>
          <T x={280} y={400} size={58} w={480} color="#1f78d1" stroke>ĐỦ NƯỚC</T>
          <T x={800} y={400} size={58} w={480} color="#e0701b" stroke>BỎ KHÁT</T>
          {f >= L(7) && <T x={800} y={470} size={40} w={480} color="#fff" stroke>{`Ngày ${Math.min(5, 1 + Math.floor((f - L(7)) / ((E(7) - L(7)) / 5)))}`}</T>}
          <Big at={W(6, "một")} until={E(7) + 20} x={280} y={600} size={96} w={500} color="#5ec8ff" sub="tiếng / giờ">~1</Big>
          <Big at={W(7, "chục")} until={E(7) + 20} x={800} y={600} size={86} w={520} color={WARM} sub="tiếng / giờ">vài chục</Big>
          <Big at={W(7, "trước")} until={E(7) + 20} x={540} y={1180} size={62} w={960} color="#fff" panel>Lá chưa héo đã kêu!</Big>
        </AbsoluteFill>
      )}

      {/* ===== CẢNH 3: lặn vào thân cây ===== */}
      {vis(3) && (
        <AbsoluteFill style={{ opacity: op(3) }}>
          <AbsoluteFill style={{ opacity: 1 - innerK }}>
            <Cam keys={cam3o}>
              <svg width={W0} height={H0} style={{ overflow: "visible" }}>
                <Greenhouse W={W0} H={H0} />
                <Tomato x={540} y={1300} s={1.0} wilt={0.4} />
              </svg>
            </Cam>
          </AbsoluteFill>
          <AbsoluteFill style={{ opacity: innerK }}>
            <Cam keys={cam3i}>
              <svg width={W0} height={H0} style={{ overflow: "visible" }}>
                <rect x={-W0} y={-H0} width={W0 * 3} height={H0 * 3} fill="#2f5a2c" />
                {Array.from({ length: 40 }, (_, i) => (
                  <ellipse key={i} cx={random(`cx${i}`) * W0} cy={random(`cy${i}`) * H0} rx={60} ry={40} fill="#3f7a3a" opacity={0.5} />
                ))}
                {[300, 540, 780].map((x, j) => (
                  <g key={j}>
                    <rect x={x - 80} y={-200} width={160} height={2400} fill="#5a3d24" />
                    <rect x={x - 62} y={-200} width={124} height={2400} fill="#a8dcff" />
                    {Array.from({ length: 14 }, (_, k) => {
                      const yy = ((k * 170 - (f * 3) % 170) + 2400) % 2400 - 200;
                      return <rect key={k} x={x - 62} y={yy} width={124} height={10} fill="rgba(255,255,255,.45)" />;
                    })}
                    {Array.from({ length: 12 }, (_, k) => <rect key={`w${k}`} x={x - 84} y={-200 + k * 200} width={168} height={14} fill="#3e2a18" />)}
                  </g>
                ))}
                {/* sợi nước bị kéo căng (dây thun) ở mạch giữa */}
                {!snapped ? (
                  <g>
                    <polyline points={Array.from({ length: 13 }, (_, i) => `${540 + (i % 2 ? 26 : -26) * (1 - stretch)},${560 + i * (60 + 26 * stretch)}`).join(" ")} fill="none" stroke="#1e66c9" strokeWidth={10} />
                    {Array.from({ length: 13 }, (_, i) => <circle key={i} cx={540 + (i % 2 ? 26 : -26) * (1 - stretch)} cy={560 + i * (60 + 26 * stretch)} r={16} fill="#2f7de8" />)}
                    <path d="M540,520 l-30,40 h60z" fill="#ff4d6d" opacity={stretch} transform={`translate(0,${-40 * stretch})`} />
                    <path d="M540,1460 l-30,-40 h60z" fill="#ff4d6d" opacity={stretch} transform={`translate(0,${40 * stretch})`} />
                    <circle cx={540} cy={1000} r={8 + 54 * bub} fill="#fff" stroke="#cfe8ff" strokeWidth={4} opacity={0.95} />
                  </g>
                ) : (
                  <g>
                    {Array.from({ length: 6 }, (_, i) => <circle key={i} cx={540 + (i % 2 ? 20 : -20)} cy={560 + i * 70 - (f - snapF) * 4} r={16} fill="#2f7de8" />)}
                    {Array.from({ length: 6 }, (_, i) => <circle key={`b${i}`} cx={540 + (i % 2 ? 20 : -20)} cy={1120 + i * 70 + (f - snapF) * 4} r={16} fill="#2f7de8" />)}
                    <circle cx={540} cy={1000} r={62 + (f - snapF) * 10} fill="none" stroke="#fff" strokeWidth={10} opacity={Math.max(0, 1 - (f - snapF) / 14)} />
                    <Spark x={540} y={1000} at={snapF} c="#fff" s={2.4} />
                  </g>
                )}
              </svg>
            </Cam>
            <T x={540} y={360} size={44} w={900} color="#d9ffd6" op={innerK} stroke>Bên trong thân: mạch gỗ dẫn nước</T>
          </AbsoluteFill>
          <Big at={W(9, "thun")} until={snapF - 2} x={540} y={470} size={84} w={1000} color="#a8dcff">CĂNG NHƯ DÂY THUN</Big>
          <Big at={snapF} until={L(10)} x={540} y={470} size={150} w={1000} color="#fff" rot={-6}>TÁCH!</Big>
          {f >= L(10) && (
            <div style={{
              position: "absolute", left: 140, top: 1020, width: 800, padding: "18px 10px", border: "8px solid #ff4d6d", borderRadius: 24,
              color: "#ff4d6d", fontFamily: "MS", fontWeight: 900, fontSize: 84, textAlign: "center", background: "rgba(10,10,20,.6)",
              transform: `rotate(-5deg) scale(${pop(f, L(10))})`,
            }}>GIẢ THUYẾT<div style={{ fontSize: 36, color: "#fff" }}>mạnh nhất, nhưng chưa chứng minh xong</div></div>
          )}
        </AbsoluteFill>
      )}

      {/* ===== CẢNH 4: máy tính nghe hiểu + bướm đêm ===== */}
      {vis(4) && (
        <AbsoluteFill style={{ opacity: op(4) }}>
          <Cam keys={cam4}>
            <svg width={W0} height={H0} style={{ overflow: "visible" }}>
              {f < L(13) ? (
                <g>
                  <rect x={-W0} y={-H0} width={W0 * 3} height={H0 * 3} fill="#0d1328" />
                  {Array.from({ length: 22 }, (_, i) => <line key={i} x1={-W0 + i * 150} y1={-H0} x2={-W0 + i * 150} y2={H0 * 2} stroke="rgba(123,223,242,.07)" strokeWidth={2} />)}
                  {/* thẻ sóng âm bay vào chip */}
                  {[0, 1, 2].map((i) => {
                    const k = ease(f, L(12) + i * 8, L(12) + 30 + i * 8);
                    const x = 140 + (540 - 140) * k, y = 640 + i * 150 + (960 - 640 - i * 150) * k;
                    return (
                      <g key={i} transform={`translate(${x},${y}) scale(${1 - 0.6 * k})`} opacity={1 - k * 0.9}>
                        <rect x={-120} y={-50} width={240} height={100} rx={16} fill="#1d2a4a" stroke={ACC} strokeWidth={4} />
                        <polyline points={Array.from({ length: 20 }, (_, j) => `${-100 + j * 10},${(random(`w${i}${j}`) - 0.5) * (j % 5 === 2 ? 70 : 14)}`).join(" ")} fill="none" stroke={ACC} strokeWidth={4} />
                      </g>
                    );
                  })}
                  <g transform="translate(540,960)">
                    <rect x={-140} y={-140} width={280} height={280} rx={36} fill="#16203d" stroke={ACC} strokeWidth={8} />
                    {Array.from({ length: 6 }, (_, i) => <g key={i}><line x1={-110 + i * 44} y1={-170} x2={-110 + i * 44} y2={-140} stroke={ACC} strokeWidth={8} /><line x1={-110 + i * 44} y1={140} x2={-110 + i * 44} y2={170} stroke={ACC} strokeWidth={8} /></g>)}
                    <text y={30} fill="#fff" fontFamily="MS" fontWeight={900} fontSize={96} textAnchor="middle">AI</text>
                  </g>
                </g>
              ) : (
                <g>
                  <Greenhouse W={W0} H={H0} night={1} />
                  <Rings x={420} y={900} every={18} maxR={360} />
                  <Tomato x={420} y={1260} s={0.85} wilt={0.5} />
                  {(() => {
                    const k = ease(f, L(13), E(13));
                    return <Moth x={1000 - 300 * k + Math.sin(f / 7) * 20} y={600 + 140 * k + Math.cos(f / 5) * 16} s={0.9} />;
                  })()}
                </g>
              )}
            </svg>
          </Cam>
          {f < L(13) && (
            <>
              <Big at={L(11)} until={L(12) + 10} x={540} y={480} size={74} w={1000} color={WARM}>PHẦN KHÓ TIN NHẤT</Big>
              <Big at={W(12, "khát")} until={E(12) + 15} x={300} y={1260} size={54} w={500} color={WARM}>ĐANG KHÁT</Big>
              <Big at={W(12, "cắt")} until={E(12) + 15} x={780} y={1260} size={54} w={520} color="#ff6b8b">VỪA BỊ CẮT</Big>
            </>
          )}
          {f >= L(13) && <Big at={W(13, "bướm")} until={E(13) + 15} x={540} y={470} size={70} w={1000} color="#ffe28a">Bướm đêm có nghe thấy?</Big>}
        </AbsoluteFill>
      )}

      {/* ===== CẢNH 5: ruộng tự gọi tưới + lời hứa ===== */}
      {vis(5) && !loopBack && (
        <AbsoluteFill style={{ opacity: op(5) }}>
          <Cam keys={cam5}>
            <svg width={W0} height={H0} style={{ overflow: "visible" }}>
              <Greenhouse W={W0} H={H0} tint="#cdeccf" />
              {Array.from({ length: 6 }, (_, r) => Array.from({ length: 9 }, (_, c) => {
                const sc = 0.12 + r * 0.05, y = 980 + r * r * 22 + r * 40, x = 540 + (c - 4) * (70 + r * 34);
                const ping = r === 3 && c === 5;
                return (
                  <g key={`${r}-${c}`}>
                    {ping && f >= L(14) && <Rings x={x} y={y - 40} every={14} maxR={120} />}
                    <Tomato x={x} y={y} s={sc} wilt={ping ? 0.6 : 0} fruits={false} />
                  </g>
                );
              }))}
              {f >= W(14, "tưới") && Array.from({ length: 30 }, (_, i) => {
                const t = ((f - W(14, "tưới")) * 2 + i * 9) % 60 / 60;
                const x0 = 540 + 210, y0 = 1150;
                return <circle key={i} cx={x0 + (i % 2 ? 1 : -1) * t * 220} cy={y0 - 260 * t + 300 * t * t} r={7} fill="#7fd3ff" opacity={1 - t} />;
              })}
              {f >= W(14, "tưới") && <rect x={735} y={1150} width={30} height={160} fill="#556" />}
            </svg>
          </Cam>
          <Big at={W(14, "ruộng")} until={L(15) - 2} x={540} y={470} size={72} w={1000} color="#fff" panel>Ruộng tự "gọi" máy tưới</Big>
          {f >= L(15) && (
            <>
              <Big at={L(15)} x={540} y={560} size={78} w={1000} color="#ffe28a" panel>MỖI NGÀY MỘT ĐIỀU SÁCH GIÁO KHOA KHÔNG KỂ</Big>
              <div style={{ position: "absolute", left: 540 - 270, top: 1000, width: 540, height: 120, borderRadius: 60, background: "#ff3b5c",
                display: "flex", alignItems: "center", justifyContent: "center", color: "#fff", fontFamily: "MS", fontWeight: 900, fontSize: 54,
                transform: `scale(${pop(f, W(15, "theo"))})` }}>+ Theo dõi kênh</div>
            </>
          )}
        </AbsoluteFill>
      )}

      {/* chữ hook và thẻ nguồn ở cảnh mở đầu */}
      <Big at={W(0, "kêu")} until={L(1) - 2} x={540} y={470} size={120} w={1000} color={ACC} panel>CÂY ĐANG KÊU?</Big>
      {f >= L(1) && f < S(1) && (
        <div style={{ position: "absolute", left: 120, top: 380, width: 840, padding: "22px 0", borderRadius: 28, background: "rgba(255,255,255,.94)",
          textAlign: "center", fontFamily: "MS", color: "#16203d", transform: `rotate(-3deg) scale(${pop(f, W(1, "Cell"))})`, opacity: f >= W(1, "Cell") ? 1 : 0 }}>
          <div style={{ fontSize: 40, fontWeight: 800 }}>Đã đăng trên tạp chí</div>
          <div style={{ fontSize: 110, fontWeight: 900, lineHeight: 1 }}>Cell · 2023</div>
          <div style={{ fontSize: 30, fontWeight: 700 }}>Đại học Tel Aviv (Israel)</div>
        </div>
      )}
      {vis(1) && f < L(3) && <Big at={W(2, "siêu")} until={L(3) - 2} x={540} y={470} size={130} w={1000} color={ACC}>SIÊU ÂM</Big>}
      {f >= L(3) && f < L(4) && <T x={540} y={520} size={40} w={960} color="#cfe8ff" stroke>Âm thanh mô phỏng (đã hạ tần số)</T>}
      {f >= L(4) && f < S(2) && <Big at={W(4, "xốp")} until={S(2) - 2} x={540} y={470} size={74} w={1000} color="#fff">Như bóp bóng xốp</Big>}
      {loopBack && <Big at={W(16, "kêu")} x={540} y={470} size={96} w={1000} color={ACC} panel>VẪN ĐANG KÊU…</Big>}

      <Finish />
      <Dots starts={[0, S(1), S(2), S(3), S(4), S(5)]} color={ACC} y={250} />

      {/* nguồn nhỏ dưới vùng hình */}
      {f >= L(6) && f < S(3) && <T x={540} y={300} size={22} w={980} font="IN" weight={600} color="rgba(255,255,255,.75)">Nguồn: Khait et al., Cell 2023 · số tiếng/giờ: Cell Press ghi 30–50, Scientific American ghi tối đa ~35</T>}

      {/* bìa: tiêu đề ở khung đầu; quay lại ở cuối để vòng lặp liền */}
      {(titleK > 0 || endK > 0) && (
        <AbsoluteFill style={{ background: `rgba(5,10,25,${0.45 * Math.max(titleK, endK)})` }}>
          <T x={540} y={880} size={104} w={980} op={Math.max(titleK, endK)} stroke>{TITLE}</T>
        </AbsoluteFill>
      )}
      <Captions lay={lay} pages={PAGES} hi={ACC} />
    </AbsoluteFill>
  );
};
