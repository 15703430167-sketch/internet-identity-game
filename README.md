# 国民公会议员（MVP）

竖屏中文历史模拟小游戏。按 `content → domain → ui → app` 分层，UI 模块化（壳 + 区域 + 适配器 + 注册表）。

## 文档

- `docs/国民公会议员-MVP-UI-UX方案.md`
- `docs/国民公会议员-UI模块化方案.md`
- `docs/国民公会议员-MVP-PRD.docx`

## 开发

```bash
npm install
npm run dev
```

浏览器打开终端提示的本地地址（建议手机模式 390×844）。

## 构建

```bash
npm run build
npm run preview
```

## 目录

| 路径 | 说明 |
|------|------|
| `src/content` | flow、议案/事件文案、结局 catalog |
| `src/domain` | reducer、结局判定、selectors |
| `src/ui` | tokens、regions、screens、adapters |
| `src/app` | 路由、GameRunner、全局状态 |
