import {useCurrentFrame} from 'remotion';

export const LOGICAL_FPS = 30;
export const OUTPUT_FPS = 60;
export const FRAME_SCALE = OUTPUT_FPS / LOGICAL_FPS;

// Animation timing remains authored on a 30fps timeline, while rendering samples
// every half logical frame for genuinely smoother 60fps motion.
export const useTimelineFrame = () => useCurrentFrame() / FRAME_SCALE;
