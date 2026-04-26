# 乡村教师教学助手 - UI设计规范文档

## 1. 设计理念与原则

### 1.1 核心设计理念

本项目面向乡村教师群体，UI设计遵循以下核心理念：

- **简约务实**：减少不必要的装饰元素，让界面保持干净，降低认知负担
- **易用优先**：考虑到乡村教师的计算机操作水平，交互流程应简单直接
- **温暖亲和**：避免冰冷的技术感，营造温馨、友好的使用氛围
- **功能导向**：以高效完成任务为首要目标，视觉效果服务于功能

### 1.2 设计原则

| 原则 | 说明 |
|------|------|
| **清晰优先** | 利用视觉层级（大小、颜色、间距）明确区分主次信息 |
| **一致性** | 统一的色彩、字体、间距、交互模式贯穿全应用 |
| **反馈及时** | 每个操作都有明确的视觉/状态反馈 |
| **容错友好** | 错误提示清晰，提供修正路径而非打击用户信心 |
| **适配性强** | 兼容不同屏幕尺寸和网络环境 |

### 1.3 目标用户适配要点

根据乡村教师的实际使用场景，设计需特别关注：

- **操作习惯**：多使用点击而非复杂手势
- **网络环境**：界面元素加载优先，弱网环境下保持可用
- **设备兼容**：支持低配置电脑运行，页面加载流畅
- **视觉疲劳**：长时间使用不易造成眼部疲劳

---

## 2. 色彩系统

### 2.1 主色调

教育类产品的主色调宜选择兼具理性与亲和力的色彩。蓝色系是国际教育领域的主流选择，其波长较短能带来平静感，同时传递「可信、专业」的品牌调性。

| 色彩用途 | 色彩名称 | 色值 | 使用场景 |
|---------|---------|------|---------|
| **主色调** | 晴空蓝 | `#409EFF` | 主要按钮、链接、关键功能区域 |
| **主色调-浅色** | 明亮蓝 | `#79BBFF` | 悬停状态、选中背景 |
| **主色调-深色** | 深海蓝 | `#337ECC` | 激活状态、强调文字 |

**主色调选择理由**：
- 蓝色象征知识、信任和专业，适合作为教育类产品的主色调
- `#409EFF` 是 Element Plus 组件库的默认主色，与组件风格自然融合
- 饱和度适中，既不会过于鲜艳刺眼，又能形成鲜明的品牌识别度
- 可有效缓解眼部疲劳，适合教师长时间备课使用

### 2.2 功能色彩

| 色彩用途 | 色彩名称 | 色值 | 使用场景 |
|---------|---------|------|---------|
| **成功/正确** | 清新绿 | `#67C23A` | 成功提示、正确答案、已完成状态 |
| **警告/注意** | 温暖橙 | `#E6A23C` | 警告提示、未完成任务、待审核 |
| **错误/危险** | 柔和红 | `#F56C6C` | 错误提示、错题、删除操作确认 |
| **信息/中性** | 沉静灰 | `#909399` | 信息提示、次要操作、辅助说明 |
| **高亮/推荐** | 活力紫 | `#9B59B6` | 特色功能、会员专享、精选内容 |

### 2.3 背景与文字

| 用途 | 色彩名称 | 色值 | 说明 |
|------|---------|------|------|
| **页面背景** | 浅米白 | `#FAFBFC` | 整体页面背景，柔和护眼 |
| **卡片背景** | 纯白 | `#FFFFFF` | 卡片、面板背景 |
| **次级背景** | 淡灰 | `#F5F7FA` | 侧边栏、表单分组背景 |
| **边框颜色** | 浅灰 | `#E4E7ED` | 分割线、输入框边框 |
| **主标题** | 深灰 | `#303133` | 页面标题、重要标题 |
| **正文** | 中灰 | `#606266` | 主要内容文字 |
| **次要文字** | 浅灰文字 | `#909399` | 辅助说明、占位符 |
| **禁用文字** | 极浅灰 | `#C0C4CC` | 禁用状态文字 |

### 2.4 夜间模式配色（可选扩展）

| 用途 | 色值 |
|------|------|
| 页面背景 | `#1A1A1A` |
| 卡片背景 | `#242424` |
| 主标题 | `#E5E5E5` |
| 正文 | `#B0B0B0` |
| 边框 | `#3A3A3A` |

