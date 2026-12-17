# 短视频复刻 Skill（viral-video-replica）

> 给一条对标爆款视频 + 自有产品信息，复刻出符合目标风格的带货短视频。
> 产出可直接生成的分镜脚本、逐镜头提示词、成片与验收文档。

一个面向 AI Agent 的短视频复刻工作流 Skill，适用于 **WorkBuddy**（内置调用 Miora 画布）、Claude Code、Codex 等支持 Agent Skills 开放标准的 Agent。

> ## 📖 第一次使用？先看这份！
>
> ### 👉 **[《短视频复刻 Skill · 详细使用说明》](USAGE_GUIDE.md)**
>
> 手把手逐步操作 · 可直接复制的提示词 · 完整 8 步流程 · 实战演练 · FAQ —— 新手强烈建议从这份开始。

核心理念来自两个成熟实践：

- **WorkBuddy + Miora 的 7 步带货工作流**：`想/做分离`——WorkBuddy 负责整理资料、提炼卖点、写脚本、拆分镜；Miora 负责按分镜生图生视频。
- **Hypit 的"克隆的是工作流而不是脚本"**：视频拆解为 footage / captions / B-roll / effects 的完整、可编辑、可复用工作流，内容按"词"而非"秒"对齐。

> **关键原则**：复刻的是"结构与节奏"，不是像素级翻拍；换的是产品/文案/卖点，保留的是让原片吸引人的镜头关系。

---

## 功能特性

- **双通道生成**：默认走 WorkBuddy 内置 Miora（无需另装 App）；可选 Hypit 深度拆解任意爆款、一套工作流批量出 100 变体。
- **轻量模式**：`prompt-only` 只出脚本与提示词包，不消耗任何积分。
- **商品一致性守护**：强制"参考图生图"、参考图用途分别声明、逐镜锁定外观/配色/Logo。
- **可复用模板齐备**：9 份结构化模板覆盖输入登记到验收文档的全流程。
- **质量与合规内建**：逐镜质检清单、广告法红线、失败回退映射表。
- **成本可控**：附积分估算脚本，生成前即可核对预算。

---

## 快速开始

### 1. 安装

**WorkBuddy（推荐）**

方式 A · 从本地添加：下载本仓库 → 在 WorkBuddy 点击「从本地添加技能」→ 选择本仓库目录。

方式 B · 命令行克隆到用户级 skills 目录：

```bash
git clone https://github.com/mryeehee/viral-video-replica.git ~/.workbuddy/skills/viral-video-replica
```

**Claude Code / Codex**

```bash
git clone https://github.com/mryeehee/viral-video-replica.git ~/.claude/skills/viral-video-replica
# 或 Codex
git clone https://github.com/mryeehee/viral-video-replica.git ~/.codex/skills/viral-video-replica
```

也可对 Agent 直接说：`帮我安装这个 skill：https://github.com/mryeehee/viral-video-replica`

### 2. 触发

在对话里加载 skill（或说出触发词），然后提供两类信息：

- **对标爆款视频**：本地文件路径（推荐）/ 可下载链接 / 口播文案 + 关键帧截图。
- **自有产品信息**：商品清晰图 3–5 张（正面/侧面/细节）+ SKU/价格/规格/卖点/目标人群等。

触发词：`短视频复刻`、`爆款复刻`、`做同款`、`拆解爆款`、`镜头语言`、`分镜脚本`、`带货视频`。

### 3. 一句提示词示例

```
这是一个【对标爆款视频】，请用短视频复刻 skill 拆解它的分镜结构和镜头语言，
保留镜头结构、只把展示的产品替换为【我的产品】，
生成一套可直接交付的分镜脚本和验收文档。
```

---

## 核心工作流

```
输入（对标视频 + 自有产品）
  → 1 资料归档 → 2 对标拆解 → 3 卖点迁移 → 4 口播脚本 → 5 拆分镜（关键）
  → 6 生成通道「做」：6A Miora（默认） / 6B Hypit（可选） / prompt-only（跳过）
  → 7 剪辑成片 → 8 逐镜质检 + 合规复核 → 成片
```

- 前 5 步在 WorkBuddy 用提示词完成（产出 01–05 文档）。
- 第 6 步交给生成通道产出图片/视频素材。
- 第 7、8 步回到 WorkBuddy 剪辑 + 人工复核。

**轻量模式**：当 `channel=prompt-only` 或用户只要脚本时，第 5 步后即交付提示词包 + 分镜表 + 验收文档，跳过 6–7 步。

---

## 生成通道对比

| 通道 | 适用场景 | 调用方式 | 成本 |
|---|---|---|---|
| `workbuddy-miora`（默认） | 单条/少量、从商品图出发、要快 | WorkBuddy「新建任务→设计创意→生成图片/生成视频」，底层 MCP 调 Miora 画布 | 5s 视频≈60 积分、图≈6 积分、21s 成片≈300 积分 |
| `hypit` | 深度拆解任意爆款、词级对齐、一套工作流 100 变体 | `npx skills add hypit-ai/hypit -g` 安装，`/hypit Clone this video:...` 调用 | Hypit 免费；Agent 与模型服务（HypiHub/BYOK）另计 |
| `prompt-only` | 只要脚本/提示词，不消耗积分 | 直接产出文档 | 0 |

---

## 输入参数速查

