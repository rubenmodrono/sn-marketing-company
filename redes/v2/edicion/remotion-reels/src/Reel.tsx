import React from "react";
import {
  AbsoluteFill, Sequence, OffthreadVideo, Audio, staticFile,
  useCurrentFrame, interpolate, spring, useVideoConfig, Easing,
} from "remotion";
import { loadFont } from "@remotion/google-fonts/Anton";
import { TransitionSeries, linearTiming, TransitionPresentation, TransitionPresentationComponentProps } from "@remotion/transitions";

const { fontFamily } = loadFont();
const BLACK = "#0A0A0A", BONE = "#EDE6D6", RED = "#D8231B";
const A: React.CSSProperties = { fontFamily, textTransform: "uppercase", lineHeight: 0.92, letterSpacing: 1 };

export type Seg = { file: string; frames: number; mute?: boolean; tr?: { kind: string; d: number } };
export type Data = { total: number; audio?: string; segs: Seg[]; marks: Record<string, any> };
export type ReelProps = { kind: string; data: Data };

const Solo: React.FC<{ color?: string; dot?: string }> = ({ color = BONE, dot = RED }) => (
  <span style={{ color }}>
    S[<span style={{ display: "inline-block", width: "0.62em", height: "0.62em", borderRadius: "50%", background: dot, verticalAlign: "0.02em", margin: "0 0.04em" }} />]LO
  </span>
);

const Rec: React.FC = () => {
  const f = useCurrentFrame();
  const on = Math.floor(f / 15) % 2 === 0;
  const m = Math.floor(f / 1800), s = Math.floor(f / 30) % 60, ff = f % 30;
  const tc = `0${m}:${String(s).padStart(2, "0")}:${String(ff).padStart(2, "0")}`;
  return (
    <div style={{ position: "absolute", top: 90, left: 60, display: "flex", alignItems: "center", gap: 18, ...A, fontSize: 52, color: BONE }}>
      <div style={{ width: 34, height: 34, borderRadius: "50%", background: RED, opacity: on ? 1 : 0.15 }} />
      REC <span style={{ fontSize: 40, opacity: 0.85 }}>{tc}</span>
    </div>
  );
};

const Footer: React.FC<{ lines: React.ReactNode[]; dark?: boolean; handles?: string; bottom?: number }> = ({ lines, dark, handles = "@solotheclub  @speckaclub", bottom = 120 }) => (
  <div style={{ position: "absolute", bottom, left: 50, right: 50, textAlign: "center", color: dark ? BLACK : BONE, textShadow: dark ? "none" : "0 2px 12px rgba(0,0,0,.8)" }}>
    {lines.map((l, i) => (
      <div key={i} style={{ ...A, fontSize: 44, letterSpacing: 3, lineHeight: 1.15, marginTop: i ? 22 : 0 }}>{l}</div>
    ))}
    <div style={{ fontFamily: "Helvetica, Arial, sans-serif", fontWeight: 700, textTransform: "none", fontSize: 36, letterSpacing: 1, marginTop: 26 }}>{handles}</div>
  </div>
);

const Clip: React.FC<{ file: string; mute?: boolean }> = ({ file, mute }) => (
  <OffthreadVideo src={staticFile(file)} muted={mute} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
);
const Dim: React.FC = () => (
  <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(10,10,10,.6) 0%, rgba(10,10,10,0) 25%, rgba(10,10,10,0) 55%, rgba(10,10,10,.8) 100%)" }} />
);

