# 大学成长地图 · 修改日志与项目交接

> 本文件是项目唯一的完整更新日志，合并了原 `HANDOFF.md` 的版本、架构、已知问题与验证记录。后续修改按日期追加。

## 历史修改（2026-11-23 至 2026-11-27）

> 以下内容依据 Git 提交记录与 `HANDOFF.md` 版本表补录。

### 2026-11-23：早期工作台与模块化

- `1971169 未加入智能体_1123`
  - 早期工作台版本，尚未接入 AI 智能体。
- `815f1e5 模块化_1123`
  - 对页面逻辑与资源进行模块化整理。

### 2026-11-26：项目拆分

- `26d4c58 独立的两个项目`
  - 将大学成长地图与 `college-fit-coach` 拆为两个独立项目。

### 2026-11-27：AI 咨询模块与界面适配

- `00533f9 加入AI咨询模块_1127`
  - 新增 `atlas-ai-consult.js` AI 咨询模块。
  - 页面通过 `bindAI()` 设置 `window.AtlasAIProvider`，接入经历、方向、体验卡、机会与专业数据。
  - 新增记录卡片上的「问AI」入口与 AI 面板。
  - 补充 `README.md`、`HANDOFF.md` 和 JavaScript 自检工具。
- AI 模块版本迭代（见 `HANDOFF.md`）
  - `v1.0.0`：AI 咨询模块原始版。
  - `v1.1.0`：完成校园绿 × 液态玻璃外观适配，增加 Qoder 账号登录状态行。
  - `v1.1.1`：修复未配置 Key 时「问AI」预填问题丢失。
  - `v1.1.2`：检测 Qoder Sites 徽标并让悬浮按钮与面板避让。
  - `v1.1.3`：输入框随内容自动长高，发送后清空输入框。
  - `v1.1.4`：输入框固定在面板底部，长回答仅滚动消息区；新增本地对话记录与清空功能。
  - `v1.1.5`：精简底栏，仅保留「清空对话」和「换 Key」。

### 2026-11-27：Qoder Sites 单版本收敛

- `cea5ead 只保留QoderSites单版本_1127`
  - 页面统一为 `index.html + atlas-ai-consult.js` 的纯前端静态形态。
  - 数据存储统一为浏览器 `localStorage`。
  - 删除 WorkBuddy 资料库版、自建服务端、旧版 seed/schema 与 legacy 工具。
  - 插画统一内联为 data URI，页面保持零外部依赖。
- `0361767 移除college-fit-coach_1127`
  - 删除已拆分的 `college-fit-coach` 项目文件。
- `5425e87 文件路径优化1127`
  - 将 `college-growth-atlas/` 下的源码、资源、工具与站点描述文件移动到仓库根目录。
  - 形成当前以根目录 `index.html` 为入口的项目结构。

## 2026-11-28

### 1. 同步发布本地最新版

- `index.html`
  - 同步了本地最新页面文案与功能代码。
  - 增加课程表数据表、课程新增/编辑/删除、本地存储、备份导入兼容。
- `atlas-ai-consult.js`
  - 同步 AI 咨询最新模块，包括输入框行为、对话留存和 Qoder 徽标让位逻辑。
- 发布结果
  - 已更新现有 Qoder Site，地址保持不变：`https://college-growth-atlas-janhbyll1di.qoder.zone/`。

### 2. 首轮问题修复

- `index.html`
  - 性能：减少大面积毛玻璃、持续动画和固定噪点绘制；视图数据变更时只重绘当前视图。
  - 布局：修正 `.grid > .card + .card` 的网格上边距，使「本周聚焦」左右卡片顶部与底部对齐。
  - 课程表：增加按星期和起止日期展开的课程事件，月历与当日详情显示课程。
  - 数据备份：旧备份缺少 `courses` 字段时自动补空数组，避免导入失败。
- `atlas-ai-consult.js`
  - AI 咨询：按钮与面板为 Qoder「Made with Qoder」徽标预留空间。
  - 徽标检测：同时监听节点插入、子树变化和 `id` 属性变化，并增加 CSS `:has()` 兜底。
- 验证结果
  - JavaScript 语法、HTML 标识符、资源引用检查通过。
  - 四个主视图、课程新增/编辑/刷新持久化、跨月课程显示、AI 面板和徽标让位通过浏览器验证。

### 3. 配色主题与方向星图优化

