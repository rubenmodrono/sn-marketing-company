import { Composition } from "remotion";
import { Reel, ReelProps, Data } from "./Reel";
import manifest from "./manifest3.json";

export const RemotionRoot: React.FC = () => {
  const m = manifest as unknown as Record<string, Data>;
  const ids: [string, string][] = [["Reel1", "reel1"], ["Reel2", "reel2"], ["Reel3", "reel3"], ["Story1", "story1"], ["Story2", "story2"], ["Story3", "story3"]];
  return (
    <>
      {ids.map(([id, kind]) => (
        <Composition key={id} id={id} component={Reel} fps={30} width={1080} height={1920}
          durationInFrames={m[id]?.total ?? 450}
          defaultProps={{ kind, data: m[id] } as ReelProps} />
      ))}
    </>
  );
};
