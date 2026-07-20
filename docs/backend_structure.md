# 后端项目结构建议

> 技术栈: Django 5.x + Django REST Framework + Celery + Redis + MySQL

---

## 推荐目录结构

```
backend/
├── Dockerfile
├── requirements.txt
├── manage.py
├── nl2sql/                          # Django 项目配置
│   ├── __init__.py
│   ├── settings.py                  # 分环境配置（base/dev/prod）
│   ├── settings_base.py
│   ├── settings_dev.py
│   ├── settings_prod.py
│   ├── urls.py                      # 主路由
│   ├── wsgi.py
│   ├── asgi.py
│   └── celery.py                    # Celery 应用配置
│
├── apps/                            # 所有应用放在 apps 目录下
│   ├── __init__.py
│   │
│   ├── accounts/                    # 用户认证模块
│   │   ├── __init__.py
│   │   ├── models.py                # User 模型（继承 AbstractUser）
│   │   ├── serializers.py           # 注册/登录/用户信息序列化器
│   │   ├── views.py                 # 注册/登录/登出/个人信息
│   │   ├── urls.py
│   │   └── authentication.py        # 自定义 JWT 认证类
│   │
│   ├── files/                       # 文件上传与数据管理模块
│   │   ├── __init__.py
│   │   ├── models.py                # UploadedFile, TableInfo
│   │   ├── serializers.py
│   │   ├── views.py                 # 上传/列表/详情/预览/删除
│   │   ├── urls.py
│   │   ├── parsers.py               # CSV/Excel 解析器
│   │   ├── dynamic_table.py         # 动态建表/批量入库
│   │   └── tasks.py                 # Celery 异步任务（大文件解析）
│   │
│   ├── conversations/               # 会话管理模块
│   │   ├── __init__.py
│   │   ├── models.py                # Conversation, Message
│   │   ├── serializers.py
│   │   ├── views.py                 # CRUD 会话/消息列表
│   │   └── urls.py
│   │
│   ├── query/                       # NL2SQL 核心模块 ★
│   │   ├── __init__.py
│   │   ├── models.py                # 可选：查询记录日志
│   │   ├── serializers.py
│   │   ├── views.py                 # ask/regenerate/explain
│   │   ├── urls.py
│   │   ├── llm_client.py            # DeepSeek API 调用封装
│   │   ├── prompt_templates.py      # Prompt 模板 + Few-shot 示例
│   │   ├── sql_agent.py             # LangChain Agent 核心链路
│   │   ├── rag_retriever.py         # RAG 语义检索（表结构匹配）
│   │   ├── sql_executor.py          # SQL 执行器
│   │   └── sql_validator.py         # SQL 安全校验（三层防护）
│   │
│   ├── export/                      # 结果导出模块
│   │   ├── __init__.py
│   │   ├── views.py                 # CSV/Excel 导出
│   │   └── urls.py
│   │
│   ├── datasource/                  # 数据源管理（对应前端 Datasource）
│   │   ├── __init__.py
│   │   ├── models.py                # Datasource 模型
│   │   ├── serializers.py
│   │   ├── views.py                 # CRUD + 连接检查 + 表/字段管理
│   │   ├── urls.py
│   │   └── backends/               # 各数据源类型驱动
│   │       ├── __init__.py
│   │       ├── mysql.py
│   │       ├── postgresql.py
│   │       └── excel.py
│   │
│   ├── dashboard/                   # 仪表盘模块（后期开发）
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   │
│   └── system/                      # 系统管理模块
│       ├── __init__.py
│       ├── aimodel/                 # AI 模型配置
│       │   ├── models.py
│       │   ├── serializers.py
│       │   ├── views.py
│       │   └── urls.py
│       ├── appearance/              # 外观设置
│       │   ├── views.py
│       │   └── urls.py
│       ├── parameter/               # 系统参数
│       │   ├── models.py
│       │   ├── views.py
│       │   └── urls.py
│       ├── terminology/             # 术语库
│       │   ├── models.py
│       │   ├── views.py
│       │   └── urls.py
│       ├── custom_prompt/           # 自定义 Prompt
│       │   ├── models.py
│       │   ├── views.py
│       │   └── urls.py
│       ├── training/                # 数据训练
│       │   ├── models.py
│       │   ├── views.py
│       │   └── urls.py
│       ├── permission/              # 数据源权限
│       │   ├── models.py
│       │   ├── views.py
│       │   └── urls.py
│       ├── user/                    # 用户管理（管理员）
│       │   ├── serializers.py
│       │   ├── views.py
│       │   └── urls.py
│       └── variables/              # 系统变量
│           ├── models.py
│           ├── views.py
│           └── urls.py
│
├── common/                          # 公共模块
│   ├── __init__.py
│   ├── permissions.py              # 自定义权限类
│   ├── pagination.py               # 分页器
│   ├── exceptions.py               # 异常处理
│   ├── responses.py                # 统一响应格式
│   └── middlewares.py              # 自定义中间件
│
├── static/                          # 静态文件
└── media/                           # 上传文件
```

---

## 各模块开发顺序建议

```
第一阶段（核心链路，3-4天）
├── ✅ accounts          — 用户认证（登录/注册/Token）
├── ✅ conversations     — 会话 CRUD
├── ✅ files             — 文件上传 + 动态建表
├── ✅ query             — NL2SQL 核心（LLM + SQL 执行）
└── ✅ system/aimodel    — 模型配置（至少一个可用模型）

第二阶段（辅助功能，2-3天）
├── ✅ export            — 结果导出
├── ✅ system/parameter  — 聊天参数（show_sql, show_log 等）
├── ✅ system/terminology— 术语库
├── ✅ system/custom_prompt — 自定义 Prompt
└── ✅ system/training   — 数据训练

第三阶段（管理功能，2-3天）
├── ✅ system/user       — 用户管理 CRUD
├── ✅ system/appearance — 外观设置
├── ✅ system/variables  — 系统变量
├── ✅ system/permission — 数据源权限
└── ✅ datasource        — 数据源管理（支持连接外部数据库）

第四阶段（仪表盘 + 部署，后期）
├── ✅ dashboard         — 仪表盘
└── ✅ Docker 部署集成
```

---

## 关键第三方包

```txt
# requirements.txt
Django>=5.0,<5.1
djangorestframework>=3.15
djangorestframework-simplejwt>=5.3
django-cors-headers>=4.3
django-filter>=24.1
mysqlclient>=2.2
celery>=5.4
redis>=5.0
langchain>=0.3
langchain-community>=0.3
openai>=1.30       # DeepSeek API 兼容 OpenAI SDK
pandas>=2.2
openpyxl>=3.1      # Excel 读写
python-magic>=0.4  # 文件类型检测
gunicorn>=22.0
```

---

## 与前端 API 的对应关系

| 前端 API 文件 | 对应的后端模块 |
|--------------|--------------|
| `api/login.ts` | `apps/accounts/` |
| `api/user.ts` | `apps/system/user/` |
| `api/chat.ts` | `apps/conversations/` + `apps/query/` |
| `api/datasource.ts` | `apps/datasource/` + `apps/files/` |
| `api/dashboard.ts` | `apps/dashboard/` |
| `api/system.ts` | `apps/system/aimodel/` |
| `api/setting.ts` | `apps/system/terminology/` |
| `api/professional.ts` | `apps/system/terminology/` |
| `api/prompt.ts` | `apps/system/custom_prompt/` |
| `api/training.ts` | `apps/system/training/` |
| `api/permissions.ts` | `apps/system/permission/` |
| `api/variables.ts` | `apps/system/variables/` |
| `api/recommendedApi.ts` | `apps/query/` |