- `index.html`
  - 主题：新增「校园绿」「水墨国风」「神秘美学」「缤纷时刻」「幻彩核」五套配色。
  - 主题：配色统一作用于背景、极光、文字、边框、按钮、星图与状态色，并支持昼夜模式独立切换。
  - 设置：在「设置 → 主题外观」增加配色选择，选择结果保存到 `localStorage`。
  - 星图视觉：增加星点背景、轨道层次、节点光晕、中心核心高亮和选中态。
  - 星图交互：悬停或键盘聚焦显示方向预览；点击节点选中；预览卡可进入未来方向详情并高亮对应卡片。
- 验证结果
  - 五套主题入口、主题切换、浅色/深色模式、刷新后配色保留通过验证。
  - 星图悬停预览、节点选中、详情跳转与高亮通过验证。

### 4. 学期与课程表重构

- `index.html`
  - 数据层：新增 `semester` 学期设置表。
  - 学期设置：支持课表名称、开学日期、期末日期、当前周数、总周数、周末是否有课。
  - 节次时间：支持逐节设置开始/结束时间、增加/删除节次。
  - 课程编辑：支持课程名称、颜色、学分、备注。
  - 多时间段：同一门课可添加多个上课时间段，支持星期、节次范围、起止周、指定周、教室和教师。
  - 指定周：支持 `1-4,6,8-10` 这类不连续周数表达式。
  - 月历展开：根据学期开学日期计算周数，按课程时间段与周数规则生成日历事件。
  - 课程详情：日历事件使用课程颜色，当日详情显示节次、时间、周数、教室和教师。
  - 数据迁移：旧版单字段课程自动转换为多时间段结构，保留原有星期、节次、教室和教师。
  - 备份兼容：旧备份缺少 `semester` 或新版课程字段时自动补齐并迁移。
- 验证结果
  - 学期设置、节次时间修改、双时间段课程、指定周、跨月展开、课程编辑和刷新持久化通过验证。
  - 旧版课程记录自动迁移通过验证。

### 5. 二级视图性能优化

- `index.html`
  - 增加 `VIEW_DIRTY` 视图脏标记，未发生数据变化的视图再次进入时不重复渲染。
  - 移除二级页面大量卡片的逐项弹簧入场、数字滚动和重复布局动画。
  - 降低顶部导航与弹层模糊开销。
  - 对长列表卡片启用 `content-visibility`，减少屏幕外内容绘制。
- 验证结果
  - 过去、现在、未来、总览四个视图切换无运行错误。
  - 未变更的未来视图再次进入时保留原 DOM 节点，确认没有重复渲染。

### 6. 发布产物

- `.gitignore`
  - 忽略 `dist/` 发布产物目录。
- `dist/index.html`
- `dist/atlas-ai-consult.js`
  - 保存本轮已验证的静态发布文件。
- 发布结果
  - 本轮更新已发布到现有 Qoder Site，并通过生产页面结构检查。

### 7. 设置页签显示与滚动修复

- `index.html`
  - 补充全局 `.hidden` 样式，确保设置面板中的隐藏类实际生效。
  - 「主题外观 / 版面模块」切换时只显示对应内容。
  - 切换后自动将设置弹层滚动到对应内容顶部。
  - 重新打开设置时重置弹层滚动位置。
- `CHANGELOG.md`
  - 补录 2026-11-23 至 2026-11-27 的历史修改。
- 验证结果
  - 设置页签显示/隐藏、内容滚动与语法检查通过浏览器验证。

## 2026-11-29

### 8. 右下角 AI 咨询按钮替换为菲林斯 Q 版待机动画

- `assets/flins-idle.webp`
  - 由待机动画视频抠像生成的透明循环动画（61 帧 / 15fps / 144×212）。
- `assets/flins-idle.png`
  - 动画首帧透明静态图，作为 WebP 加载失败时的兜底。
- `tools/build-flins-asset.py`
  - 素材构建脚本：裁掉黑边与背景、连通域抠像、统一画布缩放并导出动画 WebP 与 poster。
- `atlas-ai-consult.js`（v1.1.6）
  - 悬浮按钮原 SVG 闪光图标替换为 Q 版形象 `<img>`，动画 WebP 优先、失败回退静态 PNG。
  - 保留原有胶囊外观、悬停动效、面板开合与徽标让位逻辑；窄屏尺寸自适应。
