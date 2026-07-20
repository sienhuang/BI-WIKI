import React, {type CSSProperties, type ReactNode} from 'react';
import {
  AbsoluteFill,
  Easing,
  interpolate,
  spring,
} from 'remotion';
import {fontFamily, glass, monoFamily, palette} from './theme';
import {LOGICAL_FPS, useTimelineFrame} from './timing';

export const fadeFor = (frame: number, duration: number) =>
  interpolate(frame, [0, 18, duration - 18, duration], [0, 1, 1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

export const enter = (frame: number, delay = 0, distance = 34) => {
  const p = interpolate(frame, [delay, delay + 24], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  return {
    opacity: p,
    transform: `translateY(${(1 - p) * distance}px)`,
  };
};

export const Scene: React.FC<{
  duration: number;
  children: ReactNode;
  accent?: string;
}> = ({duration, children, accent = palette.cyan}) => {
  const frame = useTimelineFrame();
  const drift = Math.sin(frame / 52) * 18;
  return (
    <AbsoluteFill
      style={{
        fontFamily,
        color: palette.text,
        background:
          'radial-gradient(circle at 12% 12%, rgba(30,103,145,.22), transparent 32%), radial-gradient(circle at 88% 82%, rgba(91,54,150,.20), transparent 34%), #06111f',
        // Audio-bound pages must remain visible through the final spoken word.
        // The enclosing Sequence performs the page cut at the clip boundary.
        opacity: interpolate(frame, [0, 18], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        }),
        overflow: 'hidden',
      }}
    >
      <div
        style={{
          position: 'absolute',
          inset: 0,
          opacity: 0.24,
          backgroundImage:
            'linear-gradient(rgba(126,184,214,.13) 1px, transparent 1px), linear-gradient(90deg, rgba(126,184,214,.13) 1px, transparent 1px)',
          backgroundSize: '64px 64px',
          transform: `translate(${drift / 3}px, ${drift / 5}px)`,
        }}
      />
      <div
        style={{
          position: 'absolute',
          width: 650,
          height: 650,
          borderRadius: '50%',
          background: accent,
          opacity: 0.07,
          filter: 'blur(90px)',
          right: -180 + drift,
          top: -210,
        }}
      />
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 54,
          display: 'flex',
          alignItems: 'center',
          gap: 13,
          fontWeight: 760,
          letterSpacing: 1.2,
          fontSize: 23,
        }}
      >
        <div
          style={{
            width: 30,
            height: 30,
            border: `2px solid ${palette.cyan}`,
            borderRadius: 9,
            transform: 'rotate(45deg)',
            boxShadow: `0 0 28px ${palette.cyan}66`,
          }}
        />
        BI-WIKI
      </div>
      <div
        style={{
          position: 'absolute',
          right: 76,
          top: 61,
          fontFamily: monoFamily,
          fontSize: 16,
          letterSpacing: 1.8,
          color: palette.muted,
        }}
      >
        SEMANTIC INTELLIGENCE / 2026
      </div>
      {children}
    </AbsoluteFill>
  );
};

export const Headline: React.FC<{
  kicker: string;
  children: ReactNode;
  sub?: string;
  delay?: number;
  width?: number;
  align?: 'left' | 'center';
}> = ({kicker, children, sub, delay = 0, width = 1050, align = 'left'}) => {
  const frame = useTimelineFrame();
  return (
    <div
      style={{
        width,
        textAlign: align,
        ...enter(frame, delay),
      }}
    >
      <div
        style={{
          color: palette.cyan,
          fontFamily: monoFamily,
          fontSize: 19,
          letterSpacing: 3.5,
          fontWeight: 700,
          marginBottom: 20,
        }}
      >
        {kicker}
      </div>
      <div
        style={{
          fontSize: 78,
          lineHeight: 1.08,
          letterSpacing: -3.4,
          fontWeight: 820,
        }}
      >
        {children}
      </div>
      {sub ? (
        <div
          style={{
            marginTop: 26,
            color: palette.muted,
            fontSize: 26,
            lineHeight: 1.6,
            fontWeight: 470,
          }}
        >
          {sub}
        </div>
      ) : null}
    </div>
  );
};

