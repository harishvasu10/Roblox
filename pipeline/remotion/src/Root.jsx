import React from 'react';
import { Composition } from 'remotion';
import { Captions } from './Captions';
import words02 from './short02_words.json';

// One caption layer per Short: rendered as a transparent PNG sequence, then composited over the 3D frames with ffmpeg.
export const Root = () => (
  <>
    <Composition id="Short02Captions" component={Captions} durationInFrames={4362} fps={30} width={1080} height={1920}
      defaultProps={{ words: words02, endAt: 144.95 }} />
  </>
);
