import React, { useEffect, useState } from 'react';
import { AbsoluteFill, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';

// Word-by-word pop captions in the channel style (same look as Short #1/#2):
// Lilita One, white words, yellow keywords, red scary words (colour comes with each word), thick black outline + drop shadow.
// words: [[startSeconds, "WORD", endSeconds|null, colour|null], ...]
const FONT = 'Lilita One';
const SIZE = 112;          // px at 1080 wide
const Y = 0.7;             // vertical centre, fraction of frame height (lower third, under the faces)

const useFont = () => {
  const [handle] = useState(() => delayRender('font'));
  useEffect(() => {
    const f = new FontFace(FONT, `url(${staticFile('LilitaOne-Regular.ttf')})`);
    f.load().then(() => { document.fonts.add(f); continueRender(handle); });
  }, [handle]);
};

export const Captions = ({ words, endAt, y = Y }) => {   /* y: per-Short caption band (Short #5+: 0.545 = safe-zone mid band) */
  useFont();
  const frame = useCurrentFrame();
  const { fps, height } = useVideoConfig();
  const t = frame / fps + 1e-6;
  if (t >= endAt) return null;
  let i = -1;
  for (let k = 0; k < words.length; k++) if (t >= words[k][0]) i = k;
  if (i < 0) return null;
  const [start, text, end, colour] = words[i];
  if (end != null && t > end) return null;
  const f0 = Math.round(start * fps);
  // pop in: overshoot spring (~5 frames), like the competitors' word pops
  const s = spring({ frame: frame - f0, fps, config: { damping: 11, stiffness: 260, mass: 0.6 } });
  const scale = interpolate(s, [0, 1], [0.7, 1]);
  return (
    <AbsoluteFill>
      <div style={{
        position: 'absolute', left: 0, right: 0, top: height * y, transform: `translateY(-50%) scale(${scale})`,
        textAlign: 'center', fontFamily: FONT, fontSize: SIZE, lineHeight: 1, color: colour || '#ffffff',
        WebkitTextStroke: `${SIZE * 0.22}px #000`, paintOrder: 'stroke fill',
        textShadow: '6px 10px 0 rgba(0,0,0,0.55)', whiteSpace: 'nowrap',
      }}>{text}</div>
    </AbsoluteFill>
  );
};
