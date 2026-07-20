import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Easing,
  interpolate,
  Sequence,
  spring,
  staticFile,
} from 'remotion';
import {
  Browser,
  Counter,
  enter,
  Headline,
  Orbit,
  Panel,
  Pill,
  PulseDot,
  Scene,
  TypeLine,
} from './components';
import {monoFamily, palette} from './theme';
import {FRAME_SCALE, LOGICAL_FPS, useTimelineFrame} from './timing';

// One continuous CustomVoice narration drives all eight pages. Visual page cuts
// sit at natural sentence pauses detected in that single waveform.
const INTRO = 334;
const PROBLEM = 396;
const SEMANTIC = 484;
const SEARCH = 404;
const AGENT = 500.5;
const EVOLUTION = 393.5;
const SAFETY = 403;
const FINALE = 272;

const PAGE_CLIPS = [
  {frames: 668, id: 'intro'},
  {frames: 792, id: 'problem'},
  {frames: 968, id: 'semantic'},
  {frames: 808, id: 'search'},
  // Agent narration finishes at the 70.62s sentence pause (not 67.56s).
  {frames: 1001, id: 'agent'},
  {frames: 787, id: 'evolution'},
  {frames: 806, id: 'safety'},
  {frames: 544, id: 'finale'},
] as const;

export const TOTAL_FRAMES = PAGE_CLIPS.reduce((total, clip) => total + clip.frames, 0);

const Accent: React.FC<{children: React.ReactNode; color?: string}> = ({
  children,
  color = palette.cyan,
}) => <span style={{color, textShadow: `0 0 34px ${color}44`}}>{children}</span>;

const IntroScene: React.FC = () => {
  const frame = useTimelineFrame();
  const scale = spring({
    fps: LOGICAL_FPS,
    frame,
    config: {damping: 20, stiffness: 55, mass: 1.1},
  });
  const underline = interpolate(frame, [42, 92], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  return (
    <Scene duration={INTRO} accent={palette.cyan}>
      <div
        style={{
          position: 'absolute',
          left: '50%',
          top: '50%',
          width: 1380,
          transform: `translate(-50%, -50%) scale(${0.92 + scale * 0.08})`,
          textAlign: 'center',
        }}
      >
        <div
          style={{
            color: palette.cyan,
            fontFamily: monoFamily,
            letterSpacing: 5,
            fontSize: 20,
            marginBottom: 26,
            ...enter(frame, 6),
          }}
        >
          FROM KNOWLEDGE TO ACTION
        </div>
        <div
          style={{
            fontSize: 102,
            fontWeight: 850,
            lineHeight: 1.08,
            letterSpacing: -5,
            ...enter(frame, 14, 46),
          }}
        >
          让 BI 知识
          <br />
          <Accent>真正能够执行</Accent>
        </div>
        <div
          style={{
            width: 650 * underline,
            height: 3,
            margin: '34px auto 0',
            background: `linear-gradient(90deg, transparent, ${palette.cyan}, ${palette.violet}, transparent)`,
            boxShadow: `0 0 22px ${palette.cyan}99`,
          }}
        />
        <div
          style={{
            marginTop: 30,
            fontSize: 27,
            color: palette.muted,
            ...enter(frame, 54),
          }}
        >
          自进化 BI 语义层 <span style={{opacity: 0.45}}>×</span> 可执行数据分析 Agent
        </div>
      </div>
      <div style={{position: 'absolute', left: 140, top: 225}}>
        <Orbit radius={112} color={palette.blue} speed={0.8} />
      </div>
      <div style={{position: 'absolute', right: 335, bottom: 220}}>
        <Orbit radius={82} color={palette.violet} speed={-1.1} />
      </div>
    </Scene>
  );
};

const ProblemScene: React.FC = () => {
  const frame = useTimelineFrame();
  const cards = [
    {label: '表结构', sub: '散落在数仓', color: palette.blue, x: 1100, y: 230, rot: -4},
    {label: '指标口径', sub: '藏在文档', color: palette.violet, x: 1370, y: 420, rot: 5},
    {label: '业务术语', sub: '依赖口口相传', color: palette.amber, x: 1025, y: 575, rot: 3},
    {label: '查询经验', sub: '只存在人脑中', color: palette.red, x: 1350, y: 720, rot: -5},
  ];
  return (
    <Scene duration={PROBLEM} accent={palette.red}>
      <div style={{position: 'absolute', left: 100, top: 255}}>
        <Headline
          kicker="THE REAL BOTTLENECK"
          width={820}
          sub="不是没有数据，而是知识、口径与执行彼此断裂。"
        >
          数据很多，
          <br />
          <Accent color={palette.red}>答案却很远</Accent>
        </Headline>
      </div>
      {cards.map((card, i) => {
        const p = interpolate(frame, [22 + i * 12, 52 + i * 12], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
          easing: Easing.out(Easing.cubic),
        });
        return (
          <div
            key={card.label}
            style={{
              position: 'absolute',
              left: card.x,
              top: card.y,
              width: 350,
              padding: '29px 30px',
              borderRadius: 22,
              background: `${card.color}12`,
              border: `1px solid ${card.color}55`,
              boxShadow: '0 24px 60px rgba(0,0,0,.28)',
              opacity: p,
              transform: `translateY(${(1 - p) * 42}px) rotate(${card.rot * p * 0.6}deg)`,
            }}
          >
            <div style={{fontSize: 27, fontWeight: 760, color: card.color}}>{card.label}</div>
            <div style={{fontSize: 20, color: palette.muted, marginTop: 8}}>{card.sub}</div>
          </div>
        );
      })}
      <div
        style={{
          position: 'absolute',
          left: 925,
          top: 155,
          height: 730,
          width: 1,
          background: `linear-gradient(transparent, ${palette.red}66, transparent)`,
          ...enter(frame, 10),
        }}
      />
    </Scene>
  );
};

