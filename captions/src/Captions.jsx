import React, {useEffect, useState} from 'react';
import {AbsoluteFill, OffthreadVideo, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import style from '../styles/gneef.json';

// Tahoma Bold is what Gneef uses. It comes with Windows, so it is read from the computer and never
// copied. Anywhere else the free look-alike in public/ is used.
const loadFont = async () => {
  try {
    const real = await new FontFace('Caption', 'local("Tahoma Bold"), local("Tahoma-Bold")').load();
    document.fonts.add(real);
    console.log('CAPTION_FONT Tahoma Bold');
  } catch {
    const spare = await new FontFace('Caption', `url(${staticFile('GneefFallback-Bold.ttf')})`).load();
    document.fonts.add(spare);
    console.log('CAPTION_FONT look-alike');
  }
};

const pen = document.createElement('canvas').getContext('2d');
const widthOf = (text) => {
  pen.font = `${style.fontSize}px Caption`;
  return pen.measureText(text).width;
};

// Exactly one word at a time, hard cuts, no pop or fade: that is Gneef's look.
export const wordAt = (captions, frame, fps) => {
  let current = null;
  for (const c of captions) {
    if (Math.round(c.start * fps) > frame) break;
    current = c;
  }
  return current && frame < Math.round(current.end * fps) ? current : null;
};

const Word = ({word, baselineY}) => {
  const {outline, shadow} = style;
  const size = style.fontSize * Math.min(1, style.maxWidth / widthOf(word.text));
  return (
    <svg
      width={1080}
      height={1920}
      style={{
        position: 'absolute',
        filter: `drop-shadow(${shadow.x}px ${shadow.y}px ${shadow.blur / 2}px ${shadow.color})`,
      }}
    >
      <text
        x={style.centerX}
        y={baselineY}
        textAnchor="middle"
        fontFamily="Caption"
        fontSize={size}
        fill={word.color ?? style.colors.narrator}
        stroke={outline.color}
        strokeWidth={outline.width * 2}
        strokeLinejoin="round"
        paintOrder="stroke"
      >
        {word.text}
      </text>
    </svg>
  );
};

export const Captions = ({captions, video, baselineY, background}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const [ready, setReady] = useState(false);
  const [handle] = useState(() => delayRender('caption font'));
  useEffect(() => {
    loadFont().then(() => {
      setReady(true);
      continueRender(handle);
    });
  }, [handle]);

  const word = ready ? wordAt(captions, frame, fps) : null;
  return (
    <AbsoluteFill style={{background: background ?? 'transparent'}}>
      {video ? <OffthreadVideo src={staticFile(video)} style={{width: '100%', height: '100%'}} /> : null}
      {word ? <Word word={word} baselineY={baselineY ?? style.baselineY} /> : null}
    </AbsoluteFill>
  );
};
