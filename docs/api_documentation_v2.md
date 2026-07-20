# NL2SQL 智能查询平台 — API 接口文档 (v2.0)

> 基于前端实际代码生成的接口文档  
> 基础 URL: `http://localhost:8000/api/v1`  
> 认证方式: Token（请求头 `X-SQLBOT-TOKEN: Bearer <token>`）  
> 流式接口: 使用 `fetchStream` + `AbortController` 实现 SSE 流式响应  
> 响应格式: `application/json`

---

## 目录

1. [用户认证 (Auth)](#1-用户认证-auth)
2. [用户管理 (User)](#2-用户管理-user)
3. [对话 (Chat)](#3-对话-chat)
4. [数据源 (Datasource)](#4-数据源-datasource)
5. [表关系 (Table Relation)](#5-表关系-table-relation)
6. [仪表盘 (Dashboard)](#6-仪表盘-dashboard)
7. [AI 模型配置 (AI Model)](#7-ai-模型配置-ai-model)
8. [系统外观 (Appearance)](#8-系统外观-appearance)
9. [系统参数 (Parameter)](#9-系统参数-parameter)
10. [术语库 (Terminology)](#10-术语库-terminology)
11. [自定义 Prompt (Custom Prompt)](#11-自定义-prompt-custom-prompt)
12. [数据训练 (Data Training)](#12-数据训练-data-training)
13. [数据源权限 (DS Permission)](#13-数据源权限-ds-permission)
14. [推荐问题 (Recommended Problem)](#14-推荐问题-recommended-problem)
15. [系统变量 (System Variables)](#15-系统变量-system-variables)
16. [导出 (Export)](#16-导出-export)
17. [文件上传 (File Upload)](#17-文件上传-file-upload)

---

## 1. 用户认证 (Auth)

### 1.1 登录

```
POST /login/access-token
```

**Content-Type:** `application/x-www-form-urlencoded`

**Request Body:**
```
username=admin&password=123456
```

**Response (200):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

---

### 1.2 注册

```
POST /api/register/
```

**Request Body:**
```json
{
  "username": "string (必填, 3-32字符)",
  "password": "string (必填, 6-32字符)",
  "email": "string (可选)"
}
```

**Response (201):**
```json
{
  "id": 2,
  "username": "newuser",
  "email": "newuser@example.com",
  "created_at": "2026-07-16T10:00:00Z"
}
```

---

### 1.3 登出

```
POST /login/logout
```

**Request Body:**
```json
{
  "token": "string"
}
```

**Response (200):**
```json
{
  "msg": "logout successful"
}
```

---

### 1.4 获取当前用户信息

```
GET /user/info
```

**Response (200):**
```json
{
  "id": 1,
  "account": "admin",
  "name": "管理员",
  "email": "admin@example.com",
  "language": "zh-CN",
  "exp": 1,
  "time": 1700000000,
  "weight": 0,
  "origin": 0
}
```

---

### 1.5 修改个人密码

```
PUT /user/pwd
```

**Request Body:**
```json
{
  "oldPassword": "string",
  "newPassword": "string"
}
```

**Response (200):**
```json
{
  "msg": "password updated"
}
```

---

### 1.6 修改语言

```
PUT /user/language
```

**Request Body:**
```json
{
  "language": "zh-CN"
}
```

**Response (200):**
```json
{
  "msg": "success"
}
```

---

## 2. 用户管理 (User)

### 2.1 用户列表（分页）

```
GET /user/pager/{pageNumber}/{pageSize}?keyword=
```

| 参数 | 类型 | 说明 |
|------|------|------|
| `pageNumber` | Integer | 页码，从 1 开始 |
| `pageSize` | Integer | 每页条数 |
| `keyword` | String | Query 参数，搜索关键词 |

**Response (200):**
```json
{
  "list": [
    {
      "id": 1,
      "account": "admin",
      "name": "管理员",
      "email": "admin@example.com",
      "language": "zh-CN",
      "active": true,
      "create_time": 1700000000000
    }
  ],
  "total": 10,
  "page": 1,
  "size": 20
}
```

---

### 2.2 新增用户

```
POST /user
```

**Request Body:**
```json
{
  "account": "string",
  "name": "string",
  "email": "string",
  "password": "string"
}
```

**Response (200):** `{ "id": 2 }`

---

### 2.3 编辑用户

```
PUT /user
```

**Request Body:**
```json
{
  "id": 2,
  "name": "新名字",
  "email": "new@example.com",
  "language": "zh-CN"
}
```

**Response (200):** `{ "msg": "success" }`

---

### 2.4 删除用户

```
DELETE /user/{id}
```

**Response (200):** `{ "msg": "success" }`

---

### 2.5 批量删除用户

```
DELETE /user
```

**Request Body:**
```json
{
  "ids": [2, 3, 4]
}
```

**Response (200):** `{ "msg": "success" }`

---

### 2.6 获取用户详情

```
GET /user/{id}
```

**Response (200):**
```json
{
  "id": 2,
  "account": "newuser",
  "name": "新用户",
  "email": "new@example.com",
  "active": true,
  "create_time": 1700000000000
}
```

---

### 2.7 重置密码

```
PATCH /user/pwd/{id}
```

**Response (200):**
```json
{
  "password": "newDefaultPwd123"
}
```

---

### 2.8 启用/禁用用户

```
PATCH /user/status
```

**Request Body:**
```json
{
  "id": 2,
  "status": false
}
```

**Response (200):** `{ "msg": "success" }`

---

### 2.9 获取默认密码模板

```
GET /user/defaultPwd
```

**Response (200):**
```json
{
  "defaultPwd": "P@ssw0rd"
}
```

---

### 2.10 批量导入用户

```
POST /user/batchImport
```

**Content-Type:** `multipart/form-data`

| 参数 | 类型 | 说明 |
|------|------|------|
| `file` | File | Excel 模板文件 |

**Response (200):**
```json
{
  "success": true,
  "errorKey": "xxx-xxx"
}
```

---

### 2.11 下载导入模板

```
GET /user/template
```

**Response:** 文件流（blob），`Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`

---

### 2.12 下载导入错误记录

```
GET /user/errorRecord/{key}
```

**Response:** 文件流（blob）

---

### 2.13 清除错误记录

```
GET /user/clearErrorRecord/{key}
```

**Response (200):** `{ "msg": "success" }`

---

## 3. 对话 (Chat)

### 3.1 对话列表

```
GET /chat/list
```

**Response (200):**
```json
[
  {
    "id": 1,
    "create_time": "2026-07-16T10:00:00",
    "create_by": 1,
    "brief": "薪资分析",
    "chat_type": "sql",
    "datasource": 1,
    "engine_type": "mysql",
    "ds_type": "mysql"
  }
]
```

---

### 3.2 获取对话详情

```
GET /chat/{id}
```

**Response (200):**
```json
{
  "id": 1,
  "brief": "薪资分析",
  "create_time": "2026-07-16T10:00:00",
  "datasource": 1,
  "records": [
    {
      "id": 1,
      "chat_id": 1,
      "question": "各部门平均薪资多少",
      "sql_answer": "技术部的平均薪资为18500元",
      "sql": "SELECT department, AVG(salary) FROM ...",
      "data": [{"department": "技术部", "avg_salary": 18500}],
      "finish": true,
      "run_time": 2.5,
      "create_time": "2026-07-16T10:00:05"
    }
  ]
}
```

---

### 3.3 获取对话详情（含完整数据）

```
GET /chat/{id}/with_data
```

同 3.2 但包含完整 `data` 字段。

---

### 3.4 开始新对话

```
POST /chat/start
```

**Request Body:**
```json
{
  "brief": "薪资分析",
  "datasource": 1,
  "chat_type": "sql",
  "engine_type": "mysql"
}
```

**Response (200):**
```json
{
  "id": 2,
  "brief": "薪资分析",
  "create_time": "2026-07-16T10:00:00",
  "create_by": 1,
  "datasource": 1,
  "chat_type": "sql",
  "engine_type": "mysql",
  "records": []
}
```

---

### 3.5 重命名对话

```
POST /chat/rename
```

**Request Body:**
```json
{
  "id": 1,
  "brief": "新的对话标题"
}
```

**Response (200):** `{ "msg": "success" }`

---

### 3.6 删除对话

```
DELETE /chat/{id}
```

**Request Body:**
```json
{
  "id": 1,
  "brief": "薪资分析"
}
```

**Response (200):** `{ "msg": "success" }`

---

### 3.7 提问（流式 SSE）

```
POST /chat/question
```

> **关键接口** — 使用 `fetchStream` + `AbortController`，后端以 SSE (Server-Sent Events) 流式返回。

**Request Body:**
```json
{
  "chat_id": 1,
  "sql": "",
  "datasource": 1
}
```

**Response (SSE 流式):**
```
data: {"id": 1, "question": "各部门平均薪资多少", "sql_answer": "", "finish": false}
data: {"sql_answer": "技术部", "finish": false}
data: {"sql_answer": "技术部的平均薪资为18500", "finish": true, "sql": "SELECT ...", "data": [...]}
```

**前端取消请求:** 通过 `AbortController.abort()`

---

### 3.8 提问历史列表（分页）

```
GET /chat/question/pager/{pageNumber}/{pageSize}
```

**Response (200):**
```json
{
  "list": [...],
  "total": 50,
  "page": 1,
  "size": 20
}
```

---

### 3.9 删除单条提问

```
DELETE /chat/question/{id}
```

**Response (200):** `{ "msg": "success" }`

---

### 3.10 获取单条提问

```
GET /chat/question/{id}
```

**Response (200):**
```json
{
  "id": 1,
  "chat_id": 1,
  "question": "各部门平均薪资",
  "sql_answer": "...",
  "sql": "SELECT ...",
  "data": "...",
  "finish": true
}
```

---

### 3.11 修改提问

```
PUT /chat/question
```

**Request Body:**
```json
{
  "id": 1,
  "sql_answer": "修改后的回答"
}
```

---

### 3.12 获取图表数据

```
GET /chat/record/{record_id}/data
```

**Response (200):**
```json
{
  "data": [...]
}
```

---

### 3.13 获取预测数据

```
GET /chat/record/{record_id}/predict_data
```

---

### 3.14 获取执行日志

```
GET /chat/record/{record_id}/log
```

**Response (200):**
```json
{
  "start_time": "...",
  "finish_time": "...",
  "duration": 2.5,
  "total_tokens": 1500,
  "steps": [
    {"start_time": "...", "operate": "构造Prompt", "local_operation": true, "error": false},
    {"start_time": "...", "operate": "调用LLM", "error": false},
    {"start_time": "...", "operate": "执行SQL", "message": "查询成功，返回10行", "error": false}
  ]
}
```

---

### 3.15 获取 Token 用量

```
GET /chat/record/{record_id}/usage
```

**Response (200):**
```json
{
  "total_tokens": 1500,
  "prompt_tokens": 1200,
  "completion_tokens": 300
}
```

---

### 3.16 分析记录（流式）

```
GET /chat/record/{record_id}/analysis
```

流式返回分析内容。

---

### 3.17 预测（流式）

```
GET /chat/record/{record_id}/predict
```

流式返回预测内容。

---

### 3.18 推荐问题（流式）

```
GET /chat/recommend_questions/{record_id}
```

流式返回推荐问题列表。

---

### 3.19 近期问题

```
GET /chat/recent_questions/{datasource_id}
```

**Response (200):**
```json
[
  {"question": "各部门平均薪资"},
  {"question": "最高薪资的员工是谁"}
]
```

---

### 3.20 检查默认 LLM 模型

```
GET /system/aimodel/default
```

**Response (200):**
```json
{
  "id": 1,
  "name": "DeepSeek-V3",
  "model_type": "deepseek",
  "api_base": "https://api.deepseek.com"
}
```

---

## 4. 数据源 (Datasource)

### 4.1 添加数据源

```
POST /datasource/add
```

**Request Body:**
```json
{
  "name": "测试MySQL",
  "type": "mysql",
  "configuration": {
    "host": "127.0.0.1",
    "port": 3306,
    "username": "root",
    "password": "123456",
    "database": "test"
  }
}
```

**Response (200):**
```json
{
  "id": 1,
  "name": "测试MySQL",
  "type": "mysql"
}
```

---

### 4.2 检查数据源连接

```
POST /datasource/check
```

**Request Body:** 同添加数据源的配置结构

**Response (200):**
```json
{
  "success": true,
  "msg": "连接成功"
}
```

---

### 4.3 按 ID 检查连接

```
POST /datasource/check/{id}
```

---

### 4.4 数据源列表

```
GET /datasource/list
```

**Response (200):**
```json
[
  {
    "id": 1,
    "name": "测试MySQL",
    "type": "mysql",
    "configuration": {},
    "create_time": "2026-07-16T10:00:00"
  }
]
```

---

### 4.5 更新数据源

```
POST /datasource/update
```

---

### 4.6 删除数据源

```
POST /datasource/delete/{id}/{name}
```

---

### 4.7 获取数据源详情

```
POST /datasource/get/{id}
```

---

### 4.8 获取表列表

```
POST /datasource/getTables/{id}
```

**Response (200):**
```json
["salary_data", "employee_info", "department"]
```

---

### 4.9 按配置获取表列表

```
POST /datasource/getTablesByConf
```

---

### 4.10 获取字段列表

```
POST /datasource/getFields/{id}/{table_name}
```

**Response (200):**
```json
[
  {"name": "id", "type": "int", "comment": "主键"},
  {"name": "department", "type": "varchar(100)", "comment": "部门"},
  {"name": "salary", "type": "decimal(10,2)", "comment": "薪资"}
]
```

---

### 4.11 执行 SQL

```
POST /datasource/execSql/{id}
```

**Request Body:**
```json
{
  "sql": "SELECT * FROM salary_data LIMIT 10"
}
```

**Response (200):**
```json
{
  "columns": ["id", "department", "salary"],
  "rows": [[1, "技术部", 18500]],
  "row_count": 10,
  "execution_time": 0.15
}
```

---

### 4.12 选择表

```
POST /datasource/chooseTables/{id}
```

---

### 4.13 获取表列表（含详细信息）

```
POST /datasource/tableList/{id}
```

**Response (200):**
```json
[
  {
    "name": "salary_data",
    "rows": 15000,
    "columns": 5,
    "size": "3.2MB"
  }
]
```

---

### 4.14 获取字段列表（含搜索）

```
POST /datasource/fieldList/{id}
```

**Request Body:**
```json
{
  "fieldName": "salary"
}
```

---

### 4.15 编辑字段注释

```
POST /datasource/editLocalComment
```

---

### 4.16 预览数据

```
POST /datasource/previewData/{id}
```

---

### 4.17 编辑表

```
POST /datasource/editTable
```

---

### 4.18 编辑字段

```
POST /datasource/editField
```

---

### 4.19 获取 Schema

```
POST /datasource/getSchemaByConf
```

---

### 4.20 同步字段

```
POST /datasource/syncFields/{id}
```

---

### 4.21 导出 Schema

```
GET /datasource/exportDsSchema/{id}
```

**Response:** 文件流（blob）

---

### 4.22 导入到数据库

```
POST /datasource/importToDb
```

---

## 5. 表关系 (Table Relation)

### 5.1 获取表关系

```
POST /table_relation/get/{id}
```

### 5.2 保存表关系

```
POST /table_relation/save/{dsId}
```

---

## 6. 仪表盘 (Dashboard)

### 6.1 资源列表

```
POST /dashboard/list_resource
```

### 6.2 加载资源

```
POST /dashboard/load_resource
```

### 6.3 创建资源

```
POST /dashboard/create_resource
```

### 6.4 更新资源

```
POST /dashboard/update_resource
```

### 6.5 创建画布

```
POST /dashboard/create_canvas
```

### 6.6 更新画布

```
POST /dashboard/update_canvas
```

### 6.7 检查名称

```
POST /dashboard/check_name
```

### 6.8 删除资源

```
DELETE /dashboard/delete_resource/{id}/{name}
```

### 6.9 移动资源

```
DELETE /dashboard/move_resource/{id}
```

---

## 7. AI 模型配置 (AI Model)

### 7.1 模型列表

```
GET /system/aimodel
```

### 7.2 添加模型

```
POST /system/aimodel
```

### 7.3 编辑模型

```
PUT /system/aimodel
```

### 7.4 删除模型

```
DELETE /system/aimodel/{id}
```

### 7.5 获取模型详情

```
GET /system/aimodel/{id}
```

### 7.6 设为默认

```
PUT /system/aimodel/default/{id}
```

### 7.7 检查模型状态（流式）

```
GET /system/aimodel/status
```

### 7.8 获取默认模型

```
GET /system/aimodel/default
```

---

## 8. 系统外观 (Appearance)

### 8.1 获取外观配置

```
GET /system/appearance/ui
```

**Response (200):**
```json
[
  {"pkey": "themeColor", "pval": "blue"},
  {"pkey": "name", "pval": "NL2SQL 平台"},
  {"pkey": "slogan", "pval": "智能数据查询平台"},
  {"pkey": "showSlogan", "pval": "1"}
]
```

---

## 9. 系统参数 (Parameter)

### 9.1 获取聊天参数

```
GET /system/parameter/chat
```

**Response (200):**
```json
[
  {"pkey": "chat.show_sql", "pval": "true"},
  {"pkey": "chat.show_log", "pval": "true"},
  {"pkey": "chat.limit_rows", "pval": "true"},
  {"pkey": "chat.sqlbot_name", "pval": "NL2SQL"}
]
```

---

## 10. 术语库 (Terminology)

### 10.1 术语列表

```
GET /settings/terminology/pager/{pageNumber}/{pageSize}
```

### 10.2 新增术语

```
POST /settings/terminology
```

### 10.3 编辑术语

```
PUT /settings/terminology
```

### 10.4 删除术语

```
DELETE /settings/terminology/{id}
```

### 10.5 获取术语详情

```
GET /settings/terminology/{id}
```

---

## 11. 自定义 Prompt (Custom Prompt)

### 11.1 Prompt 列表

```
GET /system/custom_prompt/{type}/page/{pageNumber}/{pageSize}
```

### 11.2 更新/新增 Prompt

```
PUT /system/custom_prompt
```

### 11.3 删除 Prompt

```
DELETE /system/custom_prompt
```

### 11.4 获取 Prompt 详情

```
GET /system/custom_prompt/{id}
```

### 11.5 导出

```
GET /system/custom_prompt/{type}/export
```

---

## 12. 数据训练 (Data Training)

### 12.1 训练数据列表

```
GET /system/data-training/page/{pageNumber}/{pageSize}
```

### 12.2 更新训练数据

```
PUT /system/data-training
```

### 12.3 删除训练数据

```
DELETE /system/data-training
```

### 12.4 获取训练数据详情

```
GET /system/data-training/{id}
```

### 12.5 启用/禁用

```
GET /system/data-training/{id}/enable/{enabled}
```

### 12.6 导出

```
GET /system/data-training/export
```

---

## 13. 数据源权限 (DS Permission)

### 13.1 权限列表

```
POST /ds_permission/list
```

### 13.2 保存权限

```
POST /ds_permission/save
```

### 13.3 删除权限

```
POST /ds_permission/delete/{id}
```

---

## 14. 推荐问题 (Recommended Problem)

### 14.1 获取数据源推荐问题

```
GET /recommended_problem/get_datasource_recommended/{dsId}
```

### 14.2 保存推荐问题

```
POST /recommended_problem/save_recommended_problem
```

### 14.3 获取数据源推荐基础

```
GET /recommended_problem/get_datasource_recommended_base/{datasource_id}
```

---

## 15. 系统变量 (System Variables)

### 15.1 保存变量

```
POST /sys_variable/save
```

### 15.2 变量列表（全部）

```
POST /sys_variable/listAll
```

### 15.3 变量列表（分页）

```
POST /sys_variable/listPage/{pageNumber}/{pageSize}
```

### 15.4 删除变量

```
POST /sys_variable/delete
```

---

## 16. 导出 (Export)

### 16.1 导出查询结果为 Excel

```
GET /chat/record/{record_id}/excel/export/{chat_id}
```

**Response:** 文件流（blob）

---

## 17. 文件上传 (File Upload)

### 17.1 上传 CSV/Excel 文件并导入

```
POST /datasource/importToDb
```

**Content-Type:** `multipart/form-data`

| 参数 | 类型 | 说明 |
|------|------|------|
| `file` | File | CSV 或 Excel 文件 |
| `name` | String | 数据表名称 |

---

## 附：路径汇总

> ✅ = 需要实现  ❌ = 已剔除（前端代码中移除）  🔄 = 需要适配

| 方法 | 路径 | 状态 |
|------|------|------|
| POST | /login/access-token | ✅ |
| POST | /login/logout | ✅ |
| GET | /user/info | ✅ |
| PUT | /user/pwd | ✅ |
| PUT | /user/language | ✅ |
| GET | /user/pager/{pageNum}/{pageSize} | ✅ |
| POST/PUT/DELETE/GET | /user | ✅ |
| PATCH | /user/pwd/{id} | ✅ |
| PATCH | /user/status | ✅ |
| GET | /user/defaultPwd | ✅ |
| GET/POST | /chat/list, /chat/start | ✅ |
| GET/DELETE | /chat/{id} | ✅ |
| POST | /chat/rename | ✅ |
| POST/GET/PUT/DELETE | /chat/question | ✅ |
| GET | /chat/record/{id}/data, /log, /usage | ✅ |
| GET | /chat/record/{id}/analysis, /predict | ✅ |
| GET | /chat/recommend_questions/{id} | ✅ |
| GET | /chat/recent_questions/{dsId} | ✅ |
| POST/GET | /datasource/* | ✅ |
| POST | /table_relation/* | ✅ |
| POST/DELETE | /dashboard/* | ✅ |
| GET/POST/PUT/DELETE | /system/aimodel | ✅ |
| GET | /system/appearance/ui | ✅ |
| GET | /system/parameter/chat | ✅ |
| GET/POST/PUT/DELETE | /settings/terminology | ✅ |
| GET/PUT/DELETE | /system/custom_prompt | ✅ |
| GET/PUT/DELETE | /system/data-training | ✅ |
| POST | /ds_permission/* | ✅ |
| GET/POST | /recommended_problem/* | ✅ |
| POST | /sys_variable/* | ✅ |
| POST/GET | /system/assistant | ❌ 剔除 |
| GET/POST/PUT/DELETE | /system/embedded | ❌ 剔除 |
| GET/POST/PUT/DELETE | /system/workspace | ❌ 剔除 |
| GET | /system/audit/* | ❌ 剔除 |
| GET/POST | /system/license | ❌ 剔除 |

---

> **文档版本:** v2.0  
> **生成依据:** 前端实际代码（API 层、Store 层、View 层）  
> **注意事项:**
> 1. 登录接口前端使用了 `LicenseGenerator.sqlbotEncrypt()` 加密密码，开发阶段可暂时跳过
> 2. 提问接口使用 SSE 流式返回，需后端实现流式响应
> 3. 前端 Token 存储在 `localStorage` 的 `user.token` key 下
> 4. 请求头统一使用 `X-SQLBOT-TOKEN: Bearer <token>`