export const Pill: React.FC<{
  children: ReactNode;
  color?: string;
  style?: CSSProperties;
}> = ({children, color = palette.cyan, style}) => (
  <div
    style={{
      display: 'inline-flex',
      alignItems: 'center',
      gap: 9,
      padding: '10px 16px',
      borderRadius: 999,
      border: `1px solid ${color}55`,
      background: `${color}14`,
      color,
      fontSize: 17,
      fontWeight: 680,
      ...style,
    }}
  >
    <span
      style={{
        width: 7,
        height: 7,
        borderRadius: 99,
        background: color,
        boxShadow: `0 0 14px ${color}`,
      }}
    />
    {children}
  </div>
);

export const Panel: React.FC<{
  children: ReactNode;
  style?: CSSProperties;
  delay?: number;
}> = ({children, style, delay = 0}) => {
  const frame = useTimelineFrame();
  return (
    <div
      style={{
        ...glass,
        borderRadius: 24,
        ...enter(frame, delay, 26),
        ...style,
      }}
    >
      {children}
    </div>
  );
};

export const Counter: React.FC<{
  to: number;
  suffix?: string;
  decimals?: number;
  delay?: number;
}> = ({to, suffix = '', decimals = 0, delay = 0}) => {
  const frame = useTimelineFrame();
  const value = interpolate(frame, [delay, delay + 48], [0, to], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  return (
    <>
      {value.toFixed(decimals)}
      {suffix}
    </>
  );
};

export const Browser: React.FC<{
  children: ReactNode;
  title?: string;
  style?: CSSProperties;
  delay?: number;
}> = ({children, title = 'BI-WIKI / workspace', style, delay = 0}) => {
  return (
    <Panel style={{overflow: 'hidden', ...style}} delay={delay}>
      <div
        style={{
          height: 52,
          borderBottom: `1px solid ${palette.line}`,
          display: 'flex',
          alignItems: 'center',
          padding: '0 18px',
          gap: 9,
          color: palette.muted,
          fontFamily: monoFamily,
          fontSize: 14,
        }}
      >
        {['#ff7185', '#ffcc73', '#b7f36b'].map((c) => (
          <span key={c} style={{width: 10, height: 10, borderRadius: 9, background: c}} />
        ))}
        <span style={{marginLeft: 12}}>{title}</span>
      </div>
      {children}
    </Panel>
  );
};

export const TypeLine: React.FC<{
  text: string;
  start?: number;
  style?: CSSProperties;
}> = ({text, start = 0, style}) => {
  const frame = useTimelineFrame();
  const count = Math.floor(
    interpolate(frame, [start, start + Math.max(18, text.length * 1.3)], [0, text.length], {
      extrapolateLeft: 'clamp',
      extrapolateRight: 'clamp',
    }),
  );
  return (
    <span style={style}>
      {text.slice(0, count)}
      {count < text.length ? <span style={{color: palette.cyan}}>▋</span> : null}
    </span>
  );
};

export const Orbit: React.FC<{radius: number; color: string; speed?: number}> = ({
  radius,
  color,
  speed = 1,
}) => {
  const frame = useTimelineFrame();
  const angle = frame * speed * 0.018;
  return (
    <div
      style={{
        position: 'absolute',
        width: radius * 2,
        height: radius * 2,
        border: `1px solid ${color}44`,
        borderRadius: '50%',
      }}
    >
      <div
        style={{
          position: 'absolute',
          width: 12,
          height: 12,
          borderRadius: 12,
          background: color,
          left: radius - 6 + Math.cos(angle) * radius,
          top: radius - 6 + Math.sin(angle) * radius,
          boxShadow: `0 0 22px ${color}`,
        }}
      />
    </div>
  );
};

export const PulseDot: React.FC<{color?: string}> = ({color = palette.lime}) => {
  const frame = useTimelineFrame();
  const s = spring({
    fps: LOGICAL_FPS,
    frame,
    config: {damping: 12, stiffness: 70},
    durationInFrames: 30,
  });
  return (
    <span
      style={{
        width: 9,
        height: 9,
        borderRadius: 9,
        background: color,
        boxShadow: `0 0 ${10 + s * 18}px ${color}`,
        display: 'inline-block',
      }}
    />
  );
};
