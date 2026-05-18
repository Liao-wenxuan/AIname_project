# AI姓名生成服务 - 前端开发计划（Vue3 + Vant）

## 一、项目概述

基于后端 API 分析，使用 Vue3 + Vant 开发完整的前端应用，包含用户认证、AI 姓名生成、图书管理和用户管理四大核心模块。

### 后端 API 接口梳理

| 模块 | 接口 | 方法 | 功能说明 |
|------|------|------|----------|
| 认证 | `/auth/code` | GET | 获取邮箱验证码 |
| 认证 | `/auth/register` | POST | 用户注册 |
| 认证 | `/auth/login` | POST | 用户登录 |
| 命名 | `/name/` | POST | AI 智能姓名生成 |
| 图书 | `/api/books/` | GET/POST | 获取列表/创建图书 |
| 图书 | `/api/books/{id}` | GET/PUT/DELETE | 图书 CRUD |
| 用户 | `/api/users/` | GET/POST | 获取列表/创建用户 |
| 用户 | `/api/users/{id}` | GET/PUT/DELETE | 用户 CRUD |

## 二、技术栈选择

| 分类 | 技术 | 版本 | 选择理由 |
|------|------|------|----------|
| 框架 | Vue | 3+ | 渐进式框架，Composition API |
| 语言 | TypeScript | 5+ | 类型安全，提升开发效率 |
| 构建 | Vite | 6+ | 快速构建，热更新支持好 |
| 样式 | TailwindCSS | 3+ | 原子化 CSS，快速开发 |
| 路由 | Vue Router | 4+ | 官方路由库 |
| 数据 | Pinia | 2+ | 状态管理 |
| UI | Vant | 4+ | 移动端优先 UI 组件库 |
| 图标 | Lucide Vue | 最新 | 高质量图标库 |

## 三、项目结构设计

```
AInameProject_front/
├── src/
│   ├── components/          # 通用组件
│   │   ├── Layout/          # 布局组件
│   │   └── Common/          # 公共组件
│   ├── views/               # 页面组件
│   │   ├── Login.vue        # 登录页
│   │   ├── Register.vue     # 注册页
│   │   ├── Dashboard.vue    # 仪表盘
│   │   ├── BookManagement.vue # 图书管理
│   │   ├── UserManagement.vue # 用户管理
│   │   └── NameGenerator.vue  # 姓名生成
│   ├── stores/              # Pinia 状态管理
│   │   ├── auth.ts          # 认证状态
│   │   ├── books.ts         # 图书数据
│   │   └── users.ts         # 用户数据
│   ├── services/            # API 服务层
│   │   ├── authService.ts   # 认证 API
│   │   ├── bookService.ts   # 图书 API
│   │   ├── userService.ts   # 用户 API
│   │   └── nameService.ts   # 姓名生成 API
│   ├── types/               # TypeScript 类型定义
│   ├── utils/               # 工具函数
│   ├── App.vue              # 根组件
│   ├── main.ts              # 入口文件
│   └── style.css            # 全局样式
├── public/                  # 静态资源
├── index.html              # HTML 模板
├── package.json            # 依赖配置
├── tsconfig.json           # TypeScript 配置
├── vite.config.ts          # Vite 配置
└── tailwind.config.js      # Tailwind 配置
```

## 四、功能模块详细设计

### 1. 用户认证模块

**页面：**
- Login.vue - 登录页面
- Register.vue - 注册页面

**功能：**
- 邮箱验证码获取（倒计时机制）
- 表单验证（邮箱格式、密码强度、验证码校验）
- JWT Token 存储（localStorage）
- 自动登录状态保持

### 2. AI 姓名生成模块

**页面：**
- NameGenerator.vue - 姓名生成页面

**功能：**
- 表单输入：姓氏、性别、字数要求、其他要求
- 排除名字列表
- 生成按钮触发 AI 请求
- 结果卡片展示（姓名、出处、寓意）
- 动画效果（加载状态、结果展示动画）

### 3. 图书管理模块

**页面：**
- BookManagement.vue - 图书管理页面

**功能：**
- 图书列表展示（支持分页）
- 添加图书弹窗
- 编辑图书信息
- 删除图书（确认提示）
- 搜索/筛选功能

### 4. 用户管理模块

**页面：**
- UserManagement.vue - 用户管理页面

**功能：**
- 用户列表展示
- 用户详情查看
- 用户状态管理（启用/禁用）
- 删除用户操作

## 五、高级交互功能设计

### 1. 动态加载效果
- 页面级加载骨架屏
- 列表项加载占位符
- API 请求加载状态动画

### 2. 平滑过渡动画
- 页面路由切换动画
- 模态框弹出/关闭动画
- 列表项增删动画

### 3. 响应式布局适配
- 移动端适配（< 768px）
- 平板端适配（768px - 1024px）
- 桌面端布局（> 1024px）

### 4. 用户操作反馈
- Toast 通知组件（成功/失败/警告）
- 表单验证实时反馈
- 按钮点击状态反馈
- 操作结果确认提示

## 六、代码规范与最佳实践

### 1. 目录结构规范
- 组件按功能模块划分
- 公共组件抽离
- Stores 统一管理状态
- Services 层统一封装 API

### 2. 代码质量保证
- TypeScript 严格模式
- ESLint 代码检查
- Prettier 代码格式化

### 3. 性能优化策略
- Pinia 状态管理
- 组件懒加载
- 避免不必要的重渲染

## 七、开发计划步骤

| 阶段 | 任务 |
|------|------|
| 1 | 项目初始化（Vite + Vue3 + TypeScript） |
| 2 | 安装依赖并配置 TailwindCSS + Vant |
| 3 | 配置路由和基础布局 |
| 4 | 开发认证模块（登录/注册） |
| 5 | 开发姓名生成模块 |
| 6 | 开发图书管理模块 |
| 7 | 开发用户管理模块 |
| 8 | 高级交互功能（动画、反馈） |
| 9 | 响应式适配和样式优化 |
| 10 | 测试和 Bug 修复 |

## 八、依赖清单

```json
{
  "dependencies": {
    "vue": "^3.4.0",
    "vue-router": "^4.3.0",
    "pinia": "^2.1.0",
    "vant": "^4.8.0",
    "lucide-vue-next": "^0.360.0",
    "axios": "^1.6.0"
  },
  "devDependencies": {
    "@types/node": "^20.11.0",
    "@vitejs/plugin-vue": "^5.0.0",
    "typescript": "^5.4.0",
    "vite": "^6.5.0",
    "tailwindcss": "^3.4.1",
    "postcss": "^8.4.0",
    "autoprefixer": "^10.4.0"
  }
}
```

---

**计划状态**：已更新为 Vue3 + Vant 技术栈