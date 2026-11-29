# HANDOFF · 大学成长地图（Qoder Sites 单版本）

2026-11-27 起只保留 Qoder Sites 这条线。WorkBuddy 资料库版（`__SMART_PAGE__.database`
SDK、6 张数据表、schema/seed/建表工具）与更早的自建服务端（`server.mjs` / `start.cmd` /
`tools/legacy`）已删除，需要考古去 git 历史（`572db42` 及之前）。

---

## 1. 形态与数据层

- `index.html`：HTML + CSS + 应用 JS 一体，插画内联为 data URI，零 CDN/框架。
- `atlas-ai-consult.js`：AI 咨询模块，外链引入（IIFE、零依赖、类名全 `atlas-ai-` 前缀）。
- 数据存浏览器 **localStorage**，无账号体系、无跨设备同步。示例数据内置在页面里，
  带「示例（请替换）」标记，统计默认剔除。
- 挂载链路：页面 `bindAI()` 设置 `window.AtlasAIProvider` → `AtlasAI.mount()`。
  数据桥每次打开面板重新取，改完数据不用重挂。

## 2. 发布与账号

- 发布记录 `.大学成长地图.qoder.site` 绑定**队友的 Qoder 账号**；线上地址
  `https://college-growth-atlas-janhbyll1di.qoder.zone/`。
- 其他账号名下没有这个站点，无法直接更新。更新路径：提交推送 → 队友拉取 → 队友重新发布。
- 发布至少带 `index.html` + `atlas-ai-consult.js` + `assets/flins-idle.webp`、`assets/flins-idle.png`、`assets/flins-avatar.png`（右下角吉祥物与面板头像）。Qoder Sites 整目录托管，外链 JS 与素材正常加载。

## 3. 已知坑（都踩过）

### 3.1 单 HTML 托管必丢外链 JS
「只传一个 HTML」的形态（如 WorkBuddy 资料库上传）不会带 `atlas-ai-consult.js`，
线上 404 → `window.AtlasAI` 不存在，AI 面板与「问AI」全失效。那种形态必须先把模块
内联进 HTML（内联时 `</script` 字面量要转义成 `<\/script`，否则截断页面）。
Qoder Sites 整目录托管无此问题。

### 3.2 平台徽标压住悬浮按钮
Qoder Sites 在右下角注入「Made with Qoder」徽标，挂在 `<html>` 上、DOMContentLoaded
时注入。v1.1.2 的 `avoidBadge()` 用 MutationObserver 观察 documentElement + 延时兜底，
检测到就给 body 加 `atlas-ai-with-badge`，悬浮按钮与面板抬高让位。改徽标相关逻辑时
注意注入时机晚于模块 mount。

### 3.3 改插画要改两处
`assets/*.svg` 是源文件，`index.html` 里已内联成 data URI（4 处）。改了 SVG 必须
重新内联，否则页面不变。

### 3.4 ICS 导出
纯前端生成（Blob 下载）。UTF-8 按 75 字节折行；`TextEncoder` 仅现代浏览器有，
IE 下折行失效——目标环境是现代浏览器，可接受。

### 3.5 中文文件名进 zip
Windows 下打中文名接收方解压可能乱码。工程刻意全用 ASCII 文件名，保持这个约定。

## 4. 怎么验证没改坏

```bash
python tools/check-js.py    # 内联块 + 外链模块语法自检（pip install esprima）
```

浏览器控制台自检钩子：`window.__APP_STATE__()` 应返回启动状态与数据计数，
`window.__APP_ERROR__` 应为空。

冒烟清单：