// ---- Transiciones en el compas (TransitionSeries, max 0.25 s) ----
const FLASHRED = "#E50914";
type TrProps = { kind: string };
const TrComp: React.FC<TransitionPresentationComponentProps<TrProps>> = ({ children, presentationDirection, presentationProgress: p, passedProps }) => {
  const k = passedProps.kind; const enter = presentationDirection === "entering";
  let style: React.CSSProperties = {}; let overlay: React.ReactNode = null;
  if (k === "whip") {
    const e = Easing.inOut(Easing.cubic)(p);
    const x = enter ? (1 - e) * 100 : -e * 100;
    const blur = Math.sin(Math.PI * p) * 26;
    style = { transform: `translateX(${x}%)`, filter: `blur(${blur}px)` };
  } else if (k === "flashWhite" || k === "flashRed") {
    style = { opacity: enter ? (p >= 0.5 ? 1 : 0) : (p < 0.5 ? 1 : 0) };
    overlay = <AbsoluteFill style={{ background: k === "flashWhite" ? "#FFFFFF" : FLASHRED, opacity: 1 - Math.abs(2 * p - 1) }} />;
  } else if (k === "punch") {
    style = enter
      ? { transform: `scale(${1 + 0.28 * (1 - Easing.out(Easing.cubic)(p))})`, opacity: p > 0.15 ? 1 : 0 }
      : { transform: `scale(${1 + 0.12 * p})`, opacity: p > 0.15 ? 0 : 1 };
    overlay = <AbsoluteFill style={{ background: FLASHRED, opacity: 0.35 * (1 - p), mixBlendMode: "screen" }} />;
  } else if (k === "dip") {
    style = { opacity: enter ? (p >= 0.5 ? 1 : 0) : (p < 0.5 ? 1 : 0) };
    overlay = <AbsoluteFill style={{ background: "#000", opacity: p > 0.25 && p < 0.75 ? 1 : 0 }} />;
  }
  return <AbsoluteFill style={style}>{children}{overlay}</AbsoluteFill>;
};
const trPres = (kind: string): TransitionPresentation<TrProps> => ({ component: TrComp, props: { kind } });

const SegView: React.FC<{ seg: Seg }> = ({ seg }) => (
  <AbsoluteFill style={{ background: BLACK }}>
    <Clip file={seg.file} mute={seg.mute} />
    <Dim />
  </AbsoluteFill>
);

const Segs: React.FC<{ segs: Seg[]; offset?: number }> = ({ segs, offset = 0 }) => (
  <Sequence from={offset} layout="none">
    <TransitionSeries>
      {segs.flatMap((s, i) => {
        const out: React.ReactNode[] = [
          <TransitionSeries.Sequence key={s.file} durationInFrames={s.frames}><SegView seg={s} /></TransitionSeries.Sequence>,
        ];
        if (s.tr && i < segs.length - 1) {
          out.push(<TransitionSeries.Transition key={s.file + "t"} presentation={trPres(s.tr.kind)} timing={linearTiming({ durationInFrames: s.tr.d })} />);
        }
        return out;
      })}
    </TransitionSeries>
  </Sequence>
);

const Slab: React.FC<{ animateIn: boolean; title: React.ReactNode; sub?: React.ReactNode; lines?: React.ReactNode[]; handles?: string; size?: number }> = ({ animateIn, title, sub, lines, handles, size = 190 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const p = animateIn ? spring({ frame: f, fps, config: { damping: 14, stiffness: 160 } }) : 1;
  return (
    <AbsoluteFill style={{ background: RED }}>
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", padding: 70, textAlign: "center" }}>
        <div style={{ ...A, fontSize: size, color: BLACK, transform: `translateY(${(1 - p) * 120}px) scale(${0.9 + 0.1 * p})`, opacity: p }}>{title}</div>
        {sub ? <div style={{ ...A, fontSize: 64, color: BONE, marginTop: 40, opacity: p }}>{sub}</div> : null}
      </AbsoluteFill>
      {lines ? <Footer dark lines={lines} handles={handles} /> : null}
      <div style={{ position: "absolute", top: 90, left: 60, display: "flex", alignItems: "center", gap: 18, ...A, fontSize: 52, color: BONE }}>
        <div style={{ width: 34, height: 34, borderRadius: "50%", background: BONE }} />REC
      </div>
    </AbsoluteFill>
  );
};

const Hook: React.FC<{ lines: { t: string; at: number }[]; size: number; top: number }> = ({ lines, size, top }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  return (
    <div style={{ position: "absolute", top, left: 40, right: 40, textAlign: "center" }}>
      {lines.map((l, i) => {
        const p = spring({ frame: f - l.at, fps, config: { damping: 13, stiffness: 180 } });
        if (f < l.at) return <div key={i} style={{ ...A, fontSize: size, opacity: 0 }}>{l.t}</div>;
        return (
          <div key={i} style={{ ...A, fontSize: size, color: BONE, transform: `translateY(${(1 - p) * 70}px)`, opacity: p, textShadow: "0 4px 26px rgba(0,0,0,.9)", WebkitTextStroke: `2px ${BLACK}` }}>
            {l.t}
          </div>
        );
      })}
      <div style={{ height: 14, width: 300, margin: "26px auto 0", background: RED, border: `3px solid ${BONE}` }} />
    </div>
  );
};

const Count: React.FC<{ n: string }> = ({ n }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const p = spring({ frame: f, fps, config: { damping: 9, stiffness: 220 } });
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
      <div style={{ ...A, fontSize: 760, color: BONE, WebkitTextStroke: `6px ${BLACK}`, transform: `scale(${0.6 + 0.4 * p})`, textShadow: `0 0 60px ${RED}` }}>{n}</div>
    </AbsoluteFill>
  );
};