---

## 3. Typography 字体系统

### 3.1 字体选择

| 用途 | 字体 | 备用字体 |
|------|------|---------|
| **中文正文** | 思源黑体 (Source Han Sans) | 微软雅黑、Noto Sans SC |
| **中文标题** | 思源黑体 Medium/Bold | 微软雅黑 |
| **英文/数字** | Inter | Roboto、system-ui |
| **代码/技术** | JetBrains Mono | Fira Code、Consolas |

### 3.2 字号层级

| 层级 | 字号 | 字重 | 行高 | 用途 |
|------|------|------|------|------|
| **H1** | 28px | 600 | 1.4 | 页面主标题 |
| **H2** | 22px | 600 | 1.4 | 页面区块标题 |
| **H3** | 18px | 600 | 1.4 | 卡片标题 |
| **H4** | 16px | 500 | 1.4 | 小节标题 |
| **正文** | 14px | 400 | 1.6 | 主要内容 |
| **辅助** | 13px | 400 | 1.5 | 辅助说明 |
| **小字** | 12px | 400 | 1.5 | 标签、提示 |

### 3.3 字体使用规范

```css
/* 基础字体设置 */
:root {
  --font-family-cn: 'Source Han Sans CN', 'Microsoft YaHei', 'Noto Sans SC', sans-serif;
  --font-family-en: 'Inter', 'Roboto', system-ui, sans-serif;
  --font-family-mono: 'JetBrains Mono', 'Fira Code', monospace;
  
  /* 字号 */
  --font-size-h1: 28px;
  --font-size-h2: 22px;
  --font-size-h3: 18px;
  --font-size-h4: 16px;
  --font-size-body: 14px;
  --font-size-small: 13px;
  --font-size-tiny: 12px;
  
  /* 字重 */
  --font-weight-bold: 600;
  --font-weight-medium: 500;
  --font-weight-regular: 400;
}

/* 正文字体不小于14px，确保阅读舒适 */
body {
  font-family: var(--font-family-cn);
  font-size: var(--font-size-body);
  line-height: 1.6;
  color: #606266;
}
```

---

## 4. 布局规范

### 4.1 栅格系统

采用 8dp 基础栅格系统，一切距离、尺寸都应该是 8dp 的整数倍。

| 参数 | 数值 |
|------|------|
| 页面最大宽度 | 1200px |
| 容器左右内边距 | 24px |
| 卡片间距 | 16px / 24px |
| 组件间距 | 8px / 16px |
| 元素间距 | 4px / 8px |

### 4.2 响应式断点

| 断点 | 宽度 | 布局变化 |
|------|------|---------|
| **移动端** | < 768px | 单列布局，导航折叠为汉堡菜单 |
| **平板端** | 768px - 1024px | 双列布局，侧边栏可折叠 |
| **桌面端** | > 1024px | 固定侧边栏，标准双栏布局 |

### 4.3 页面结构

```
┌──────────────────────────────────────────────────┐
│  顶部导航栏 (Header - 56px)                       │
│  [Logo] [功能导航]              [用户信息]       │
├────────────┬─────────────────────────────────────┤
│            │                                      │
│  侧边栏    │  主内容区域                          │
│  (200px)   │                                      │
│            │  ┌────────────────────────────────┐  │
│  - 首页    │  │  页面标题                       │  │
│  - 教案    │  ├────────────────────────────────┤  │
│  - 习题    │  │                                 │  │
│  - 历史    │  │  功能内容区域                    │  │
│  - 设置    │  │                                 │  │
│            │  │                                 │  │
│            │  └────────────────────────────────┘  │
│            │                                      │
└────────────┴─────────────────────────────────────┘
```

---

## 5. 组件设计

### 5.1 按钮组件

#### 主要按钮（Primary Button）

```css
/* 主要按钮 - 用于核心操作 */
.btn-primary {
  background-color: #409EFF;
  color: #FFFFFF;
  border: none;
  border-radius: 4px;
  padding: 10px 20px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  background-color: #79BBFF;
}

.btn-primary:active {
  background-color: #337ECC;
}

.btn-primary:disabled {
  background-color: #A0CFFF;
  cursor: not-allowed;
}
```

#### 次要按钮（Secondary Button）

