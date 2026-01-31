# LOST 系统注册表

> 迷茫展项目管理系统 - Agent/Skill/Workflow 注册中心

---

## 系统概览

```
LOST (迷茫展管理系统)
├── Core/          # 项目内核 - 使命、叙事、利益相关者、张力
├── Relations/     # 关系管理 - 联系人、互动、维护
├── Content/       # 文案输出 - 草稿、发布、模板
├── Exhibition/    # 展的策划 - 当前、历史、规划
├── Website/       # 网站策划 - 结构、内容、设计
└── logs/          # 系统日志
```

---

## Agents 注册

| ID | 名称 | 职责 | 状态 | Skills |
|----|------|------|------|--------|
| `conductor` | 策划 Agent | 维护 Core，统筹全局，感知张力 | `MVP` | `core-guardian`, `tension-tracker`, `stakeholder-sense` |
| `diplomat` | 关系管理 Agent | 管理人际关系，互动记录，响应建议 | `MVP` | `contact-curator`, `interaction-logger`, `response-advisor` |
| `scribe` | 文案输出 Agent | 产出对外文案，维护调性，渠道适配 | `待建` | `content-creator`, `tone-keeper`, `channel-adapter` |
| `curator` | 展的策划设计 Agent | 展览具体策划，空间设计，体验设计 | `待建` | `exhibition-planner`, `space-designer`, `experience-architect` |
| `webcraft` | 网站策划设计 Agent | 网站架构，页面设计，内容同步 | `待建` | `site-architect`, `page-designer`, `content-sync` |

---

## Skills 注册

### 策划 Agent Skills

| Skill ID | 名称 | 功能 | 状态 |
|----------|------|------|------|
| `core-guardian` | Core 守护者 | 维护使命、叙事、价值；检查决策是否对齐 Core | `MVP` |
| `tension-tracker` | 张力追踪器 | 收集、分类、处理当前张力 | `待建` |
| `stakeholder-sense` | 利益相关者感知 | 感知各方需求，建议响应策略 | `待建` |

### 关系管理 Agent Skills

| Skill ID | 名称 | 功能 | 状态 |
|----------|------|------|------|
| `contact-curator` | 联系人策展 | 录入、分类、更新联系人信息 | `MVP` |
| `interaction-logger` | 互动记录器 | 记录每次重要互动，提取 insights | `待建` |
| `response-advisor` | 响应顾问 | 基于关系类型建议响应策略 | `待建` |

### 文案输出 Agent Skills

| Skill ID | 名称 | 功能 | 状态 |
|----------|------|------|------|
| `content-creator` | 内容创作 | 从 Core 提取叙事，创作文案 | `待建` |
| `tone-keeper` | 调性守护 | 确保输出符合项目调性 | `待建` |
| `channel-adapter` | 渠道适配 | 针对不同平台调整内容格式 | `待建` |

### 展的策划设计 Agent Skills

| Skill ID | 名称 | 功能 | 状态 |
|----------|------|------|------|
| `exhibition-planner` | 展览规划 | 整体概念设计、时间线规划 | `待建` |
| `space-designer` | 空间设计 | 展厅布局、动线设计 | `待建` |
| `experience-architect` | 体验架构 | 观众体验设计、互动设计 | `待建` |

### 网站策划设计 Agent Skills

| Skill ID | 名称 | 功能 | 状态 |
|----------|------|------|------|
| `site-architect` | 网站架构师 | 信息架构、导航设计 | `待建` |
| `page-designer` | 页面设计 | 具体页面内容规划 | `待建` |
| `content-sync` | 内容同步 | 与其他模块内容保持同步 | `待建` |

---

## 工作流注册

| ID | 名称 | 触发场景 | 涉及 Agent | 状态 |
|----|------|----------|-----------|------|
| `core-review` | Core 周期回顾 | 每周/重大决策前 | conductor | `待建` |
| `new-contact` | 新联系人录入 | 认识新人后 | diplomat | `待建` |
| `interaction-capture` | 互动记录 | 重要互动后 | diplomat | `待建` |
| `content-pipeline` | 内容发布流程 | 需要对外发声时 | scribe, conductor | `待建` |
| `exhibition-kickoff` | 新展启动 | 开始策划新展时 | curator, conductor | `待建` |

---

## 迭代路线图

### Wave 1: MVP (当前)
- [x] 目录结构搭建
- [x] 注册表创建
- [ ] Core 基础文件（使命、叙事、利益相关者、张力）
- [ ] conductor Agent + core-guardian Skill
- [ ] diplomat Agent + contact-curator Skill

### Wave 2: 关系与张力
- [ ] 完善 stakeholder 系统
- [ ] tension-tracker Skill
- [ ] interaction-logger Skill
- [ ] response-advisor Skill

### Wave 3: 内容输出
- [ ] scribe Agent 完整实现
- [ ] 内容模板库
- [ ] 多渠道发布工作流

### Wave 4: 展览与网站
- [ ] curator Agent 完整实现
- [ ] webcraft Agent 完整实现
- [ ] 跨 Agent 协作流程

### Wave 5: 系统优化
- [ ] 自动化工作流
- [ ] 数据分析面板
- [ ] 外部系统集成（Life Link）

---

## 设计原则

> 从复盘文件中提取的核心原则

1. **做事即疗愈** - 系统应支持"在做中学"，而非制造负担
2. **不过度消耗** - 工具应减轻认知负担，不是增加
3. **悬挂而非放弃** - 支持灵活的暂停/恢复机制
4. **系统承载复杂** - 让电脑 hold 住关系和信息，释放人的能量
5. **回应即尊重** - 对利益相关者的响应是系统核心能力

---

*最后更新: 系统初始化*