const FlowArrow: React.FC<{delay: number; color?: string}> = ({delay, color = palette.cyan}) => {
  const frame = useTimelineFrame();
  const p = interpolate(frame, [delay, delay + 24], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  return (
    <div style={{width: 120, position: 'relative', opacity: p}}>
      <div style={{height: 2, width: `${p * 100}%`, background: color, boxShadow: `0 0 12px ${color}`}} />
      <div
        style={{
          position: 'absolute',
          right: 0,
          top: -6,
          width: 12,
          height: 12,
          borderTop: `2px solid ${color}`,
          borderRight: `2px solid ${color}`,
          transform: 'rotate(45deg)',
        }}
      />
    </div>
  );
};

const SemanticScene: React.FC = () => {
  const nodes = [
    {icon: '01', title: '动态采集', sub: '数据源 · 文档 · Schema', color: palette.blue},
    {icon: '02', title: '语义建模', sub: 'Entity · Metric · Glossary', color: palette.cyan},
    {icon: '03', title: '知识关联', sub: '图谱 · 血缘 · 口径', color: palette.violet},
    {icon: '04', title: '可执行上下文', sub: 'Agent-ready semantics', color: palette.lime},
  ];
  return (
    <Scene duration={SEMANTIC} accent={palette.blue}>
      <div style={{position: 'absolute', left: 100, top: 155}}>
        <Headline
          kicker="SEMANTIC FOUNDATION"
          width={1500}
          sub="把原始元数据，变成 Agent 可以理解、检索、校验和执行的业务语义。"
        >
          一条持续生长的 <Accent>BI 语义生产线</Accent>
        </Headline>
      </div>
      <div
        style={{
          position: 'absolute',
          left: 95,
          right: 95,
          top: 600,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
        }}
      >
        {nodes.map((node, i) => (
          <React.Fragment key={node.title}>
            <Panel
              delay={34 + i * 18}
              style={{
                width: 330,
                height: 212,
                padding: '26px 28px',
                boxSizing: 'border-box',
                borderTop: `3px solid ${node.color}`,
              }}
            >
              <div style={{fontFamily: monoFamily, fontSize: 17, color: node.color}}>{node.icon}</div>
              <div style={{fontSize: 30, fontWeight: 780, marginTop: 28}}>{node.title}</div>
              <div style={{fontSize: 18, color: palette.muted, marginTop: 11}}>{node.sub}</div>
            </Panel>
            {i < nodes.length - 1 ? <FlowArrow delay={55 + i * 18} color={node.color} /> : null}
          </React.Fragment>
        ))}
      </div>
    </Scene>
  );
};

const SearchScene: React.FC = () => {
  const frame = useTimelineFrame();
  const results = [
    ['bi_test.gameserver_login_benchmark', 'Entity · 语义完整', 96],
    ['登录角色数 DAU', 'Metric · 组合去重', 91],
    ['角色唯一键', 'Glossary · roleid + zoneid', 86],
  ] as const;
  return (
    <Scene duration={SEARCH} accent={palette.violet}>
      <div style={{position: 'absolute', left: 100, top: 148}}>
        <Headline
          kicker="GROUND EVERY ANSWER"
          width={650}
          sub="关键词、向量、权威度与显式标识共同排序；图谱和血缘补足关系。"
          delay={2}
        >
          搜得到，
          <br />
          更要<Accent color={palette.violet}>找得准</Accent>
        </Headline>
        <div style={{display: 'flex', gap: 12, marginTop: 35, ...enter(frame, 25)}}>
          <Pill>Hybrid Search</Pill>
          <Pill color={palette.violet}>Graph + Lineage</Pill>
        </div>
      </div>
      <Browser
        title="语义检索 / hybrid search"
        delay={8}
        style={{position: 'absolute', right: 95, top: 172, width: 1030, height: 735}}
      >
        <div style={{padding: 30}}>
          <div
            style={{
              height: 66,
              borderRadius: 16,
              background: '#081827',
              border: `1px solid ${palette.cyan}55`,
              display: 'flex',
              alignItems: 'center',
              padding: '0 22px',
              fontSize: 21,
              boxShadow: `0 0 35px ${palette.cyan}11`,
            }}
          >
            <span style={{color: palette.cyan, marginRight: 14}}>⌕</span>
            <TypeLine text="登录 benchmark 表的 DAU 口径" start={15} />
          </div>
          <div style={{display: 'grid', gridTemplateColumns: '1.45fr .8fr', gap: 22, marginTop: 24}}>
            <div>
              {results.map(([name, type, score], i) => (
                <div
                  key={name}
                  style={{
                    padding: '21px 20px',
                    borderBottom: `1px solid ${palette.line}`,
                    ...enter(frame, 35 + i * 10, 18),
                  }}
                >
                  <div style={{display: 'flex', justifyContent: 'space-between', gap: 18}}>
                    <div style={{fontFamily: monoFamily, fontSize: 17, color: palette.text}}>{name}</div>
                    <div style={{fontFamily: monoFamily, color: palette.lime}}>{score}</div>
                  </div>
                  <div style={{color: palette.muted, fontSize: 16, marginTop: 8}}>{type}</div>
                </div>
              ))}
            </div>
            <div style={{position: 'relative', minHeight: 420}}>
              {[
                {x: 105, y: 60, t: 'DAU', c: palette.violet},
                {x: 15, y: 205, t: '登录表', c: palette.cyan},
                {x: 175, y: 235, t: '角色键', c: palette.blue},
                {x: 95, y: 360, t: '区服', c: palette.lime},
              ].map((n, i) => (
                <div
                  key={n.t}
                  style={{
                    position: 'absolute',
                    left: n.x,
                    top: n.y,
                    width: 105,
                    height: 105,
                    borderRadius: '50%',
                    border: `1px solid ${n.c}88`,
                    background: `${n.c}18`,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    fontSize: 17,
                    fontWeight: 700,
                    color: n.c,
                    ...enter(frame, 45 + i * 8, 15),
                  }}
                >
                  {n.t}
                </div>
              ))}
              <svg style={{position: 'absolute', inset: 0, opacity: 0.5}} width="320" height="470">
                <line x1="158" y1="112" x2="67" y2="257" stroke={palette.cyan} />
                <line x1="158" y1="112" x2="227" y2="287" stroke={palette.violet} />
                <line x1="67" y1="257" x2="147" y2="412" stroke={palette.blue} />
                <line x1="227" y1="287" x2="147" y2="412" stroke={palette.lime} />
              </svg>
            </div>
          </div>
        </div>
      </Browser>
    </Scene>
  );
};

const AgentScene: React.FC = () => {
  const frame = useTimelineFrame();
  const steps = [
    ['search_tables', '检索候选表', palette.blue],
    ['get_semantics', '读取粒度与指标口径', palette.cyan],
    ['validate_sql', '只读 / 白名单 / LIMIT', palette.amber],
    ['run_sql', 'OneSQL · PRESTO', palette.violet],
    ['finalize', '基于真实数字回答', palette.lime],
  ] as const;
  return (
    <Scene duration={AGENT} accent={palette.cyan}>
      <div style={{position: 'absolute', left: 95, top: 145}}>
        <Headline
          kicker="EXECUTABLE DATA AGENT"
          width={1720}
          sub="从自然语言，到接地 SQL、真实执行、自纠错与证据化回答。"
        >
          不只回答知识，<Accent>直接完成查数</Accent>
        </Headline>
      </div>
      <Browser
        title="分析 / Agent Loop"
        delay={15}
        style={{position: 'absolute', left: 95, top: 425, width: 1115, height: 555}}
      >
        <div style={{padding: 26}}>
          <div
            style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              padding: '15px 18px',
              border: `1px solid ${palette.violet}55`,
              background: `${palette.violet}12`,
              borderRadius: 14,
            }}
          >
            <span style={{fontSize: 19}}>2024-06-10，登录 DAU 和登录次数是多少？</span>
            <Pill color={palette.violet} style={{padding: '7px 12px', fontSize: 14}}>
              登录活跃分析 · v1
            </Pill>
          </div>
          <div style={{display: 'grid', gridTemplateColumns: '.85fr 1.15fr', gap: 20, marginTop: 19}}>
            <div>
              {steps.map(([id, label, color], i) => {
                const active = frame >= 48 + i * 28;
                return (
                  <div
                    key={id}
                    style={{
                      display: 'flex',
                      alignItems: 'center',
                      gap: 12,
                      minHeight: 58,
                      opacity: active ? 1 : 0.2,
                      transform: `translateX(${active ? 0 : -15}px)`,
                    }}
                  >
                    <div
                      style={{
                        width: 28,
                        height: 28,
                        borderRadius: 9,
                        background: `${color}22`,
                        border: `1px solid ${color}88`,
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                      }}
                    >
                      {active ? '✓' : '·'}
                    </div>
                    <div>
                      <div style={{fontFamily: monoFamily, color, fontSize: 14}}>{id}</div>
                      <div style={{fontSize: 16, marginTop: 2}}>{label}</div>
                    </div>
                  </div>
                );
              })}
            </div>
            <div
              style={{
                background: '#071522',
                border: `1px solid ${palette.line}`,
                borderRadius: 14,
                padding: 20,
                fontFamily: monoFamily,
                fontSize: 15,
                lineHeight: 1.65,
                color: '#c7d8e5',
              }}
            >
              <div style={{color: palette.violet}}>-- grounded SQL</div>
              <TypeLine
                start={75}
                text="SELECT COUNT(DISTINCT CONCAT(roleid, '_', CAST(zoneid AS VARCHAR))) AS dau, COUNT(*) AS login_cnt"
              />
              <div style={{color: palette.cyan, marginTop: 8}}>
                FROM bi_test.gameserver_login_benchmark
              </div>
              <div style={{color: palette.amber}}>WHERE logymd = '2024-06-10'</div>
              <div style={{color: palette.lime}}>LIMIT 1000</div>
              <div
                style={{
                  marginTop: 22,
                  paddingTop: 17,
                  borderTop: `1px solid ${palette.line}`,
                  display: 'flex',
                  gap: 24,
                  ...enter(frame, 200, 14),
                }}
              >
                <span><PulseDot /> SQL 校验通过</span>
                <span style={{color: palette.muted}}>Query 8f2a91c0</span>
              </div>
            </div>
          </div>
        </div>
      </Browser>
      <div style={{position: 'absolute', right: 95, top: 455, width: 570}}>
        <Panel delay={115} style={{padding: 31, marginBottom: 20}}>
          <div style={{fontFamily: monoFamily, color: palette.muted, fontSize: 15}}>DAU / 2024-06-10</div>
          <div style={{fontSize: 60, fontWeight: 840, marginTop: 9, color: palette.cyan}}>
            <Counter to={39.696} decimals={3} delay={140} suffix="M" />
          </div>
          <div style={{color: palette.muted, marginTop: 8}}>按 roleid + zoneid 组合去重</div>
        </Panel>
        <Panel delay={145} style={{padding: 31}}>
          <div style={{fontFamily: monoFamily, color: palette.muted, fontSize: 15}}>LOGIN EVENTS</div>
          <div style={{fontSize: 60, fontWeight: 840, marginTop: 9, color: palette.lime}}>
            <Counter to={175.112} decimals={3} delay={170} suffix="M" />
          </div>
          <div style={{color: palette.muted, marginTop: 8}}>真实 OneSQL 返回 · 可审计 Query ID</div>
        </Panel>
      </div>
    </Scene>
  );
};