```css
/* 次要按钮 - 用于次要操作 */
.btn-secondary {
  background-color: transparent;
  color: #409EFF;
  border: 1px solid #409EFF;
  border-radius: 4px;
  padding: 9px 19px;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-secondary:hover {
  background-color: #ECF5FF;
}

.btn-secondary:active {
  background-color: #D9ECFF;
}
```

#### 按钮使用场景

| 按钮类型 | 使用场景 |
|---------|---------|
| 主要按钮 | 提交表单、生成教案、确认操作 |
| 次要按钮 | 取消、返回、上一步 |
| 文字按钮 | 辅助操作、工具栏操作 |
| 危险按钮 | 删除、退出等不可逆操作 |

### 5.2 卡片组件

卡片是信息流动与功能聚合的核心单位。卡片设计需遵循以下规范：

#### 基础卡片样式

```css
.card {
  background-color: #FFFFFF;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.08);
  padding: 20px;
  transition: box-shadow 0.3s ease;
}

.card:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
}
```

#### 卡片设计要点

| 要点 | 规范 |
|------|------|
| **圆角** | 8px，简洁友好 |
| **阴影** | 默认：`0 2px 4px rgba(0,0,0,0.08)`；悬停：`0 4px 12px rgba(0,0,0,0.12)` |
| **内边距** | 20px，内容与边缘保持呼吸感 |
| **间距** | 卡片之间保持 16px 间距 |
| **内容聚焦** | 每张卡片围绕一个核心概念或主要操作 |

#### 卡片内容排版

```
┌─────────────────────────────────────┐
│  卡片标题            [操作按钮]     │  ← 标题精炼有力，操作区简洁
├─────────────────────────────────────┤
│                                     │
│  副标题 / 元数据                     │  ← 次要信息弱化处理
│                                     │
│  主要内容摘要                         │  ← 核心信息，1-2行
│                                     │
│  [标签1] [标签2]                    │  ← 标签清晰可见
│                                     │
└─────────────────────────────────────┘
```

### 5.3 表单组件

#### 输入框

```css
.input {
  width: 100%;
  height: 36px;
  padding: 0 12px;
  border: 1px solid #DCDFE6;
  border-radius: 4px;
  font-size: 14px;
  color: #606266;
  transition: border-color 0.3s ease;
}

.input:focus {
  border-color: #409EFF;
  outline: none;
  box-shadow: 0 0 0 2px rgba(64, 158, 255, 0.2);
}

.input::placeholder {
  color: #C0C4CC;
}

.input:disabled {
  background-color: #F5F7FA;
  cursor: not-allowed;
}
```

#### 下拉选择框

- 使用 Element Plus 的 `el-select` 组件
- 下拉选项建议不超过 10 个，超出需支持搜索
- 选项文字超出显示省略号，悬停显示完整内容

#### 表单布局

```vue
<template>
  <el-form label-width="100px">
    <el-form-item label="学科">
      <el-select v-model="form.subject" placeholder="请选择学科">
        <el-option label="语文" value="语文" />
        <el-option label="数学" value="数学" />
      </el-select>
    </el-form-item>
    <el-form-item label="年级">
      <el-select v-model="form.grade" placeholder="请选择年级">
        <el-option label="三年级" value="三年级" />
      </el-select>
    </el-form-item>
    <el-form-item label="课时名称">
      <el-input v-model="form.lessonName" placeholder="请输入课时名称" />
    </el-form-item>
  </el-form>
</template>
```

### 5.4 导航组件

#### 顶部导航栏

```css
.navbar {
  height: 56px;
  background-color: #FFFFFF;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08);
  display: flex;
  align-items: center;
  padding: 0 24px;
  position: sticky;
  top: 0;
  z-index: 100;
}
```

#### 侧边导航栏

```css
.sidebar {
  width: 200px;
  background-color: #FFFFFF;
  border-right: 1px solid #E4E7ED;
  padding: 16px 0;
}

.sidebar-menu-item {
  padding: 12px 24px;
  color: #606266;
  cursor: pointer;
  transition: all 0.3s ease;
}

.sidebar-menu-item:hover {
  background-color: #F5F7FA;
  color: #409EFF;
}

.sidebar-menu-item.active {
  background-color: #ECF5FF;
  color: #409EFF;
  border-right: 3px solid #409EFF;
}
```

---

## 6. 交互动效

### 6.1 过渡动画

