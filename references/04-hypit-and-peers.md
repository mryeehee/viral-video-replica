# Hypit 及同类短视频复刻工具

## 一、Hypit（hypit-ai/hypit）

面向 Coding Agent（Claude Code、Codex 等）的 AI 视频创作语言与系统。核心卖点：**"1 command, 100 variants"**——丢进一个视频，Agent 把它克隆成完整工作流（footage / captions / B-roll / effects），所有内容按"词"而非"秒"对齐。

- 仓库：https://github.com/hypit-ai/hypit ；官网：https://hypit.ai
- 许可：Hypit Open Source License；输出归用户，第三方模型/服务各有条款。
- 强调：克隆视频是最快入口但非唯一；可从模板或纯描述开始；生成模型可选（纯 MG 工作流不调模型、不产生服务费）。

### 1. 安装

```bash
npx skills add hypit-ai/hypit -g
```

- 这会安装 Hypit Skill。首次使用时 Agent 会检查 Hypit 可执行程序，缺失会协助准备。
- 视频项目可放任意目录。
- Skill 单一副本在 `skills/hypit`，Claude/Codex 用 leaf link 引用：`.claude/skills/hypit -> ../../skills/hypit`、`.codex/skills/hypit -> ../../skills/hypit`。
- Skill 调用命令：`/hypit`。

### 2. 用法示例（原文命令）

克隆指定视频并替换内容：
```
/hypit Clone this video: /path/to/video.mp4, and replace the ranking content with a comparison of Hypit (official website: hypit.ai) with other AI video products.
```

从零生成：
```
/hypit Make a ranking video that puts Hypit in S tier.
```

本 skill 的复刻专用提示词（把对标视频 + 自有产品交给 Hypit）：
```
这是一个【爆款视频】，请用 Hypit 技能帮我拆解它的分镜结构和镜头语言，
然后保留镜头结构、只把展示的产品替换为【我的产品】，
生成一套可直接交付的分镜脚本和验收文档。
```

### 3. 环境与服务

- 依赖：Node.js、FFmpeg、headless Chromium（Puppeteer，`.puppeteerrc.cjs`）、WhisperX（词级对齐）、pnpm/TypeScript 项目结构。
- 模型服务：推荐 **HypiHub**；也可 BYOK 自有 API 或本地模型——告诉 Agent 服务名 + API 文档即可配置连接（`docs/guide/service-partners.md`、`docs/guide/agents.md`）。
- 计费：Hypit 免费，无席位费/渲染费/水印；Coding Agent 与模型服务各自计费。
- SKILL.md 全文结构（供深入理解）：Brief/Treatment 分离；System Relationships（Timeline + Canvas + Extents/Windows）；Direction and its inputs；Understand and adapt（参考视频逐帧+转录网格）；Compose and refine；Standing responsibilities（Money / Existing work / Execution / Secrets / Files are the memory / Project ownership / Done means watched）。
- 关键引用目录：`references/production/*`（system、component-design、timing、builds、studio、rendering、review 等）、`references/creation/*`（reference-video、brief、transformations、script-and-time、project-files）、`references/playbooks/craft/*`（image-direction、voice-direction、video-direction、captions、b-roll、sound-mix 等）、`references/environment/*`（model-and-provider、profile、local-tools、distribution）。
- 示例：`examples/ranking-football`、`examples/podcast`、`examples/interview`（各含 `reference.svml` + README），单条成片成本约 $1.07–1.15。

### 4. 输出是工作流不是脚本文本

Hypit 的"拆解"产出的是可编辑、可重跑的完整工作流：SVML 源文件、组件、Run Candidates、Studio 时间线。适合"多攒模板、换品批量产出"。

---

## 二、同类 / 配套工具（director-skills）

`kangarooking/director-skills`：面向 AI 视频创作的开源 Agent Skills，适用于 Claude Code、Codex、WorkBuddy（支持 Agent Skills 开放标准）。MIT 许可。7 个专项 skill：

| Skill | 作用 | 与本 skill 的关系 |
|---|---|---|
| `seedance-motion-studio` | 品牌宣传片/产品介绍/新闻解说/科普视频的策划制作流程（研究→创意→分镜→参考映射→生成→剪辑→验收） | 目标引擎为 Seedance，可选的高级制作通道 |
| `cinematic-asset-prompts` | 从剧本提取角色/场景/道具/载具，输出中英双语视觉资产提示词 | 强化 Step 1/2 的视觉资产准备 |
| `action-fight-prompt` | 动作打戏提示词（时序拆段、因果链、环境反馈、参考图映射） | 复刻含动作戏的对标视频时调用 |
| `emotion-performance-director` | 情绪/台词→可观察微表演提示词 | 复刻真人表演类视频时调用 |
| `travel-photo-to-video` | 旅拍照片→分镜 + 首帧图生视频提示词 | 图生视频分支参考 |
| `travel-skill` | 真实素材 + AI 镜头混合的文旅宣传片 | 混合素材分支参考 |
| `miora-video-studio` | **专为 WorkBuddy/Miora**：补参数闸门、任务轮询、落盘核验、失败恢复；附 `scripts/miora_watch.py` | **强烈推荐搭配本 skill 使用**，解决"参数是否齐全/任务是否真完成/成片属于哪个并发作业/规格是否一致" |

安装（以 `miora-video-studio` 为例）：
```
帮我安装这个 skill：https://github.com/kangarooking/director-skills/tree/main/miora-video-studio
```
或手动：
```bash
git clone https://github.com/kangarooking/director-skills.git
mkdir -p ~/.codex/skills && cp -R director-skills/miora-video-studio ~/.codex/skills/     # Codex
mkdir -p ~/.claude/skills && cp -R director-skills/miora-video-studio ~/.claude/skills/  # Claude Code
```
WorkBuddy 里用「从本地添加技能」安装下载好的 skill 目录。

---

## 三、通道选型建议

| 场景 | 推荐 |
|---|---|
| 单条带货视频，从商品图出发，要快 | WorkBuddy 内置 Miora（默认）+ 可选 `miora-video-studio` 兜底可靠性 |
| 深度拆解任意爆款、保留词级对齐、批量变体 | Hypit |
| 只要脚本/提示词，不消耗积分 | prompt-only |
| 动作戏/情绪表演/品牌片等专门场景 | 叠加对应 director-skills |
| 追求顶级质感、预算充足 | Seedance / 更强视频模型（经 Hypit 或聚合平台） |