const EvolutionScene: React.FC = () => {
  const frame = useTimelineFrame();
  const rotation = frame * 0.07;
  const cycle = [
    {label: 'Eval', sub: '固定问题集', color: palette.blue, angle: -90},
    {label: 'Review', sub: '定位语义缺口', color: palette.amber, angle: 0},
    {label: 'Refine', sub: '补页 / 富化 / 建模', color: palette.violet, angle: 90},
    {label: 'Re-run', sub: '证明前后提升', color: palette.lime, angle: 180},
  ];
  return (
    <Scene duration={EVOLUTION} accent={palette.lime}>
      <div style={{position: 'absolute', left: 100, top: 160}}>
        <Headline
          kicker="FAILURE-DRIVEN EVOLUTION"
          width={820}
          sub="失败不是终点，而是语义层下一次进化的直接信号。"
        >
          每一次失败，
          <br />
          都让系统<Accent color={palette.lime}>变得更懂业务</Accent>
        </Headline>
      </div>
      <div style={{position: 'absolute', left: 124, top: 610, display: 'flex', gap: 14, ...enter(frame, 30)}}>
        <Pill color={palette.blue}>Chat</Pill>
        <Pill color={palette.violet}>Agent Chain</Pill>
        <Pill color={palette.lime}>Agent Loop</Pill>
      </div>
      <div
        style={{
          position: 'absolute',
          right: 165,
          top: 160,
          width: 720,
          height: 720,
        }}
      >
        <div
          style={{
            position: 'absolute',
            left: 140,
            top: 140,
            width: 440,
            height: 440,
            borderRadius: '50%',
            border: `1px dashed ${palette.cyan}55`,
            transform: `rotate(${rotation}deg)`,
          }}
        />
        <div
          style={{
            position: 'absolute',
            left: 272,
            top: 275,
            width: 178,
            height: 178,
            borderRadius: '50%',
            background: 'linear-gradient(145deg, rgba(86,224,255,.22), rgba(167,131,255,.18))',
            border: `1px solid ${palette.cyan}88`,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            textAlign: 'center',
            fontWeight: 820,
            fontSize: 27,
            boxShadow: `0 0 80px ${palette.cyan}22`,
            ...enter(frame, 18),
          }}
        >
          Semantic
          <br />
          Flywheel
        </div>
        {cycle.map((item, i) => {
          const rad = (item.angle * Math.PI) / 180;
          const x = 360 + Math.cos(rad) * 280 - 90;
          const y = 360 + Math.sin(rad) * 280 - 70;
          return (
            <Panel
              key={item.label}
              delay={35 + i * 20}
              style={{
                position: 'absolute',
                left: x,
                top: y,
                width: 180,
                height: 140,
                padding: '22px 18px',
                boxSizing: 'border-box',
                textAlign: 'center',
                borderTop: `3px solid ${item.color}`,
              }}
            >
              <div style={{fontSize: 26, fontWeight: 790, color: item.color}}>{item.label}</div>
              <div style={{fontSize: 15, color: palette.muted, marginTop: 8}}>{item.sub}</div>
            </Panel>
          );
        })}
      </div>
    </Scene>
  );
};