| 场景 | 动画时长 | 缓动函数 |
|------|---------|---------|
| 按钮悬停 | 0.2s | ease-out |
| 卡片悬停 | 0.3s | ease |
| 页面切换 | 0.3s | ease-in-out |
| 弹窗出现 | 0.25s | cubic-bezier(0.4, 0, 0.2, 1) |
| 加载状态 | 1s | linear（循环） |

### 6.2 加载状态

#### 骨架屏（Skeleton Screen）

```css
.skeleton {
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: skeleton-loading 1.5s infinite;
  border-radius: 4px;
}

@keyframes skeleton-loading {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}
```

#### 加载指示器

- 页面加载：使用骨架屏而非单纯的 Loading 动画
- 按钮加载：按钮内显示 Loading 图标并禁用点击
- AI 生成中：显示进度条或流式文字效果

### 6.3 反馈提示

| 场景 | 反馈方式 |
|------|---------|
| 操作成功 | 绿色 Toast 提示 + 可选图标 |
| 操作失败 | 红色 Toast 提示 + 错误描述 |
| 正在加载 | 按钮变为加载态 + 文字变化 |
| 保存成功 | 底部提示栏自动消失 |

---

## 7. 界面设计示例

### 7.1 教案生成页面设计

```
┌─────────────────────────────────────────────────────────────────┐
│  乡村教师教学助手                              👤 李老师         │
├──────────┬──────────────────────────────────────────────────────┤
│          │                                                      │
│ 📋 首页  │  ┌──────────────────────────────────────────────┐   │
│          │  │              教案智能生成                      │   │
│ 📝 教案  │  └──────────────────────────────────────────────┘   │
│          │                                                      │
│ 📚 习题  │  ┌──────────────────────────────────────────────┐   │
│          │  │  学科     ┌─────────┐   年级   ┌─────────┐   │   │
│ 📁 历史  │  │           └─────────┘          └─────────┘   │   │
│          │  │                                              │   │
│ ⚙️ 设置  │  │  教材版本 ┌─────────┐   课时名称 ┌────────┐   │   │
│          │  │           └─────────┘            └────────┘   │   │
│          │  │                                              │   │
│          │  │  课时类型  ○ 新授课  ○ 复习课  ○ 练习课     │   │
│          │  │                                              │   │
│          │  │         ┌─────────────────────────────┐      │   │
│          │  │         │      生成教案                │      │   │
│          │  │         └─────────────────────────────┘      │   │
│          │  └──────────────────────────────────────────────┘   │
│          │                                                      │
│          │  ┌──────────────────────────────────────────────┐   │
│          │  │  生成的教案                                      │   │
│          │  │                                              │   │
│          │  │  [教学目标] [教学重难点] [教学过程] [板书设计]  │   │
│          │  │  ─────────────────────────────────────────── │   │
│          │  │                                              │   │
│          │  │  知识与技能                                    │   │
│          │  │  1. 掌握本课生字词的正确读音和书写             │   │
│          │  │  2. 能够正确流利地朗读课文                     │   │
│          │  │                                              │   │
│          │  │  过程与方法                                    │   │
│          │  │  通过小组讨论，理解课文的主要内容               │   │
│          │  │                                              │   │
│          │  │                              [导出Word文档]   │   │
│          │  └──────────────────────────────────────────────┘   │
└──────────┴──────────────────────────────────────────────────────┘
```

### 7.2 色彩应用示意

```
┌─────────────────────────────────────────────┐
│  标题栏 (#FFFFFF + 阴影)                     │
├──────────┬────────────────────────────────────┤
│ 侧边栏   │  主内容区 (#FAFBFC)               │
│ 白色背景 │                                    │
│          │  ┌────────────────────────────┐   │
│ [激活项] │  │ 卡片背景 (#FFFFFF)         │   │
│ 蓝色高亮 │  │ 标题 (#303133)             │   │
│          │  │ 正文 (#606266)             │   │
│ [普通项] │  │                            │   │
│ 灰色文字 │  │ [主要按钮 #409EFF]        │   │
│          │  │ [成功提示 #67C23A]        │   │
│          │  │ [警告提示 #E6A23C]        │   │
│          │  │ [错误提示 #F56C6C]        │   │
│          │  └────────────────────────────┘   │
└──────────┴────────────────────────────────────┘
```

