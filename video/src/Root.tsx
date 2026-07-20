import React from 'react';
import {Composition} from 'remotion';
import {ProjectVideo, TOTAL_FRAMES} from './ProjectVideo';
import {OUTPUT_FPS} from './timing';

export const VideoRoot: React.FC = () => {
  return (
    <Composition
      id="BIWikiOverview"
      component={ProjectVideo}
      durationInFrames={TOTAL_FRAMES}
      fps={OUTPUT_FPS}
      width={1920}
      height={1080}
    />
  );
};