- 验证结果
  - `tools/check-js.py` 语法自检通过；本地服务下页面、JS、WebP、PNG 均返回 200。
  - 浏览器验证：吉祥物图片加载成功，FAB 点击打开「AI 咨询」面板、关闭恢复正常，控制台无报错。

### 9. 右下角整块换成 Q 版菲林斯立绘 + 头顶气泡

- `atlas-ai-consult.js`（v1.1.7）
  - 去掉绿色胶囊按钮外壳：`.atlas-ai-fab` 改为无背景、无内边距、无文字，整个可点区域就是吉祥物立绘。
  - 立绘高度 206px（素材可见区约 196px），与截图里的桌宠等高；鼠标悬停时整体上浮 6px、按下回落。
  - 新增头顶气泡 `.atlas-ai-fab-bubble`：文案「点我进行AI咨询」，下方带小尖角指向头顶，3 秒上下轻浮动；
    配色跟随站点变量（`--hi` / `--glass-edge` / `--deep`），昼夜主题自动适配。
  - 无障碍：按钮 `title` 与 `aria-label` 均为「点我进行AI咨询」，气泡本身 `aria-hidden`，不重复播报；
    键盘聚焦时显示 2px 焦点环。
  - 窄屏（≤520px）立绘缩到 148px、气泡字号 11.5px；窗口高度 ≤620px 时立绘 150px，避免挡住面板内容。
  - 「Made with Qoder」徽标让位逻辑保留（有徽标时整体抬高到 `bottom:76px`）。
- `index.html`
  - 删掉 `[data-theme="dark"] .atlas-ai-fab` 的深色渐变背景覆盖，否则会重新给立绘套上一层绿色底。
- `README.md`
  - 更新「AI 咨询」入口描述（吉祥物 + 气泡）与徽标让位说明。
- 验证结果
  - `node --check atlas-ai-consult.js` 语法通过。
  - 无头 Edge 截图（1654×979 @1.5x，复刻截图窗口比例）：吉祥物立在右下角、与桌宠等高，气泡与尖角正常；
    深色主题下气泡转为深色卡片、文字仍可读。
  - 390×844 窄屏：立绘 148px、完整落在视口内，无横向溢出。
  - 点击立绘打开「AI 咨询」面板，遮罩与面板层级正常。

### 10. 吉祥物可拖动 + 初始位置抬高

- `atlas-ai-consult.js`（v1.1.8）
  - 初始位置：`bottom` 从 `0` 改为 **84px**，右脚不再压着右下角的 Qoder 徽标；
    检测到徽标时（`atlas-ai-with-badge` 或 `#qoder-sites-watermark`）再抬到 96px。
  - 拖动：`pointerdown/pointermove/pointerup` + `setPointerCapture`，鼠标与触屏都能拖；
    `touch-action:none` 让手机上不会边拖边滚页面，`cursor:grab / grabbing` 给出可拖提示。
  - 防误触：位移超过 5px 才算「拖」，松手后 400ms 内的那次 click 不打开面板；原地点击照常打开。
  - 边界：拖动与恢复位置时都夹在视口内（四边至少留 6px），窗口缩放后自动拉回可视范围。
  - 持久化：位置存 `localStorage["atlas.ai.fab.pos.v1"]`（`{right, bottom}`），刷新/重开浏览器都保持；
    删掉这一项即回到默认右下角。
  - 气泡随位置自适应：拖到视口顶部（头顶空间 < 52px）时，气泡翻到脚下、尖角反向；
    拖动过程中暂停气泡浮动，避免跟手时晃。
  - 手感：拖动时关掉 `:hover` 的上浮，松手后先挂 `.is-settled` 抑制一次悬停回弹，鼠标移开再恢复。
- `README.md` / `HANDOFF.md`
  - 补充「吉祥物可拖动」说明与 v1.1.8 版本行。
- 验证结果
  - `node --check` 与 `tools/check-js.py` 通过。
  - 无头 Edge 合成指针事件：初始 `距底=84 / 距右=18`；拖动 (−360,−150) 后位置精确跟随；
    写入 `{"right":378,"bottom":234}`；刷新后按存档恢复；拖到顶部时 `is-flip=true`。
  - 拖完立刻点击不打开面板、隔 500ms 再点正常打开；1654×979 截图确认初始位置不压徽标区域。

### 11. 菲林斯人设：开场白与回答语气