---

## 8. 乡村场景适配设计

### 8.1 网络优化

- 首屏内容优先加载，图片懒加载
- 骨架屏显示加载进度，让用户感知
- 断网时显示友好提示，提供缓存内容
- 资源文件压缩合并，减少请求次数

### 8.2 界面简洁化

- 默认显示核心功能，减少功能入口
- 表单字段尽量精简，必填项明确标注
- 重要操作二次确认，防止误操作
- 操作结果明确反馈，成功/失败状态清晰

### 8.3 操作简化

- 点击替代拖拽，简化交互方式
- 默认值预填，减少输入操作
- 操作引导提示，降低学习成本
- 大按钮设计，便于点击操作

### 8.4 视觉优化

- 文字清晰可读，最小 14px
- 色彩对比度满足 WCAG AA 标准
- 长时间使用不刺眼，背景柔和
- 响应式布局，适配不同屏幕

---

## 9. 设计资源

### 9.1 推荐工具

| 工具 | 用途 |
|------|------|
| Figma | 界面设计、原型制作 |
| Sketch | macOS 界面设计 |
| Adobe XD | 交互设计 |
| Mastergo | 国产在线设计工具 |
| 即时设计 | 国产在线协作设计 |

### 9.2 参考资源

- [Element Plus 组件库](https://element-plus.org/) - Vue 3 组件库参考
- [Material Design](https://material.io/) - Google 设计规范
- [Ant Design](https://ant.design/) - 企业级组件库
- [Human Interface Guidelines](https://developer.apple.com/design/) - Apple 设计指南

### 9.3 图标资源

| 资源 | 风格 |
|------|------|
| Feather Icons | 线性图标，简洁现代 |
| Element Plus Icons | 与组件库配套 |
| IconPark | 字节跳动开源图标 |
| Remix Icon | 简洁线条图标 |

---

## 10. 验收标准

### 10.1 视觉验收

- [ ] 色彩系统与规范文档一致
- [ ] 字体层级清晰，满足阅读需求
- [ ] 卡片、按钮等组件样式统一
- [ ] 响应式布局在不同断点正常工作
- [ ] 动画过渡流畅，无卡顿

### 10.2 交互验收

- [ ] 所有可点击元素有明确的悬停/激活状态
- [ ] 表单验证提示清晰准确
- [ ] 加载状态反馈明确
- [ ] 错误状态提示友好
- [ ] 页面切换过渡自然

### 10.3 兼容性验收

- [ ] Chrome / Edge / Firefox 主流浏览器正常
- [ ] 1920x1080 分辨率显示正常
- [ ] 1366x768 低分辨率可正常滚动
- [ ] 弱网环境下首屏加载完成

---

## 附录：CSS 变量速查表

```css
:root {
  /* 主色调 */
  --color-primary: #409EFF;
  --color-primary-light: #79BBFF;
  --color-primary-dark: #337ECC;
  
  /* 功能色 */
  --color-success: #67C23A;
  --color-warning: #E6A23C;
  --color-danger: #F56C6C;
  --color-info: #909399;
  
  /* 背景色 */
  --color-bg-page: #FAFBFC;
  --color-bg-card: #FFFFFF;
  --color-bg-secondary: #F5F7FA;
  
  /* 文字色 */
  --color-text-primary: #303133;
  --color-text-regular: #606266;
  --color-text-secondary: #909399;
  --color-text-placeholder: #C0C4CC;
  
  /* 边框 */
  --color-border: #E4E7ED;
  --color-border-light: #EBEEF5;
  
  /* 间距 */
  --spacing-xs: 4px;
  --spacing-sm: 8px;
  --spacing-md: 16px;
  --spacing-lg: 24px;
  --spacing-xl: 32px;
  
  /* 圆角 */
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-lg: 12px;
  
  /* 阴影 */
  --shadow-card: 0 2px 4px rgba(0, 0, 0, 0.08);
  --shadow-card-hover: 0 4px 12px rgba(0, 0, 0, 0.12);
  
  /* 字体 */
  --font-family: 'Source Han Sans CN', 'Microsoft YaHei', sans-serif;
  --font-size-h1: 28px;
  --font-size-h2: 22px;
  --font-size-h3: 18px;
  --font-size-body: 14px;
  --font-size-small: 13px;
}
```
