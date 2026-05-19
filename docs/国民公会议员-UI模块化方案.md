# 《国民公会议员》— UI 模块化方案

| 字段 | 内容 |
|------|------|
| 文档版本 | 1.0.0 |
| 状态 | 已定稿 |
| 配套文档 | 四分法与模块化方案、MVP-PRD、MVP-UI-UX方案、UI 设计说明 |
| 技术栈建议 | Vite + React + TypeScript 竖屏 PWA |

---

## 一、文档目的

本文档定义前端 **UI 层** 的模块化拆分方式，与《四分法与模块化方案》中的 **content 内容拆分** 配套使用。目标：

- 改文案、换图、调整议案/事件顺序时，尽量不动框架组件；
- 后期新增页面（如名单、档案）时，不破坏 MVP 主壳；
- 与 `content → domain → ui → app` 单向依赖一致，便于单测与复用（含 RN）。

---

## 二、总原则（三条铁律）

1. **UI 不碰规则**：R/O/K/W、结局判定、`chamberMood` 仅在 `domain`；UI 只消费 **ViewModel（VM）**。
2. **UI 不碰具体数值与文案**：议案正文、选项文案、`billStance` 仅在 `content`；UI 按 `step` 的 `kind` + `id` 取数。
3. **壳稳定、内容可插拔**：P1 游戏主壳四段式布局固定；换议案/事件 = 换数据 + 换资源 key，不换壳结构。

与 content 侧一致：**各块只写 `imageKey` / `assetKey`，由注册表解析为 URL**；换图改表，不改组件内部路径。

---

## 三、工程分层（与 PRD 对齐）

```
content（纯数据，无 React）
  → flow、opening / bills / midEvents / finale、endingCatalog、assetManifest

domain（规则引擎，零 UI）
  → reducer、applyChoice、selectors（chamberMood、进度文案）、resolveEnding

ui（展示与输入）
  → tokens、primitives、layout、regions、screens、adapters、registries

app（组装与基础设施）
  → 路由、GameRunner、持久化、PWA
```

**依赖方向（单向）：**

- `app` → `ui/screens` → `ui/regions` → `ui/primitives`
- `ui/adapters` → `domain` + `content`
- **禁止** `content`、`domain` 引用 `ui`

---

## 四、推荐目录结构

```text
src/
  content/
    flow.ts
    opening/
    bills/
    midEvents/
    finale/
    endings/
    catalogs/
      endingCatalog.ts
      assetManifest.ts          # imageKey → 逻辑资源名

  domain/
    gameReducer.ts
    selectors.ts
    resolveEnding.ts
    types.ts

  ui/
    tokens/
      colors.css
      typography.css
      spacing.css
      motion.css

    primitives/
      Button/
      Text/
      ScrollArea/
      SafeArea/
      ImageWithFallback/

    layout/
      ScreenFrame.tsx
      StickyFooter.tsx
      GameShellLayout.tsx       # 四段式槽位壳

    regions/
      StatBar/
      ProgressLabel/
      ChamberHero/
      BillPanel/
      ChoiceStack/
      ChoiceButton/

    screens/
      TitleScreen/
      GameShellScreen/
      FinaleScreen/
      EndingScreen/
      SettingsScreen/

    adapters/
      mapGameStateToShellVM.ts
      mapStepToPanelVM.ts
      mapEndingToEndingVM.ts
      resolveChoiceAvatars.ts

    registries/
      assetRegistry.ts
      stepRendererRegistry.ts

    hooks/
      useGameSession.ts
      useChoiceLock.ts

  app/
    router.tsx
    GameRunner.tsx
    providers/
```

---

## 五、四层 UI 模块化

| 层级 | 目录 | 职责 | 后期改动方式 |
|------|------|------|--------------|
| L1 | `tokens/` | 色、字、间距、动效时长 | 改 CSS 变量，全局生效 |
| L2 | `primitives/` | 无业务通用控件 | 新增 Button、Icon 等 |
| L3 | `layout/` + `regions/` | 四段式骨架与功能区 | 调比例、加区域（如顶栏第五维） |
| L4 | `screens/` + `adapters/` | 整页组装、state→props | 新路由页、新映射函数 |

MVP 实现 L1～L4。二期功能（如 SECRET LIST）仅新增 `screens/ListScreen` + 路由，**不修改** `GameShellLayout`。

---

## 六、核心模式 1：GameShellLayout（槽位壳）

P1（议案/开局/中期）与 P2（终局，可选）共用同一布局壳，通过 **slots** 注入内容，避免复制整页 JSX。

