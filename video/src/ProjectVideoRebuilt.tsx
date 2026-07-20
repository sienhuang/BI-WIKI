import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, staticFile} from 'remotion';
import {Browser, Headline, Panel, Pill, TypeLine, enter} from './components';
import {monoFamily, palette} from './theme';
import {useTimelineFrame} from './timing';

// Every visual page has exactly one Qwen audio clip. The frame counts are the
// measured clip lengths at 60fps, so page changes cannot drift from narration.
const CLIPS = [
  {frames: 259, file: 'rebuild-01.wav'},
  {frames: 403, file: 'rebuild-02.wav'},
  {frames: 514, file: 'rebuild-03.wav'},
  {frames: 523, file: 'rebuild-04.wav'},
  {frames: 518, file: 'rebuild-05.wav'},
  {frames: 466, file: 'rebuild-06.wav'},
  {frames: 523, file: 'rebuild-07.wav'},
] as const;

export const REBUILT_TOTAL_FRAMES = CLIPS.reduce((total, clip) => total + clip.frames, 0);

const Frame: React.FC<{page: string; accent: string; children: React.ReactNode}> = ({
  page,
  accent,
  children,
}) => {
  const frame = useTimelineFrame();
  const glow = interpolate(frame, [0, 140], [0.05, 0.14], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  return (
    <AbsoluteFill
      style={{
        overflow: 'hidden',
        color: palette.text,
        background: '#071321',
        fontFamily:
          'Inter, ui-sans-serif, -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", sans-serif',
      }}
    >
      <div
        style={{
          position: 'absolute',
          inset: 0,
          opacity: 0.2,
          backgroundImage:
            'linear-gradient(rgba(126,184,214,.12) 1px, transparent 1px), linear-gradient(90deg, rgba(126,184,214,.12) 1px, transparent 1px)',
          backgroundSize: '72px 72px',
        }}
      />
      <div
        style={{
          position: 'absolute',
          width: 780,
          height: 780,
          borderRadius: '50%',
          right: -190,
          top: -280,
          background: accent,
          opacity: glow,
          filter: 'blur(100px)',
        }}
      />
      <div style={{position: 'absolute', left: 74, top: 54, display: 'flex', gap: 14, alignItems: 'center'}}>
        <div
          style={{
            width: 29,
            height: 29,
            borderRadius: 8,
            border: `2px solid ${palette.cyan}`,
            transform: 'rotate(45deg)',
          }}
        />
        <span style={{fontSize: 23, fontWeight: 800, letterSpacing: 1.2}}>BI-WIKI</span>
      </div>
      <div
        style={{
          position: 'absolute',
          right: 74,
          top: 62,
          color: palette.muted,
          fontSize: 16,
          fontFamily: monoFamily,
          letterSpacing: 2,
        }}
      >
        {page}
      </div>
      {children}
    </AbsoluteFill>
  );
};

const Accent: React.FC<{children: React.ReactNode; color?: string}> = ({children, color = palette.cyan}) => (
  <span style={{color}}>{children}</span>
);

const QuestionScene: React.FC = () => {
  const frame = useTimelineFrame();
  return (
    <Frame page="01 / START WITH EVIDENCE" accent={palette.cyan}>
      <div style={{position: 'absolute', left: 120, top: 245}}>
        <Headline kicker="A BUSINESS QUESTION" width={820} sub="先接地，再分析。">
          不从<Accent>猜测</Accent>开始
        </Headline>
      </div>
      <Browser title="分析问题" delay={18} style={{position: 'absolute', left: 1030, top: 260, width: 700, height: 385}}>
        <div style={{padding: '48px 44px'}}>
          <div style={{fontSize: 17, color: palette.muted, fontFamily: monoFamily}}>QUESTION</div>
          <div style={{fontSize: 33, fontWeight: 760, lineHeight: 1.45, marginTop: 22}}>
            上周登录活跃
            <br />
            为什么下降？
          </div>
          <div style={{marginTop: 34, ...enter(frame, 34)}}>
            <Pill color={palette.cyan}>需要证据，而不是猜测</Pill>
          </div>
        </div>
      </Browser>
    </Frame>
  );
};

const SemanticScene: React.FC = () => {
  const items = [
    ['表', '数据结构', palette.blue],
    ['指标', '业务口径', palette.cyan],
    ['术语', '业务语言', palette.violet],
  ] as const;
  return (
    <Frame page="02 / SEMANTIC CONTEXT" accent={palette.violet}>
      <div style={{position: 'absolute', left: 116, top: 155}}>
        <Headline kicker="TURN FRAGMENTS INTO CONTEXT" width={1410} sub="让数据结构、指标口径和业务术语，成为同一份可理解的上下文。">
          把知识变成<Accent color={palette.violet}>语义</Accent>
        </Headline>
      </div>
      <div style={{position: 'absolute', left: 116, right: 116, top: 590, display: 'flex', gap: 34}}>
        {items.map(([title, sub, color], index) => (
          <React.Fragment key={title}>
            <Panel style={{width: 390, height: 214, padding: '30px 34px', borderTop: `3px solid ${color}`}} delay={25 + index * 14}>
              <div style={{fontFamily: monoFamily, color, fontSize: 18}}>SEMANTIC / 0{index + 1}</div>
              <div style={{fontSize: 40, fontWeight: 800, marginTop: 30}}>{title}</div>
              <div style={{fontSize: 22, color: palette.muted, marginTop: 10}}>{sub}</div>
            </Panel>
            {index < 2 ? <div style={{alignSelf: 'center', color: palette.muted, fontSize: 34}}>→</div> : null}
          </React.Fragment>
        ))}
      </div>
    </Frame>
  );
};

const SearchScene: React.FC = () => {
  const frame = useTimelineFrame();
  return (
    <Frame page="03 / RETRIEVE THE RIGHT CONTEXT" accent={palette.violet}>
      <div style={{position: 'absolute', left: 116, top: 185}}>
        <Headline kicker="HYBRID SEARCH + GRAPH + LINEAGE" width={770} sub="先确定正确的表、指标和口径。">
          找到<Accent color={palette.violet}>正确上下文</Accent>
        </Headline>
      </div>
      <Browser title="语义检索" delay={10} style={{position: 'absolute', left: 1010, top: 175, width: 760, height: 650}}>
        <div style={{padding: 30}}>
          <div style={{padding: '19px 22px', borderRadius: 15, background: '#071525', border: `1px solid ${palette.cyan}55`, fontSize: 23}}>
            <TypeLine text="登录活跃下降" start={16} />
          </div>
          {['bi_test.gameserver_login_benchmark', '登录角色数 DAU / 组合去重', '角色唯一键 / roleid + zoneid'].map((text, index) => (
            <div key={text} style={{marginTop: 19, padding: '18px 20px', borderRadius: 14, background: 'rgba(255,255,255,.04)', ...enter(frame, 42 + index * 12)}}>
              <div style={{fontSize: 20, fontWeight: 720}}>{text}</div>
              <div style={{fontSize: 15, color: palette.muted, marginTop: 7}}>语义关联已就绪</div>
            </div>
          ))}
        </div>
      </Browser>
    </Frame>
  );
};

const GuardrailScene: React.FC = () => (
  <Frame page="04 / GROUNDED SQL" accent={palette.amber}>
    <div style={{position: 'absolute', left: 116, top: 165}}>
      <Headline kicker="AGENT WITH GUARDRAILS" width={830} sub="SQL 只能引用已接地的语义上下文，并经过执行前校验。">
        只生成<Accent color={palette.amber}>可执行 SQL</Accent>
      </Headline>
    </div>
    <Browser title="Agent / validate before execution" delay={12} style={{position: 'absolute', left: 1010, top: 170, width: 760, height: 680}}>
      <div style={{padding: 30, fontFamily: monoFamily, fontSize: 19, lineHeight: 1.7}}>
        <div style={{color: palette.muted}}>SELECT zoneid, COUNT(DISTINCT roleid)</div>
        <div style={{color: palette.muted}}>FROM gameserver_login_benchmark</div>
        <div style={{color: palette.muted}}>WHERE dt = '2024-06-10'</div>
        <div style={{color: palette.cyan}}>GROUP BY zoneid LIMIT 100</div>
        <div style={{height: 1, background: palette.line, margin: '34px 0'}} />
        <div style={{display: 'flex', flexWrap: 'wrap', gap: 12}}>
          <Pill color={palette.lime}>只读</Pill>
          <Pill color={palette.lime}>白名单</Pill>
          <Pill color={palette.lime}>LIMIT</Pill>
        </div>
      </div>
    </Browser>
  </Frame>
);

const ExecutionScene: React.FC = () => (
  <Frame page="05 / REAL WAREHOUSE RESULT" accent={palette.lime}>
    <div style={{position: 'absolute', left: 116, top: 175}}>
      <Headline kicker="ONESQL / READ-ONLY EXECUTION" width={790} sub="结果、Query ID 与使用口径一起返回，便于复核与审计。">
        真实数仓，<br /><Accent color={palette.lime}>真实结果</Accent>
      </Headline>
    </div>
    <Panel style={{position: 'absolute', left: 1030, top: 230, width: 650, padding: '38px 42px', borderTop: `3px solid ${palette.lime}`}} delay={18}>
      <div style={{fontFamily: monoFamily, fontSize: 16, color: palette.muted}}>QUERY RESULT</div>
      <div style={{fontSize: 67, fontWeight: 840, color: palette.lime, marginTop: 22}}>39,696,221</div>
      <div style={{fontSize: 23, marginTop: 10}}>DAU / 2024-06-10</div>
      <div style={{height: 1, background: palette.line, margin: '34px 0'}} />
      <div style={{fontFamily: monoFamily, color: palette.muted, fontSize: 16}}>queryId: 9f7a…4c21</div>
      <div style={{marginTop: 18}}><Pill color={palette.lime}>PRESTO · executed</Pill></div>
    </Panel>
  </Frame>
);

const EvolutionScene: React.FC = () => (
  <Frame page="06 / LEARN FROM FAILURE" accent={palette.red}>
    <div style={{position: 'absolute', left: 116, top: 160}}>
      <Headline kicker="EVAL → REVIEW → REFINE → RE-RUN" width={1440} sub="失败不是终点，而是补齐语义、验证修复并留下回归证据的输入。">
        让失败<Accent color={palette.red}>回流为进化</Accent>
      </Headline>
    </div>
    <div style={{position: 'absolute', left: 160, right: 160, top: 620, display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
      {['Eval', 'Review', 'Refine', 'Re-run'].map((item, index) => (
        <React.Fragment key={item}>
          <Panel style={{width: 250, padding: '28px 26px', textAlign: 'center', borderTop: `3px solid ${index === 0 ? palette.red : palette.cyan}`}} delay={20 + index * 15}>
            <div style={{fontFamily: monoFamily, color: palette.muted, fontSize: 15}}>0{index + 1}</div>
            <div style={{fontSize: 31, fontWeight: 790, marginTop: 12}}>{item}</div>
          </Panel>
          {index < 3 ? <div style={{fontSize: 34, color: palette.cyan}}>→</div> : null}
        </React.Fragment>
      ))}
    </div>
  </Frame>
);

const FinaleScene: React.FC = () => (
  <Frame page="07 / BI-WIKI" accent={palette.cyan}>
    <div style={{position: 'absolute', left: '50%', top: '47%', transform: 'translate(-50%, -50%)', width: 1500, textAlign: 'center'}}>
      <Headline kicker="KNOWLEDGE → SEMANTICS → ACTION → EVIDENCE" width={1500} align="center" sub="可验证、可审计、可持续进化的数据分析链路。">
        数据分析，<Accent>从此有据可依</Accent>
      </Headline>
      <div style={{marginTop: 46, display: 'flex', justifyContent: 'center', gap: 14}}>
        <Pill>Semantic Layer</Pill>
        <Pill color={palette.violet}>Agent</Pill>
        <Pill color={palette.lime}>Evidence</Pill>
      </div>
    </div>
  </Frame>
);

const SCENES = [QuestionScene, SemanticScene, SearchScene, GuardrailScene, ExecutionScene, EvolutionScene, FinaleScene];

export const ProjectVideoRebuilt: React.FC = () => {
  let from = 0;
  return (
    <AbsoluteFill style={{background: palette.ink}}>
      {CLIPS.map((clip, index) => {
        const start = from;
        from += clip.frames;
        const SceneComponent = SCENES[index];
        return (
          <React.Fragment key={clip.file}>
            <Sequence from={start} durationInFrames={clip.frames} premountFor={30}>
              <SceneComponent />
            </Sequence>
            <Sequence from={start} durationInFrames={clip.frames}>
              <Audio src={staticFile(`audio/${clip.file}`)} volume={0.96} />
            </Sequence>
          </React.Fragment>
        );
      })}
    </AbsoluteFill>
  );
};
