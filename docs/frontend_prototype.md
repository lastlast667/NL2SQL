# NL2SQL 智能查询平台 — 前端页面原型

> 技术栈: Vue 3 + Vite + TypeScript + Pinia + Element Plus + Axios  
> 页面数量: 4 个主页面 + 2 个全局组件

---

## 页面总览

```
登录/注册页 (Login)
    ↓ 登录成功
主布局 (AppLayout)
    ├── 📁 数据管理页 (DataManagement)
    ├── 💬 对话页 (Chat) — 核心页面
    └── ⚙️ 设置页 (Settings)
```

---

## 一、登录/注册页 (LoginView)

### 布局

居中卡片式布局，背景可做渐变或简洁纯色。

### 组件结构

```
LoginView
├── LoginForm (默认显示)
│   ├── 用户名输入框
│   ├── 密码输入框
│   └── 登录按钮 + "去注册"切换链接
└── RegisterForm (切换)
    ├── 用户名输入框
    ├── 密码输入框
    ├── 确认密码输入框
    ├── 邮箱输入框 (可选)
    └── 注册按钮 + "去登录"切换链接
```

### 交互逻辑

- Tab/链接切换登录与注册
- 表单校验：用户名3-32字符、密码6-32字符、两次密码一致
- 登录成功后跳转至对话页
- Token 存储到 localStorage，后续请求自动携带

### 对应接口

- `POST /api/auth/login/`
- `POST /api/auth/register/`

---

## 二、主布局 (AppLayout)

### 布局结构

左右结构：

```
┌─────────────────────────────────────────────┐
│ 侧边栏 (240px)                │  主内容区域     │
│ ┌─────────────────┐          │  (路由视图)     │
│ │    Logo + 平台名   │          │               │
│ ├─────────────────┤          │               │
│ │ 导航菜单          │          │               │
│ │  ● 💬 对话       │          │               │
│ │  ○ 📁 数据管理   │          │               │
│ │  ○ ⚙️ 设置      │          │               │
│ ├─────────────────┤          │               │
│ │ 用户信息          │          │               │
│ │ 头像 用户名      │          │               │
│ │ [退出登录]       │          │               │
│ └─────────────────┘          │               │
└─────────────────────────────────────────────┘
```

### 侧边栏导航

- 图标 + 文字菜单项
- 当前页高亮
- 底部显示用户名和退出按钮

---

## 三、对话页 (ChatView) — 核心页面

### 布局

```
┌──────────────────────────────────────────────────────────────┐
│ 左侧面板 (320px)              │ 右侧主区域                     │
│ ┌────────────────────────┐    │ ┌────────────────────────────┐│
│ │ 搜索框 🔍              │    │ │ 顶部: 当前会话标题 + 操作   ││
│ │ [新建会话] 按钮         │    │ │ [数据表选择下拉] [导出]    ││
│ ├────────────────────────┤    │ ├────────────────────────────┤│
│ │ 会话列表                │    │ │ 消息列表 (滚动)             ││
│ │ ├─ 💬 2026年Q2薪资分析  │    │ │                             ││
│ │ │   12条消息 刚刚       │    │ │  ┌──────────────────────┐  ││
│ │ ├─ 💬 业绩统计          │    │ │  │ 用户消息气泡          │  ││
│ │ │   5条消息 2小时前     │    │ │  │ 技术部平均薪资是多少？ │  ││
│ │ ├─ 💬 销售数据分析      │    │ │  └──────────────────────┘  ││
│ │ │   8条消息 昨天        │    │ │                             ││
│ │ └────────────────────────┘    │ │  ┌──────────────────────┐  ││
│ │                               │ │  │ AI 回复气泡           │  ││
│ │                               │ │  │ 技术部平均薪资为...   │  ││
│ │                               │ │  │ ┌─ SQL代码块 ──────┐ │  ││
│ │                               │ │  │ │ SELECT ...       │ │  ││
│ │                               │ │  │ │ [复制] [解释]     │ │  ││
│ │                               │ │  │ └──────────────────┘ │  ││
│ │                               │ │  │ ┌─ 结果表格 ────────┐ │  ││
│ │                               │ │  │ │ 部门  │ 平均薪资   │ │  ││
│ │                               │ │  │ │ 技术部│ 18500     │ │  ││
│ │                               │ │  │ │ 市场部│ 15200     │ │  ││
│ │                               │ │  │ └──────────────────┘ │  ││
│ │                               │ │  └──────────────────────┘  ││
│ │                               │ ├────────────────────────────┤│
│ │                               │ │ 底部: 输入框               ││
│ │                               │ │ ┌──────────────────────┐   ││
│ │                               │ │ │ 输入问题... [发送]   │   ││
│ │                               │ │ └──────────────────────┘   ││
│ │                               │ └────────────────────────────┘│
└──────────────────────────────────────────────────────────────┘
```