const LoopBack: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ opacity: interpolate(f, [0, 9], [0, 1], { extrapolateRight: "clamp" }) }}>{children}</AbsoluteFill>;
};

const Audio0: React.FC<{ a?: string }> = ({ a }) => (a ? <Audio src={staticFile(a)} /> : null);

export const Reel: React.FC<ReelProps> = ({ kind, data }) => {
  const { total, segs, marks } = data;
  const names = ["NUTEL · FUNKA04", "KRAWL & TRØIDA"];
  if (kind === "reel1") {
    const slabTitle = <>GRACIAS<br />FRANKFURT</>;
    const slabLines = [<><Solo color={BLACK} dot={BONE} /> x OPERATION</>];
    const handles = "@solotheclub  @speckaclub  @operation_electro";
    const slabSub = "GRACIAS MADRID · VOLVEREMOS";
    return (
      <AbsoluteFill style={{ background: BLACK }}>
        <Sequence from={0} durationInFrames={marks.start}><Slab animateIn={false} title={slabTitle} sub={slabSub} lines={slabLines} handles={handles} /></Sequence>
        <Segs segs={segs} offset={marks.start} />
        <Sequence from={marks.start} durationInFrames={marks.slab - marks.start} layout="none">
          <Rec />
          <div style={{ position: "absolute", top: 230, left: 50, right: 50, textAlign: "center", ...A, fontSize: 110, color: BONE, textShadow: "0 4px 24px rgba(0,0,0,.85)" }}><Solo /> x <span style={{ color: RED }}>OPERATION</span></div>
          <Footer lines={[<>SPECKA · <Solo /> THE CLUB · OPERATION</>]} handles={handles} />
        </Sequence>
        <Sequence from={marks.slab} durationInFrames={total - marks.slab}><Slab animateIn title={slabTitle} sub={slabSub} lines={slabLines} handles={handles} /></Sequence>
      </AbsoluteFill>
    );
  }
  if (kind === "reel2") {
    const hook = [{ t: "ESPERA", at: 0 }, { t: "AL GOLPE", at: marks.hook2 }];
    const cdN = ["3", "2", "1"];
    return (
      <AbsoluteFill style={{ background: BLACK }}>
        <Audio0 a={data.audio} />
        <Segs segs={segs} />
        <Sequence from={0} durationInFrames={marks.cd[0]} layout="none"><Hook lines={hook} size={190} top={560} /></Sequence>
        {marks.cd.map((s: number, i: number) => (
          <Sequence key={i} from={s} durationInFrames={marks.cdLen}><Count n={cdN[i]} /></Sequence>
        ))}
        <Sequence from={0} durationInFrames={marks.slab} layout="none"><Rec /></Sequence>
        <Sequence from={marks.drop} durationInFrames={marks.slab - marks.drop} layout="none">
          <Footer lines={[<>SPECKA · 7 NOV · <Solo /> THE CLUB</>, "NUTEL · FUNKA04 · KRAWL & TRØIDA"]} />
        </Sequence>
        <Sequence from={marks.slab} durationInFrames={total - marks.slab}>
          <Slab animateIn title={<>ASÍ SUENA<br />SPECKA</>} lines={["7 NOV · NUTEL · FUNKA04", "KRAWL & TRØIDA"]} size={200} />
        </Sequence>
        <Sequence from={total - 9} durationInFrames={9} layout="none">
          <LoopBack><AbsoluteFill><Clip file={segs[0].file} mute /><Dim /><Rec /><Hook lines={[{ t: "ESPERA", at: 0 }]} size={190} top={560} /></AbsoluteFill></LoopBack>
        </Sequence>
      </AbsoluteFill>
    );
  }
  if (kind === "reel3") {
    const hook = [{ t: "PONGO ESTE TEMA", at: 0 }, { t: "EN SPECKA Y", at: marks.line2 }, { t: "PASA ESTO:", at: marks.line3 }];
    return (
      <AbsoluteFill style={{ background: BLACK }}>
        <Audio0 a={data.audio} />
        <Segs segs={segs} />
        <Sequence from={0} durationInFrames={marks.drop} layout="none"><Hook lines={hook} size={118} top={330} /></Sequence>
        <Sequence from={0} durationInFrames={marks.esto} layout="none"><Rec /><Footer lines={[<>SPECKA · <Solo /> THE CLUB</>]} /></Sequence>
        <Sequence from={marks.esto} durationInFrames={marks.q - marks.esto}><Slab animateIn title="ESTO" size={420} /></Sequence>
        <Sequence from={marks.q} durationInFrames={total - marks.q}>
          <AbsoluteFill style={{ background: BLACK }}>
            <Hook lines={[{ t: "¿QUÉ", at: 0 }, { t: "PONGO", at: 4 }, { t: "DESPUÉS?", at: 8 }]} size={230} top={420} />
            <Rec />
            <Footer bottom={90} lines={[<>SPECKA · <Solo /> THE CLUB</>, "NUTEL · FUNKA04", "KRAWL & TRØIDA"]} />
          </AbsoluteFill>
        </Sequence>
        <Sequence from={total - 9} durationInFrames={9} layout="none">
          <LoopBack><AbsoluteFill><Clip file={segs[0].file} mute /><Dim /><Rec /><Hook lines={[{ t: "PONGO ESTE TEMA", at: 0 }]} size={118} top={330} /></AbsoluteFill></LoopBack>
        </Sequence>
      </AbsoluteFill>
    );
  }
  // stories
  const cfg: any = {
    story1: { title: <><Solo /> THE CLUB</>, sub: "NOCHE DE SPECKA · 7 NOV", slab: <><Solo color={BLACK} dot={BONE} /><br />THE CLUB</>, size: 200 },
    story2: { title: <>FUNKA04</>, sub: "NOCHE DE SPECKA · 7 NOV", slab: <>FUNKA04</>, size: 200 },
    story3: { title: <>SPECKA</>, sub: "ESTA NOCHE FUE DE TODOS", slab: <>GRACIAS</>, size: 260 },
  }[kind];
  const handles = "@speckaclub  @solotheclub  @funka_04  @nutel._  @krawl_troida";
  const lines = [<>SPECKA · <Solo /> THE CLUB</>, "NUTEL · FUNKA04 · KRAWL & TRØIDA"];
  const slabLines = [<>SPECKA · <Solo color={BLACK} dot={BONE} /> THE CLUB</>, "NUTEL · FUNKA04 · KRAWL & TRØIDA"];
  return (
    <AbsoluteFill style={{ background: BLACK }}>
      <Segs segs={segs} />
      <Sequence from={0} durationInFrames={marks.slab} layout="none">
        <Rec />
        <div style={{ position: "absolute", top: 230, left: 50, right: 50, textAlign: "center", ...A, fontSize: 130, color: BONE, textShadow: "0 4px 24px rgba(0,0,0,.85)" }}>{cfg.title}</div>
        <div style={{ position: "absolute", top: 390, left: 50, right: 50, textAlign: "center", ...A, fontSize: 56, color: BONE, textShadow: "0 3px 16px rgba(0,0,0,.85)" }}>{cfg.sub}</div>
        <Footer lines={lines} handles={handles} />
      </Sequence>
      <Sequence from={marks.slab} durationInFrames={total - marks.slab}>
        <Slab animateIn title={cfg.slab} lines={slabLines} handles={handles} size={cfg.size} />
      </Sequence>
    </AbsoluteFill>
  );
};