- `atlas-ai-consult.js`（v1.1.9）
  - 新增 `PERSONA`（`name` / `greeting`）与 `PERSONA_PROMPT`，后者拼在 `SYSTEM_PROMPT` 末尾：
    执灯人身份、礼数周全的措辞、称呼「您」「亲爱的先生」、一段话最多一次敬语、不编造剧情、
    建议仍要具体可执行。
  - 面板打开时在顶部显示开场白卡片（38px 圆形头像 + 「菲林斯」+「你好，亲爱的先生。需要帮忙吗？」）；
    这段只属于界面，不写进对话历史、不发给模型。
  - 助手消息的作者名从「顾问」改为「菲林斯」（卡片提问时仍是「咨询 · 卡片名」）。
  - 顺带修掉一个旧问题：`ask()` 已把本轮提问写进 `history`，`streamChat()` 又追加了一次同样的
    user 消息，导致请求里同一句话出现两遍；现在只发一遍，并把展示用的 `label` 字段剔出请求体。
- `assets/flins-avatar.png`
  - 由 `flins-idle.png` 头部裁切的 96×96 透明头像，用作开场白小头像。
- 验证结果
  - 本地 mock 模型抓包：`messages` = 人设 system + 数据摘要 system + **1 条** user；system 里
    「菲林斯 / 执灯人 / 亲爱的先生 / 提一盏冷蓝色的灯」全部命中；消息里没有 `label` 字段。
  - 无头 Edge 截图：开场白卡片（头像、名字、文案）渲染正常；预置一段历史后，消息作者显示
    「你 / 菲林斯」，气泡与面板布局未变形。
  - `node --check` 与 `tools/check-js.py` 通过。

### 12. 天池作品介绍与公开配图

- `SHOWCASE.md`
  - 新增 Markdown 格式作品介绍，参考天池优秀作品的信息表、使用路径、功能实录、技术实现、Qoder 协作、隐私与不足结构。
  - 正文使用公网图片链接，可直接粘贴到天池文章编辑器。
- `screenshots/overview-starmap.png`
  - 总览与方向星图配图。
- `screenshots/calendar-course.png`
  - 本月安排与个人课程表配图。
- `screenshots/ai-consult.png`
  - AI 咨询面板配图。
- `screenshots/theme-settings.png`
  - 五套主题与设置页配图。
- `README.md`
  - 补充 `SHOWCASE.md` 与 `screenshots/` 文件说明。
- 发布结果
  - 4 张配图已发布到现有 Qoder Site 的 `/screenshots/` 路径。
  - 逐张验证 HTTP 200，线上文件与本地源文件 SHA256 一致。

### 13. 配图按最新版重新截图

- `screenshots/overview-starmap.png`
  - 按最新版重新截取方向星图与默认背景。
- `screenshots/calendar-course.png`
  - 按最新版重新截取本周聚焦、本月安排与课程事件。
- `screenshots/ai-consult.png`
  - 按 v1.1.9 重新截取菲林斯开场白与 AI 咨询配置面板。
- `screenshots/theme-settings.png`
  - 按最新版重新截取五套主题与默认背景设置页。
- `SHOWCASE.md`
  - 继续使用站点 `/screenshots/` 公网路径，并追加 `?v=20261129b` 版本参数，避免天池或浏览器命中旧图缓存。
- 验证结果
  - 4 张图片均已替换为最新版截图，自定义背景为默认无背景状态。

## 项目交接

### 当前形态与数据层

- `index.html`：HTML + CSS + 应用 JS 一体，插画内联为 data URI，零 CDN / 框架。
- `atlas-ai-consult.js`：AI 咨询模块，外链引入，IIFE、零依赖，类名统一使用 `atlas-ai-` 前缀。
- `assets/flins-idle.webp`：菲林斯 Q 版待机动画，透明循环 WebP。
- `assets/flins-idle.png`：待机动画首帧，WebP 加载失败时兜底。
- `assets/flins-avatar.png`：面板开场白使用的 96×96 透明头像。
- `tools/build-flins-asset.py`：从原视频生成吉祥物 WebP、poster 与头像的素材构建脚本。
- 数据存浏览器 `localStorage`，无账号体系、无跨设备同步；示例数据带「示例（请替换）」标记，统计默认剔除。
- AI 挂载链路：页面 `bindAI()` 设置 `window.AtlasAIProvider`，再调用 `AtlasAI.mount()`；每次打开面板重新读取数据摘要。

### 发布与文件要求

