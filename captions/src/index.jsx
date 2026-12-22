import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {Captions} from './Captions.jsx';
import captions from '../examples/bubble_boy_captions.json';

const Root = () => (
  <Composition
    id="Captions"
    component={Captions}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={300}
    defaultProps={{captions, frames: null, video: null, baselineY: null, background: null}}
    calculateMetadata={({props}) => ({
      durationInFrames: props.frames ?? Math.ceil(props.captions[props.captions.length - 1].end * 30),
    })}
  />
);

registerRoot(Root);