- [ ] 四视图切换正常，空数据不崩（各视图有空态）
- [ ] 跨月/跨年日期正确（月历切换、倒计时）
- [ ] 批量删除 + 撤销恢复
- [ ] ICS 导出（提醒模式、长赛期单事件）
- [ ] AI 面板开合；未配 Key 时「问AI」预填不丢（v1.1.1）
- [ ] 线上徽标出现时吉祥物让位（v1.1.2；v1.1.7 起是整只立绘，让位到 `bottom:76px`）
- [ ] 输入框随内容长高（长问题到 240px 后内部滚动，不裁字）
- [ ] 发完问题输入框自动清空，可直接输入下一条（v1.1.3）
- [ ] 输入框固定在面板底部，长回答只滚动消息区（v1.1.4）
- [ ] 关掉面板 / 刷新页面后对话记录还在；「清空对话」能删干净（v1.1.4）
- [ ] 底栏只有「清空对话」（有历史时）与「换 Key」（v1.1.5）
- [ ] 窄屏无横向溢出

## 5. 版本

| 版本 | 内容 |
|---|---|
| v1.0.0 | 队友交付的 AI 模块原始版 |
| v1.1.0 | 校园绿 × 液态玻璃外观适配 + Qoder 账号登录状态行 |
| v1.1.1 | 未配 Key 时「问AI」预填问题保留到输入框出现 |
| v1.1.2 | 检测 Qoder Sites 徽标并让位 |
| v1.1.3 | 输入框自动长高（上限 240px / 面板高 32%）+ 发送后清空输入框 |
| v1.1.4 | 输入框移出滚动区、固定在面板底部；对话记录本地留存 + 清空对话 |
| v1.1.5 | 去掉底栏「看清楚要发什么」（对使用者没用），相关样式与预览渲染一并移除 |
| v1.1.6 | 悬浮按钮 SVG 图标换成菲林斯 Q 版待机动画（`assets/flins-idle.webp`，兜底 `flins-idle.png`）；素材由 `tools/build-flins-asset.py` 从原视频生成 |
| v1.1.7 | 去掉胶囊按钮外壳，整块立绘就是入口（206px 高，≈桌宠尺寸），头顶加「点我进行AI咨询」气泡 |
| v1.1.8 | 吉祥物可拖动（位置存 `localStorage["atlas.ai.fab.pos.v1"]`），初始 `bottom:84px` 避开 Qoder 徽标；拖到顶部时气泡翻到脚下 |
| v1.1.9 | 面板开场白「你好，亲爱的先生。需要帮忙吗？」+ 回答改用菲林斯的语气（人设常量 `PERSONA` / `PERSONA_PROMPT`） |

### 关于对话记录存哪

`atlas.ai.history.v1`（localStorage），最多保留 40 条、单条正文截断 12000 字符。
它只在本机、跟着浏览器走；「换 Key」不清它，「清空对话」会删。
Key 单独存在 `atlas.ai.v1`。两者都不经过任何服务器。
吉祥物被拖到的位置存 `atlas.ai.fab.pos.v1`（`{right, bottom}`，相对视口），删掉即回到默认右下角。

### 关于吉祥物拖动（v1.1.8）

按下立绘即进入拖动态，位移 >5px 才算拖，松手后 400ms 内的 click 不打开面板；
位置在拖动/刷新/窗口缩放后都会被夹在视口内（四边留 6px）。改默认落点时动 CSS 的
`.atlas-ai-fab{bottom:...}` 即可，已经拖过的用户仍以存档为准。

### 关于人设（v1.1.9）

`atlas-ai-consult.js` 顶部两块常量决定「谁在说话」：

- `PERSONA`：`name` + `greeting`，用于面板顶部的开场白卡片（纯 UI，不进历史、不发模型）。
- `PERSONA_PROMPT`：拼在 `SYSTEM_PROMPT` 末尾的人设段（身份、语气、敬语频率、不要编造剧情）。
  人物设定参考桌面资料站《旅行者纪行》里的菲林斯页（执灯人、灯塔与墓园、古币宝石、礼数周全）。

换吉祥物时改这两块 + `assets/` 里的三张图即可，其余逻辑不用动。

## 6. 环境

- 浏览器：Chrome / Edge / Safari 现代版本。
- Python 3 + esprima（仅语法自检用，页面本身不依赖）。
- 编码统一 UTF-8。