const SafetyScene: React.FC = () => {
  const frame = useTimelineFrame();
  const shield = spring({
    fps: LOGICAL_FPS,
    frame,
    config: {damping: 20, stiffness: 65, mass: 1.1},
  });
  const items = [
    ['只读 SQL', 'SELECT / WITH only', palette.cyan],
    ['Schema 白名单', '禁止幻觉表字段', palette.blue],
    ['LIMIT + 超时', '控制资源与返回量', palette.amber],
    ['执行总闸', '默认关闭，逐题授权', palette.red],
    ['Query ID', '真实 OneSQL 可审计', palette.violet],
    ['OTel Trace', '每一步都可观察', palette.lime],
  ] as const;
  return (
    <Scene duration={SAFETY} accent={palette.amber}>
      <div style={{position: 'absolute', left: 100, top: 150}}>
        <Headline
          kicker="TRUST BY DESIGN"
          width={1450}
          sub="执行 SQL 是更高风险的能力，因此每一步都必须受控、可见、可回溯。"
        >
          能执行，更要<Accent color={palette.amber}>可信地执行</Accent>
        </Headline>
      </div>
      <div
        style={{
          position: 'absolute',
          left: 100,
          right: 100,
          top: 560,
          display: 'grid',
          gridTemplateColumns: 'repeat(3, 1fr)',
          gap: 18,
        }}
      >
        {items.map(([title, sub, color], i) => (
          <Panel
            key={title}
            delay={34 + i * 10}
            style={{
              height: 135,
              padding: '24px 27px',
              display: 'flex',
              alignItems: 'center',
              gap: 19,
              boxSizing: 'border-box',
            }}
          >
            <div
              style={{
                width: 49,
                height: 49,
                borderRadius: 15,
                border: `1px solid ${color}88`,
                background: `${color}18`,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                color,
                fontWeight: 850,
                transform: `scale(${0.8 + shield * 0.2})`,
              }}
            >
              ✓
            </div>
            <div>
              <div style={{fontSize: 22, fontWeight: 760}}>{title}</div>
              <div style={{fontSize: 16, color: palette.muted, marginTop: 7}}>{sub}</div>
            </div>
          </Panel>
        ))}
      </div>
    </Scene>
  );
};