| 槽位 | 区域组件 | 视口参考 | 数据来源 |
|------|----------|----------|----------|
| top | ProgressLabel | 顶区 8%～12% | adapter：flow 进度 |
| topRight | StatBar | 同上 | adapter：R/O/K/W |
| hero | ChamberHero | 28%～38vh（终局可 40%～45vh） | domain：`chamberMood` + assetRegistry |
| body | BillPanel | flex 剩余，独立滚动 | content：当前 step 文案 |
| footer | ChoiceStack | 固定底栏 | adapter：choices + avatarKey |

**布局变体：** `GameShellLayout` 接受 `variant?: 'default' | 'finale'` 或 `heroHeight` 等 props，由 `FinaleScreen` 传入，不复制新布局文件。

**交互集中在 regions：**

- `ChamberHero`：crossfade 0.4～0.6s；K 高时 vignette + 轻颗粒
- `ChoiceStack` + `useChoiceLock`：点击后 400～600ms 全局锁定

---

## 七、核心模式 2：GameRunner + stepRendererRegistry

由 `flow` 驱动当前步，UI **不硬编码「第几步」**。

**flow 一步示例：**

```ts
{ kind: 'opening', id: 'O01' }
{ kind: 'bill', id: 'B03' }
{ kind: 'midEvent', id: 'M02' }
{ kind: 'finale', id: 'F01' }
```

**注册表示例：**

| kind | screen | footerMode |
|------|--------|------------|
| opening | shell | choices |
| bill | shell | choices |
| midEvent | shell | choices |
| finale | finale | continue |

**GameRunner 流程：**

1. 读 `state.stepIndex` → `flow[i]`
2. 从 `content` 加载对应 `opening/*`、`bills/*` 等
3. `adapter` 生成 `ShellVM` 或 `FinaleVM`
4. 按 `stepRendererRegistry[kind]` 渲染 `GameShellScreen` / `FinaleScreen`
5. 用户选择 → `dispatch` → reducer 完成 → 解锁 → 步进或进入结局

**新增 step 类型（如二期 `interlude`）：** 增加 content 包 + registry 一行 + 可选新 screen；不改 `ChoiceButton` 内部。

---

## 八、核心模式 3：Adapter（ViewModel）

UI 组件只接收扁平 VM，不直接依赖 `GameState` 内部形状。

**ShellVM（示例）：**

```ts
type ShellVM = {
  progress: { label: string };
  stats: { R: number; O: number; K: number; W: number };
  chamberMood: ChamberMood;
  kLevel: 'normal' | 'high';
  title: string;
  body: string[];
  choices: ChoiceVM[];
};

type ChoiceVM = {
  id: 'agree' | 'oppose' | 'abstain';
  label: string;
  avatarKey: string;
  hidden?: boolean;
};
```

**EndingVM（示例）：**

```ts
type EndingVM = {
  endingId: string;
  title: string;
  body: string[];
  imageKey: string;
};
```

| 变更类型 | 改动位置 | 是否改 React 组件 |
|----------|----------|-------------------|
| 议案文案 | content | 否 |
| 数值规则 | domain | 否（VM 形状不变时） |
| A10 隐藏弃权 | content 标记 + adapter | 通常仅 adapter |
| 顶栏文案「事件/议案」 | adapter | 否 |
| 换主图/结局图 | assetManifest + assetRegistry | 否 |

---

## 九、核心模式 4：资源注册表

**content 侧（策划维护逻辑 key）：**

```ts
// catalogs/assetManifest.ts
export const assets = {
  chamber: { calm: 'chamber_calm', tense: 'chamber_tense', ... },
  avatars: { radical: 'av_radical', conservative: 'av_cons', neutral: 'av_neutral' },
  endings: {
    sacrifice: 'end_sacrifice',
    fallen_ally: 'end_fallen_ally',
    thermidor: 'end_thermidor',
    scapegoat: 'end_scapegoat',
    grey_buffer: 'end_grey_buffer',
  },
};
```

**ui 侧（解析为 URL / import）：**

```ts
// registries/assetRegistry.ts
export function resolveAsset(key: string): string;
```

`ChamberHero`、`ChoiceButton`、`EndingScreen` 均只调用 `resolveAsset(key)`。五结局各一图：仅在 manifest 增加映射，不改 `EndingScreen` 结构。

---

## 十、核心模式 5：选项头像查表

与《UI 设计说明》5.1 一致，独立模块 `resolveChoiceAvatars.ts`：

| billStance | agree | oppose | abstain |
|------------|-------|--------|---------|
| terror | 激进 | 保守 | 中立 |
| order | 保守 | 激进 | 中立 |

- 支持 content 字段 `choiceAvatarOverride` 覆盖单选项。
- A10：`adapter` 将 `abstain` 的 `hidden: true`。
- 表数据可逐步迁入 content；UI 只负责查表 + 传 `avatarKey`。

---

## 十一、样式模块化

