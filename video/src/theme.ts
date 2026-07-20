import type {CSSProperties} from 'react';

export const palette = {
  ink: '#06111f',
  ink2: '#0a1b2d',
  panel: 'rgba(14, 34, 53, 0.82)',
  panelStrong: '#102a42',
  line: 'rgba(142, 190, 216, 0.20)',
  text: '#f4fbff',
  muted: '#9cb5c5',
  cyan: '#56e0ff',
  blue: '#4d8dff',
  violet: '#a783ff',
  lime: '#b7f36b',
  amber: '#ffcc73',
  red: '#ff7185',
};

export const fontFamily =
  'Inter, ui-sans-serif, -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif';

export const monoFamily =
  '"SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace';

export const full: CSSProperties = {
  position: 'absolute',
  inset: 0,
};

export const glass: CSSProperties = {
  background: palette.panel,
  border: `1px solid ${palette.line}`,
  boxShadow: '0 28px 80px rgba(0,0,0,0.34)',
  backdropFilter: 'blur(22px)',
};
