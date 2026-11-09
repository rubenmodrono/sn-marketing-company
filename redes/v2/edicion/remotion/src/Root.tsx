import React from "react";
import {AbsoluteFill, Audio, Composition, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, delayRender, continueRender} from "remotion";

const BONE = "#F2F0EA", RED = "#E50914", FPS = 30, BEAT = Math.round((60 / 130) * 2 * FPS);

const useFont = () => {
  const [h] = React.useState(() => delayRender("font"));
  React.useEffect(() => {
    const f = new FontFace("Anton", `url(${staticFile("Anton.ttf")})`);
    f.load().then((ff) => { document.fonts.add(ff); continueRender(h); });
  }, [h]);
};

type Shot = {src: string; dur: number; fx?: number};
type Line = {text: string; from: number; to: number; slab?: boolean};
type Props = {shots: Shot[]; lines: Line[]; tag?: string};

const Photo: React.FC<{shot: Shot}> = ({shot}) => {
  const f = useCurrentFrame();
  const t = f / shot.dur;
  const punch = 0.07 * Math.pow(1 - Math.min(1, f / 8), 3);
  const scale = 1.12 + 0.1 * t + punch;
  const dx = (shot.fx ?? 0) * 40 * t;
  const flash = f < 3 ? 0.35 : 0;
  return (
    <AbsoluteFill style={{background: "#000"}}>
      <Img src={staticFile(shot.src)} style={{width: "100%", height: "100%", objectFit: "cover", transform: `scale(${scale}) translateX(${dx}px)`, filter: "contrast(1.15) saturate(0.95) brightness(0.9)"}} />
      <AbsoluteFill style={{background: `rgba(242,240,234,${flash})`}} />
    </AbsoluteFill>
  );
};

const Word: React.FC<{line: Line}> = ({line}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const local = f - line.from;
  const s = spring({frame: local, fps, config: {damping: 9, stiffness: 160, mass: 0.6}});
  const out = interpolate(f, [line.to - 6, line.to], [1, 0], {extrapolateLeft: "clamp", extrapolateRight: "clamp"});
  if (f < line.from || f > line.to) return null;
  const beat = 1 + 0.035 * Math.pow(1 - ((f % BEAT) / BEAT), 4);
  const glitch = local < 6 ? (local % 2 ? 14 : -14) : 0;
  return (
    <div style={{position: "absolute", left: 78, top: 760, opacity: out, transform: `translateX(${(1 - s) * -520 + glitch}px) scale(${beat})`, transformOrigin: "left center"}}>
      {line.text.split("\n").map((t, i) => (
        <div key={i} style={{display: "block"}}>
          <span style={{fontFamily: "Anton", fontSize: line.text.length > 14 ? 150 : 190, lineHeight: 1.02, textTransform: "uppercase", color: line.slab ? "#fff" : BONE, background: line.slab ? RED : "transparent", padding: line.slab ? "6px 22px" : 0, textShadow: line.slab ? "none" : "0 4px 24px rgba(0,0,0,.85)"}}>{t}</span>
        </div>
      ))}
    </div>
  );
};

const Story: React.FC<Props> = ({shots, lines, tag}) => {
  useFont();
  const f = useCurrentFrame();
  let at = 0;
  return (
    <AbsoluteFill style={{background: "#000"}}>
      <Audio src={staticFile("sala.mp3")} />
      {shots.map((s, i) => { const from = at; at += s.dur; return <Sequence key={i} from={from} durationInFrames={s.dur}><Photo shot={s} /></Sequence>; })}
      <AbsoluteFill style={{background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,.65) 100%)"}} />
      <div style={{position: "absolute", left: 78, top: 150, color: BONE, fontFamily: "Anton", fontSize: 40, letterSpacing: 2}}>nØr3mors3 · Madrid</div>
      <div style={{position: "absolute", left: 78, top: 205, color: BONE, fontFamily: "Anton", fontSize: 30, display: "flex", alignItems: "center", gap: 12}}>
        <span style={{width: 22, height: 22, background: RED, opacity: Math.floor(f / 15) % 2 ? 0.2 : 1, display: "inline-block"}} />REC 00:{String(Math.floor(f / FPS)).padStart(2, "0")}
      </div>
      {lines.map((l, i) => <Word key={i} line={l} />)}
    </AbsoluteFill>
  );
};

const B = BEAT;
export const STORIES: Record<string, Props> = {
  gracias: {
    shots: [{src: "cab1.jpg", dur: B * 2}, {src: "cab4.jpg", dur: B, fx: 1}, {src: "cab3.jpg", dur: B * 2, fx: -1}, {src: "cab2.jpg", dur: B, fx: 1}, {src: "cab1.jpg", dur: 420 - B * 6}],
    lines: [{text: "GRACIAS\nSPECKA", from: 6, to: 200, slab: false}, {text: "POR\nANOCHE", from: 210, to: 415, slab: true}],
  },
  creditos: {
    shots: [{src: "dj2.jpg", dur: B * 2}, {src: "duo1.jpg", dur: B * 2, fx: 1}, {src: "ancho.jpg", dur: B * 2, fx: -1}, {src: "duo2.jpg", dur: 420 - B * 6, fx: 1}],
    lines: [
      {text: "GRACIAS A", from: 4, to: 60, slab: true},
      {text: "S●LO\nTHE CLUB", from: 66, to: 150},
      {text: "NUTEL\nFUNKA04", from: 156, to: 250, slab: true},
      {text: "KRAWL\n& TRØIDA", from: 256, to: 340},
      {text: "OPERATION", from: 346, to: 416, slab: true},
    ],
  },
  pista: {
    shots: [{src: "azul1.jpg", dur: B * 2}, {src: "pista.jpg", dur: B, fx: 1}, {src: "azul2.jpg", dur: B * 2, fx: -1}, {src: "ancho.jpg", dur: B, fx: 1}, {src: "azul1.jpg", dur: 420 - B * 6}],
    lines: [{text: "LA PISTA\nNO PARÓ", from: 6, to: 200, slab: true}, {text: "ESTO\nERES TÚ", from: 210, to: 415}],
  },
};

export const Root: React.FC = () => (
  <>
    {Object.entries(STORIES).map(([id, p]) => (
      <Composition key={id} id={id} component={Story as any} durationInFrames={420} fps={FPS} width={1080} height={1920} defaultProps={p} />
    ))}
  </>
);