const FinaleScene: React.FC = () => {
  const frame = useTimelineFrame();
  const caps = [
    '动态采集',
    'Entity / Metric / Glossary',
    '混合检索',
    '图谱与血缘',
    'NL2SQL',
    'OneSQL 执行',
    'ReAct + Skill',
    '分类型 Eval',
    'Review / Refine',
    '用户画像',
    'OpenTelemetry',
    'PostgreSQL 真实语义',
  ];
  return (
    <Scene duration={FINALE} accent={palette.violet}>
      <div
        style={{
          position: 'absolute',
          left: '50%',
          top: 195,
          transform: 'translateX(-50%)',
          width: 1600,
          textAlign: 'center',
        }}
      >
        <Headline
          kicker="ONE SYSTEM. A COMPLETE LOOP."
          width={1600}
          align="center"
          sub="让企业 BI 知识从“被记录”，走向“被理解、被执行、被验证、再进化”。"
        >
          BI-WIKI
          <br />
          <Accent color={palette.violet}>数据分析智能的语义底座</Accent>
        </Headline>
      </div>
      <div
        style={{
          position: 'absolute',
          left: 170,
          right: 170,
          top: 610,
          display: 'flex',
          flexWrap: 'wrap',
          justifyContent: 'center',
          gap: 12,
        }}
      >
        {caps.map((cap, i) => (
          <Pill
            key={cap}
            color={i % 3 === 0 ? palette.cyan : i % 3 === 1 ? palette.violet : palette.lime}
            style={{...enter(frame, 30 + i * 5, 15), fontSize: 16}}
          >
            {cap}
          </Pill>
        ))}
      </div>
      <div
        style={{
          position: 'absolute',
          left: 0,
          right: 0,
          bottom: 72,
          textAlign: 'center',
          fontFamily: monoFamily,
          color: palette.muted,
          letterSpacing: 2.4,
          fontSize: 17,
          ...enter(frame, 110),
        }}
      >
        KNOWLEDGE → SEMANTICS → ACTION → EVIDENCE → EVOLUTION
      </div>
    </Scene>
  );
};

export const ProjectVideo: React.FC = () => {
  let from = 0;
  const scenes = [
    [INTRO, <IntroScene key="intro" />],
    [PROBLEM, <ProblemScene key="problem" />],
    [SEMANTIC, <SemanticScene key="semantic" />],
    [SEARCH, <SearchScene key="search" />],
    [AGENT, <AgentScene key="agent" />],
    [EVOLUTION, <EvolutionScene key="evolution" />],
    [SAFETY, <SafetyScene key="safety" />],
    [FINALE, <FinaleScene key="finale" />],
  ] as const;
  return (
    <AbsoluteFill style={{background: palette.ink}}>
      <Audio src={staticFile('audio/rich-vivian-continuous.wav')} volume={0.96} />
      {scenes.map(([duration, scene], index) => {
        const start = from;
        from += duration;
        const clip = PAGE_CLIPS[index];
        return (
          <React.Fragment key={clip.id}>
            <Sequence
              from={Math.round(start * FRAME_SCALE)}
              durationInFrames={clip.frames}
              premountFor={60}
            >
              {scene}
            </Sequence>
          </React.Fragment>
        );
      })}
    </AbsoluteFill>
  );
};
