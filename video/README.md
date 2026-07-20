# BI-WIKI Remotion 产品视频

## 成片规格

- Composition：`BIWikiOverview`
- 分辨率：1920×1080
- 帧率：60fps（动画按半帧插值，不是简单倍速）
- 时长：约 106 秒（单条连续 Qwen3 旁白）
- 语言：中文
- 音频：Qwen3-TTS 中文旁白；单条连续讲解，无背景嗡鸣
- 视觉：完整八段原创矢量 UI / 数据动画，无外部版权素材

## 分镜

1. 从知识到行动
2. BI 知识割裂的问题
3. 动态采集与语义生产线
4. 混合检索、图谱与血缘
5. Agent Loop、Skill、NL2SQL 与真实 OneSQL
6. Eval → Review → Refine → Re-run 自进化飞轮
7. SQL 护栏、Query ID 与 OpenTelemetry
8. 能力全景与品牌收束

## 使用

```bash
cd video
npm install
npm run studio
npm run render
npm run still
```

输出：

- `out/bi-wiki-rich-qwen3-vivian-continuous-v2.mp4`
- `out/cover.png`

当前富内容版音频为 `public/audio/rich-vivian-continuous.wav`，生成脚本为
`scripts/generate_qwen_rich_continuous.py`。整片由 Qwen CustomVoice 的固定 speaker `Vivian`
在一次生成中连续讲述；页面切换点落在该音轨检测到的自然句间停顿中。不使用外部版权音乐。
