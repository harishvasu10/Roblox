import React from 'react';
import { Composition } from 'remotion';
import { Captions } from './Captions';
import words02 from './short02_words.json';
import words03 from './short03_words.json';
import words05 from './short05_words.json';
import words06 from './short06_words.json';

// One caption layer per Short: rendered as a transparent PNG sequence, then composited over the 3D frames with ffmpeg.
export const Root = () => (
  <>
    <Composition id="Short02Captions" component={Captions} durationInFrames={4362} fps={30} width={1080} height={1920}
      defaultProps={{ words: words02, endAt: 144.95 }} />
    <Composition id="Short03Captions" component={Captions} durationInFrames={4616} fps={30} width={1080} height={1920}
      defaultProps={{ words: words03, endAt: 153.86 }} />
    <Composition id="Short05Captions" component={Captions} durationInFrames={4233} fps={30} width={1080} height={1920}
      defaultProps={{ words: words05, endAt: 141.1, y: 0.545 }} />
    {/* Short #6: captions in the mid-frame safe band (centre 0.545, safe_zones rule) */}
    <Composition id="Short06Captions" component={Captions} durationInFrames={3942} fps={30} width={1080} height={1920}
      defaultProps={{ words: words06, endAt: 131.4, y: 0.545 }} />
  </>
);