| 方式 | 说明 |
|------|------|
| Design Tokens | `ui/tokens/*.css` 使用 CSS 变量，与《MVP-UI-UX方案》色板一致 |
| 组件样式 | 各组件 `*.module.css`，只引用 `var(--*)` |
| 布局变体 | `data-variant="finale"` 或 props 控制 hero 高度 |
| 动效 | 集中在 `motion.css`；区域组件引用 `var(--transition-crossfade)` 等 |

避免巨型全局样式文件；换肤只改 tokens。

---

## 十二、页面模块与 MVP 映射

| 页面 ID | Screen | 使用的 layout / regions |
|---------|--------|-------------------------|
| P0 | TitleScreen | ScreenFrame + primitives |
| P1 | GameShellScreen | GameShellLayout + 全部 regions |
| P2 | FinaleScreen | GameShellLayout（variant=finale）+ 简 footer |
| P3 | EndingScreen | ScreenFrame + Hero + 正文 + StickyFooter |
| P4 | SettingsScreen | 配置驱动列表 `settingsItems[]` |

**MVP 不做：** ListScreen、DossierScreen、BottomTabNav（二期按本方案扩展）。

---

## 十三、与四分法 content 的对接

| 四分法 | content 目录 | UI 表现 | flow kind |
|--------|----------------|---------|-----------|
| ① 初始事件 | opening/* | P1 壳 + choices | opening |
| ② 时间线议案 | bills/* | P1 壳；A10 由 content/adapter 控制 | bill |
| ③ 中期事件 | midEvents/* | P1 壳 | midEvent |
| ④ 结尾 | finale/* + endings/* | P2 → P3 | finale → ending（domain 解析） |

改时间线：只改 `flow.ts` 与各 content 文件；`GameRunner` 自动跟随。

---

## 十四、状态与交互模块

| 模块 | 职责 |
|------|------|
| `useGameSession()` | 提供 `state`、`dispatch`、`currentStep` |
| `useChoiceLock(ms)` | 返回 `locked`、`withLock(fn)`，默认 400～600ms |
| `app/GameRunner` | dispatch 后等待 reducer 完成再解锁、步进 |

防连点、主图 crossfade、K overlay 不散落在 screen 内，集中在 hooks / regions。

---

## 十五、测试策略

| 测试对象 | 层级 | 方式 |
|----------|------|------|
| reducer、结局判定 | domain | 单元测试 |
| flow id 引用、bill 条数 | content | 校验脚本 / 单测 |
| mapStepToPanelVM、avatarForChoice | ui/adapters | 单元测试 |
| StatBar、ChoiceStack | ui/regions | 传入固定 VM 的快照 / Storybook |

组件测试 **不构造完整 GameState**，只测 VM → 渲染。

---

## 十六、后期常见变更对照表

| 需求 | 改动位置 |
|------|----------|
| 新增议案 | content/bills + flow.ts |
| 换五结局插图 | assetManifest |
| 顶栏增加属性维度 | domain + StatBar + adapter |
| 终局 Hero 更高 | GameShellLayout variant 或 FinaleScreen props |
| 加秘密名单页 | 新 screens/ListScreen + router（不动主壳） |
| 全局换配色 | ui/tokens only |
| 选项从 3 个变 4 个 | ChoiceStack + content schema + adapter |

---

## 十七、实施顺序（建议）

1. `tokens` + `primitives`（Button、ImageWithFallback、SafeArea）
2. `GameShellLayout` + `regions`（假 VM 联调）
3. `adapters` + `assetRegistry`
4. `GameRunner` + `flow` 打通一条议案
5. `EndingScreen` + 五结局映射
6. `TitleScreen`、`SettingsScreen`

每步可独立验收，避免一次性堆叠所有页面。

---

## 十八、明确边界（Negative）

- 不在 `ChoiceStack`、`BillPanel` 内写 `if (stepIndex === 7)` 类流程分支。
- 不在 UI 组件内写 `R += 2` 或结局条件判断。
- 不在组件内硬编码 `/assets/chamber/tense.png` 路径（必须经 registry）。
- domain / content 不 import React。

---

## 十九、一句话总结

**四块 content 各管数据，一条 flow 串顺序，domain 统一算属性与终局；UI 用壳 + 区域 + 适配器 + 注册表拼装画面，换文案换图加页面只动对应层，不动主壳框架。**

---

## 二十、给执行方的一句指令

> 按本文档搭建 `src/ui`：`tokens` → `primitives` → `layout/regions` → `adapters/registries` → `screens`；`app/GameRunner` 由 flow 驱动；与《MVP-UI-UX方案》四段式主壳及五结局各一图一致；遵守 content → domain → ui → app 单向依赖。

---

*文档结束*