### 组件结构

```
ChatView
├── ChatSidebar
│   ├── SearchInput (会话搜索)
│   ├── NewConversationBtn
│   └── ConversationList
│       └── ConversationItem (× N)
│           ├── 标题
│           ├── 消息数量
│           └── 最后更新时间
├── ChatMain
│   ├── ChatHeader
│   │   ├── 会话标题 (双击可编辑)
│   │   ├── TableSelector (关联的表多选下拉)
│   │   └── ExportBtn
│   ├── MessageList (虚拟滚动)
│   │   └── MessageItem (× N)
│   │       ├── UserMessage (右对齐气泡)
│   │       │   └── 文本内容
│   │       └── AssistantMessage (左对齐气泡)
│   │           ├── 文本回复
│   │           ├── SqlBlock (高亮+复制+解释按钮)
│   │           ├── ResultTable (Element Plus el-table)
│   │           ├── ExecutionInfo (耗时/行数)
│   │           └── RegenerateBtn (不满意? 重新生成)
│   └── ChatInput
│       ├── Textarea (支持 Enter 发送, Shift+Enter 换行)
│       ├── SendBtn
│       └── Loading状态 (等待回复时显示)
```

### 关键设计细节

#### SQL 代码块展示

```html
<div class="sql-block">
  <div class="sql-header">
    <span>SQL</span>
    <div class="sql-actions">
      <el-button size="small" @click="copySql">复制</el-button>
      <el-button size="small" @click="explainSql">解释</el-button>
    </div>
  </div>
  <pre><code>{{ message.sql }}</code></pre>
</div>
```

#### 结果表格

- 使用 Element Plus `<el-table>` 渲染 `sql_result`
- 列名自动从结果中提取
- 行数显示在表格底部
- 表格上方有导出按钮

#### 多轮对话上下文

- 每次提问会自动携带该会话的历史消息
- 用户可以在同一个会话中连续提问，LLM 可以引用上文

### 交互逻辑

| 操作 | 行为 |
|------|------|
| 新建会话 | 弹出对话框选择要关联的数据表（多选），创建后跳转 |
| 点击会话 | 加载该会话的消息列表 |
| 双击会话标题 | 进入编辑模式，修改标题 |
| 发送问题 | POST `/api/query/ask/` → 显示 loading → 渲染回复 |
| 重新生成 | POST `/api/query/regenerate/` → 替换上一条回复 |
| 解释SQL | POST `/api/query/explain/` → 在 SQL 块下方追加解释 |
| 复制SQL | 复制到剪贴板，提示"已复制" |
| 导出结果 | POST `/api/export/` → 下载文件 |
| 删除消息 | (按住消息出现删除按钮, 可选功能) |
| 输入框 | Enter 发送, Shift+Enter 换行, 发送后清空 |
| 选择数据表 | 下拉多选，切换后仅影响当前会话关联的表 |

### 对应接口

