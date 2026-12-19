import React from 'react';
import {Composition} from 'remotion';
import {Video, totalFrames, FPS} from './Video';
export const RemotionRoot: React.FC = () => (
  <Composition id="CasoSierraAlba" component={Video} durationInFrames={totalFrames} fps={FPS} width={1920} height={1080} />
);