- 线上地址：`https://college-growth-atlas-janhbyll1di.qoder.zone/`
- 发布记录：`.大学成长地图.qoder.site`
- 静态发布目录：`dist/`
- 发布至少包含：
  - `index.html`
  - `atlas-ai-consult.js`
  - `assets/flins-idle.webp`
  - `assets/flins-idle.png`
  - `assets/flins-avatar.png`
- Qoder Sites 整目录托管时，外链 JS 与 `assets/` 素材会一起上传。

### 已知问题与注意事项

1. **只上传单个 HTML 会丢失外链模块**
   - `atlas-ai-consult.js` 与 `assets/` 必须随页面一起发布，否则 AI 面板、问 AI 入口和吉祥物会失效。
   - 旧 WorkBuddy 单文件形态曾通过内联脚本规避，但当前 Qoder Sites 版本直接使用外链模块。

2. **Qoder 徽标与右下角吉祥物**
   - 平台会在 `<html>` 上注入 `#qoder-sites-watermark`。
   - 模块通过 MutationObserver、延时兜底和 CSS `:has()` 检测徽标并让位。
   - 吉祥物默认 `bottom:84px`；检测到徽标后抬高，拖过位置后以用户存档为准。

3. **插画源文件与内联资源**
   - `assets/*.svg` 是插画源文件，`index.html` 中已内联为 data URI。
   - 修改 SVG 后必须重新内联，否则页面不会变化。

4. **ICS 导出**
   - 纯前端 Blob 下载，UTF-8 按 75 字节折行。
   - `TextEncoder` 仅现代浏览器支持，目标环境为 Chrome / Edge / Safari 现代版本。

5. **中文文件名**
   - 工程保持 ASCII 文件名，避免 Windows 打包时中文文件名在接收端乱码。

### 本地存储键

| 键 | 用途 |
|---|---|
| `college_growth_atlas_v1` | 工作台全部业务数据 |
| `college_growth_atlas_prefs_v1` | 主题、昼夜模式、背景、总览模块顺序与隐藏状态 |
| `atlas.ai.v1` | 用户配置的百炼 API Key 与模型配置 |
| `atlas.ai.history.v1` | AI 对话记录，最多 40 条，单条正文截断 12000 字符 |
| `atlas.ai.fab.pos.v1` | 吉祥物拖动位置 `{right, bottom}`，删除后恢复默认位置 |

### 吉祥物拖动说明（v1.1.8）

- 按下立绘进入拖动态，位移超过 5px 才算拖动。
- 松手后 400ms 内的 click 不打开面板，避免拖完误触；原地点击正常打开。
- 拖动、刷新和窗口缩放后都会把位置夹在视口内，四边至少留 6px。
- 拖到顶部时头顶空间不足，气泡会自动翻到脚下。
- 改默认落点时调整 `.atlas-ai-fab` 的 `bottom`；已拖动用户仍以 `atlas.ai.fab.pos.v1` 存档为准。

### 菲林斯人设说明（v1.1.9）

- `PERSONA`：控制面板开场白的名字与问候语，只用于 UI，不进入历史、不发送模型。
- `PERSONA_PROMPT`：拼在 `SYSTEM_PROMPT` 末尾，控制回答身份、语气、敬语频率与“不编造剧情”的约束。
- 更换吉祥物时通常只需调整 `PERSONA` / `PERSONA_PROMPT` 和 `assets/` 中的图片。

### 验证清单

```bash
node --check atlas-ai-consult.js
python tools/check-js.py
```

浏览器控制台自检：

- `window.__APP_READY__` 应为 `true`。
- `window.__APP_STATE__()` 应返回启动状态与数据计数。
- `window.__APP_ERROR__` 应为空。

回归检查：

- [ ] 四个主视图切换正常，空数据不崩溃
- [ ] 跨月 / 跨年日期、课表周数与指定周正确
- [ ] 批量删除与撤销恢复正常
- [ ] ICS 导出提醒模式与长赛期规则正常
- [ ] AI 面板开合、问 AI 预填、对话留存与清空正常
- [ ] 吉祥物 WebP / PNG / 头像资源返回 200
- [ ] 吉祥物拖动、位置留存、顶部气泡翻转正常
- [ ] Qoder 徽标出现时吉祥物与面板不重叠
- [ ] 窄屏无横向溢出

### 环境

- 浏览器：Chrome / Edge / Safari 现代版本。
- Python 3 + esprima：仅用于 `tools/check-js.py` 语法自检，页面运行不依赖 Python。
- 编码统一 UTF-8。