- `POST /api/conversations/` — 新建会话
- `GET /api/conversations/{id}/` — 获取会话消息
- `PUT /api/conversations/{id}/` — 修改标题
- `DELETE /api/conversations/{id}/` — 删除会话
- `POST /api/query/ask/` — 提问
- `POST /api/query/regenerate/` — 重新生成
- `POST /api/query/explain/` — 解释SQL
- `POST /api/export/` — 导出

---

## 四、数据管理页 (DataManagementView)

### 布局

```
┌────────────────────────────────────────────┐
│ 顶部操作栏                                   │
│ [上传文件] 按钮   搜索框 🔍  状态筛选下拉   │
├────────────────────────────────────────────┤
│ 文件列表 (表格)                              │
│ ┌──────────────────────────────────────────┐│
│ │ 文件名  │ 大小  │ 行数 │ 列数 │ 状态 │ 操作 ││
│ ├──────────────────────────────────────────┤│
│ │ salary  │ 2MB   │ 1.5w│  8   │ ✅  │ 详情 ││
│ │         │       │      │      │      │ 预览 ││
│ │         │       │      │      │      │ 删除 ││
│ │ large   │ 50MB  │ 10w  │ 15   │ ⏳   │ -    ││
│ │ fail.csv│ 1MB   │ -    │ -    │ ❌   │ 重试 ││
│ └──────────────────────────────────────────┘│
│                                              │
│ 分页组件                                     │
└────────────────────────────────────────────┘
```

### 组件结构

```
DataManagementView
├── ToolBar
│   ├── UploadBtn — 点击弹出上传对话框
│   │   └── UploadDialog (拖拽上传 / 选择文件)
│   ├── SearchInput
│   └── StatusFilter (全部/已完成/处理中/失败)
├── FileTable
│   └── el-table-column (文件名/大小/行数/列数/状态/操作)
│       └── 操作列: [预览] [详情] [删除]
│           └── PreviewDialog (预览数据弹窗)
│               └── el-table 展示前20行
└── Pagination
```

### 上传对话框

```
┌─── 上传文件 ──────────────────────┐
│                                    │
│  ┌──────────────────────────────┐  │
│  │   拖拽文件到此处              │  │
│  │   或点击选择文件              │  │
│  │                              │  │
│  │   支持 .csv .xlsx .xls       │  │
│  │   最大 100MB                 │  │
│  └──────────────────────────────┘  │
│                                    │
│  自定义表名: [________________]     │
│                                    │
│  [取消]              [上传]        │
└────────────────────────────────────┘
```

### 交互逻辑

| 操作 | 行为 |
|------|------|
| 上传 | 拖拽或选择文件 → 输入可选表名 → 上传 → 小文件直接显示完成，大文件轮询任务状态 |
| 预览 | 弹窗显示前20行数据 |
| 详情 | 跳转或弹窗显示表结构（字段名、类型、样例值） |
| 删除 | 确认弹窗 → 删除文件及对应数据表（若被会话引用则提示无法删除） |
| 状态轮询 | 每 3 秒轮询 `/api/tasks/{task_id}/` 直到完成或失败 |

### 对应接口

- `POST /api/files/upload/`
- `GET /api/files/`
- `GET /api/files/{id}/preview/`
- `GET /api/files/{id}/`
- `DELETE /api/files/{id}/`
- `GET /api/tables/{id}/schema/`
- `GET /api/tasks/{task_id}/`

---

## 五、设置页 (SettingsView)

### 布局

```
┌────────────────────────────────────────┐
│ 设置                                    │
│                                        │
│ ┌─── 个人信息 ──────────────────────┐  │
│ │ 用户名: hexiangyuan               │  │
│ │ 邮箱:   hexiangyuan@example.com   │  │
│ │ [编辑资料]                         │  │
│ └────────────────────────────────────┘  │
│                                        │
│ ┌─── 安全设置 ──────────────────────┐  │
│ │ [修改密码]                         │  │
│ └────────────────────────────────────┘  │
│                                        │
│ ┌─── 关于 ──────────────────────────┐  │
│ │ 版本: v1.0.0                      │  │
│ │ 技术栈: DRF + LangChain + Vue3   │  │
│ └────────────────────────────────────┘  │
└────────────────────────────────────────┘
```