| 参数 | 必填 | 默认 | 说明 |
|---|---|---|---|
| `reference_video` | 三选一 | — | 本地路径 / URL / 文案+截图 |
| `product_images` | 强建议必填 | — | 商品清晰图 3–5 张，商品一致性的命脉 |
| `product_facts` | 部分必填 | — | SKU/价格/规格/卖点/人群/场景/竞品差异 |
| `channel` | 否 | `workbuddy-miora` | `workbuddy-miora` / `hypit` / `prompt-only` |
| `clone_level` | 否 | `structure` | `structure`（借结构节奏）/ `full`（连钩子字幕 BGM） |
| `aspect_ratio` | 否 | `9:16` | 竖屏短视频默认值 |
| `duration` | 否 | `20–30s` | 口播脚本时长，单镜视频 4–15s |
| `shot_count` | 否 | `5` | 分镜数，4–6 最稳 |
| `language` | 否 | `中文` | — |
| `deliverable` | 否 | `成品` | `成品` / `可编辑稿` |

完整字段与配置建议见 [`references/02-inputs-and-config.md`](references/02-inputs-and-config.md)。

---

## 输出交付物

| 文件 | 内容 |
|---|---|
| `01_商品信息表.md` | 结构化商品事实底座，缺失标"待补充/需核实" |
| `02_对标镜头结构拆解.md` | 逐镜拆解 + 结构骨架 + 镜头响应关系 |
| `03_卖点迁移表.md` | 4 个卖点 + 视觉化表达 + 替换映射 |
| `04_口播脚本.md` | 「时间轴｜口播文案｜对应画面」三列表 |
| `05_分镜脚本表.md` | 4–6 镜，每镜时长/景别/画面/运镜/字幕/参考图用途 |
| `06_逐镜提示词包.md` | 每镜生图 + 生视频提示词 |
| `07_验收清单.md` | 逐镜质检 + 合规清单 |
| `08_成片.mp4` | 走生成通道时的成片 + Miora 画布产物 |

模板位于 [`assets/`](assets/)，按结构填充即可。

---

## 质量校验与合规

发布前必过：

- 卖点真实、无夸大；商品外观/配件/Logo 前后一致；
- 口型字幕自然无错别字；镜头能接上、节奏不拖沓；
- 对标结构与节奏确已迁移（而非仅换皮）；
- **广告合规**：绝对化用语（最/第一/国家级/顶级/唯一）、医疗功效类表述必须删除；
- 对标视频版权、肖像、音乐已自查；AI 生成内容按平台要求标识；
- **实际观看成片**（Done means watched）后再交付。

问题定位到对应环节局部修复，不整条推倒重来。详见 [`references/05-quality-checklist.md`](references/05-quality-checklist.md)。

---

## 常见失败速查

| 问题 | 对策 |
|---|---|
| 商品前后变样 | 改用参考图生图，提示词强化一致性，补清晰商品图 |
| 视频生成失败（WB 内置 H3） | 把 H3 官方文档喂给 Agent，或加载 `miora-video-studio` 补参数闸门 |
| 参数报错 | 补齐四参数：生成模式、分辨率、时长(4–15s)、画幅 |
| 画布内改不了 | WorkBuddy 内 Miora 画布只读，去独立站 miora.design 或对话里局部重做 |
| 积分超支 | 先 `prompt-only` 审提示词，先出 1 张样图再扩展整套 |
| 合规风险 | 建立自有禁用词库，发布前人工复核 |

完整对照见 [`references/06-failure-handling.md`](references/06-failure-handling.md)。

---

## 成本估算工具

```bash
python scripts/cost_estimator.py --shots 5 --video-shots 4 --image-shots 4 --budget 300
```

按分镜配置估算 WorkBuddy 调用 Miora 的积分消耗，生成前核对预算。

---

## 目录结构

```
viral-video-replica/
├── SKILL.md                          # skill 元数据与主干指令
├── references/
│   ├── 01-core-workflow.md           # 7 步完整流程与逐步提示词
│   ├── 02-inputs-and-config.md       # 输入字段全表与配置建议
│   ├── 03-workbuddy-miora.md         # Miora 安装/WorkBuddy 集成/MCP/画布/积分
│   ├── 04-hypit-and-peers.md         # Hypit 与 director-skills 同类工具
│   ├── 05-quality-checklist.md       # 质检 + 合规 + 验收标准
│   ├── 06-failure-handling.md        # 失败对照表
│   └── 07-boundaries-and-optimization.md  # 边界/优化/补充关键点
├── assets/                           # 9 个可复用文档模板
├── scripts/
│   └── cost_estimator.py             # 积分估算脚本
└── README.md
```

---

## 依赖与外部服务

- **必需**：支持 Agent Skills 的 Agent（WorkBuddy / Claude Code / Codex）。
- **默认通道**：WorkBuddy 客户端内置「设计创意」，无需另装 App。
- **Miora 独立站**（可选，用于画布精细编辑）：miora.design，新用户 1000 积分。
- **Hypit 通道**（可选）：`npx skills add hypit-ai/hypit -g`，依赖 Node.js / FFmpeg / headless Chromium / WhisperX。
- **可选增强**：`kangarooking/director-skills` 中的 `miora-video-studio`、`cinematic-asset-prompts`、`action-fight-prompt`、`emotion-performance-director`。

---

## 边界与免责声明

- 复刻结构 ≠ 复制流量：不保证爆款，成功还依赖选题、账号、投放与时机。
- AI 生成不免责：卖点真实性、合规、版权由发布者最终负责。
- 商品一致性依赖高质量商品图；画幅/时长/分辨率受当前模型能力限制。
- 使用第三方模型、素材、字体或工具时，需遵守其各自条款。

---

## 来源

- 微信公众号「云Ai-2047」《WorkBuddy + Miora 全自动出带货视频》
- 腾讯新闻《WorkBuddy 设计创意模式接入 Miora》《WorkBuddy+Miora，下一代爆款短片工作台》
- GitHub：`hypit-ai/hypit`、`kangarooking/director-skills`
- Miora 官网与公开报道

---

MIT License · 作者：mryeehee