### 组件结构

```
SettingsView
├── ProfileCard
│   ├── 用户名 (只读显示)
│   ├── 邮箱 (可编辑)
│   └── EditProfileDialog
└── SecurityCard
    └── ChangePasswordDialog
        ├── 旧密码输入框
        ├── 新密码输入框
        ├── 确认新密码输入框
        └── [保存]
```

### 对应接口

- `GET /api/auth/me/`
- `PUT /api/auth/change-password/`

---

## 六、全局组件 / 公共样式

### LoadingScreen
- 全屏加载占位，用于页面初始化或 Token 校验

### EmptyState
- 用于空列表占位（无会话、无文件、无消息）
- 图标 + 文字提示 + 操作按钮

### ConfirmDialog
- 通用确认弹窗（删除确认等）
- `el-message-box` 封装

### Toast/Snackbar
- Element Plus 的 `ElMessage` / `ElNotification`
- 操作成功/失败提示

---

## 七、状态管理 (Pinia Store)

### authStore
```typescript
{
  token: string | null,
  user: User | null,
  isAuthenticated: boolean,
  login(credentials),  // 调用 login API
  register(data),      // 调用 register API
  logout(),            // 清除 Token
  fetchMe(),           // 获取用户信息
}
```

### conversationStore
```typescript
{
  conversations: Conversation[],
  currentConversation: Conversation | null,
  messages: Message[],
  loading: boolean,
  fetchList(),
  fetchDetail(id),
  create(data),
  update(id, data),
  delete(id),
  ask(conversationId, question),
  regenerate(messageId),
  explain(messageId),
}
```

### fileStore
```typescript
{
  files: File[],
  loading: boolean,
  upload(file, tableName),
  fetchList(params),
  fetchDetail(id),
  fetchPreview(id, rows),
  delete(id),
  pollTask(taskId),
}
```

---

## 八、路由设计 (Vue Router)

```typescript
const routes = [
  {
    path: '/login',
    name: 'Login',
    component: LoginView,
    meta: { requiresAuth: false }
  },
  {
    path: '/',
    component: AppLayout,
    meta: { requiresAuth: true },
    redirect: '/chat',
    children: [
      {
        path: 'chat',
        name: 'Chat',
        component: ChatView,
        meta: { title: '对话' }
      },
      {
        path: 'chat/:id',
        name: 'ChatDetail',
        component: ChatView,
        meta: { title: '对话' }
      },
      {
        path: 'data',
        name: 'DataManagement',
        component: DataManagementView,
        meta: { title: '数据管理' }
      },
      {
        path: 'settings',
        name: 'Settings',
        component: SettingsView,
        meta: { title: '设置' }
      }
    ]
  }
]

// 路由守卫: 未登录重定向到 /login
```

---

## 九、颜色方案

| 用途 | 色值 |
|------|------|
| 主色 (Primary) | `#409EFF` (Element Plus 默认蓝) |
| 侧边栏背景 | `#1E293B` (深灰蓝) |
| 侧边栏文字 | `#CBD5E1` |
| 用户消息气泡 | `#E8F4FD` (浅蓝) |
| AI 回复气泡 | `#F8FAFC` (灰白) |
| SQL 块背景 | `#1E293B` (深色代码块) |
| SQL 块文字 | `#E2E8F0` |
| 成功 | `#67C23A` |
| 警告 | `#E6A23C` |
| 危险/错误 | `#F56C6C` |

---

## 十、响应式断点

| 设备 | 行为 |
|------|------|
| >= 1200px | 完整左右布局 |
| 768px ~ 1199px | 侧边栏可折叠（汉堡菜单） |
| < 768px | 侧边栏隐藏，通过按钮弹出抽屉 |

---

> **文档版本:** v1.0  
> **最后更新:** 2026-07-16
