# NL2SQL 智能查询平台 — API 接口文档

> 基础 URL: `/api/v1`  
> 认证方式: JWT Token（`Authorization: Bearer <token>`）  
> 请求体格式: `application/json`  
> 响应格式: `application/json`

---

## 目录

1. [用户认证 (Auth)](#1-用户认证-auth)
2. [文件管理 (Files)](#2-文件管理-files)
3. [数据表管理 (Tables)](#3-数据表管理-tables)
4. [会话管理 (Conversations)](#4-会话管理-conversations)
5. [消息与查询 (Messages/Query)](#5-消息与查询-messagesquery)
6. [结果导出 (Export)](#6-结果导出-export)
7. [异步任务状态 (Tasks)](#7-异步任务状态-tasks)
8. [全局错误码](#8-全局错误码)

---

## 1. 用户认证 (Auth)

### 1.1 注册

```
POST /api/auth/register/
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
  "id": 1,
  "username": "hexiangyuan",
  "email": "hexiangyuan@example.com",
  "created_at": "2026-07-16T10:00:00Z"
}
```

**Error (400):**
```json
{
  "username": ["该用户名已存在"],
  "password": ["密码长度不能少于6位"]
}
```

---

### 1.2 登录

```
POST /api/auth/login/
```

**Request Body:**
```json
{
  "username": "string (必填)",
  "password": "string (必填)"
}
```

**Response (200):**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIs...",
  "refresh": "eyJhbGciOiJIUzI1NiIs...",
  "user": {
    "id": 1,
    "username": "hexiangyuan"
  }
}
```

---

### 1.3 刷新 Token

```
POST /api/auth/token/refresh/
```

**Request Body:**
```json
{
  "refresh": "string (必填)"
}
```

**Response (200):**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIs..."
}
```

---

### 1.4 获取当前用户信息

```
GET /api/auth/me/
```

**Headers:** `Authorization: Bearer <access_token>`

**Response (200):**
```json
{
  "id": 1,
  "username": "hexiangyuan",
  "email": "hexiangyuan@example.com",
  "file_count": 3,
  "conversation_count": 12,
  "created_at": "2026-07-16T10:00:00Z"
}
```

---

### 1.5 修改密码

```
PUT /api/auth/change-password/
```

**Headers:** `Authorization: Bearer <access_token>`

**Request Body:**
```json
{
  "old_password": "string (必填)",
  "new_password": "string (必填, 6-32字符)"
}
```

**Response (200):**
```json
{
  "detail": "密码修改成功"
}
```

---

## 2. 文件管理 (Files)

### 2.1 上传文件

```
POST /api/files/upload/
```

**Headers:** `Authorization: Bearer <access_token>`  
**Content-Type:** `multipart/form-data`

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `file` | File | 是 | CSV 或 Excel 文件 (.csv, .xlsx, .xls) |
| `table_name` | String | 否 | 自定义表名，默认用文件名 |

**Response (201) — 同步处理（小文件 < 5MB）:**
```json
{
  "id": 1,
  "file_name": "salary_data.xlsx",
  "file_size": 2048576,
  "status": "done",
  "table": {
    "id": 1,
    "table_name": "salary_data",
    "display_name": "salary_data",
    "row_count": 15000,
    "column_count": 8,
    "columns": [
      {"name": "department", "dtype": "object"},
      {"name": "salary", "dtype": "float64"},
      {"name": "employee_name", "dtype": "object"}
    ]
  },
  "created_at": "2026-07-16T10:00:00Z"
}
```

**Response (202) — 异步处理（大文件 >= 5MB）:**
```json
{
  "id": 1,
  "file_name": "large_data.xlsx",
  "file_size": 52428800,
  "status": "processing",
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "created_at": "2026-07-16T10:00:00Z"
}
```

**Error (400):**
```json
{
  "detail": "不支持的文件格式，仅支持 .csv, .xlsx, .xls"
}
```

---

### 2.2 文件列表

```
GET /api/files/
```

**Headers:** `Authorization: Bearer <access_token>`

**Query Parameters:**
| 参数 | 类型 | 说明 |
|------|------|------|
| `page` | Integer | 页码，默认 1 |
| `page_size` | Integer | 每页数量，默认 20 |
| `status` | String | 筛选状态：all/done/processing/failed |
| `search` | String | 按文件名搜索 |

**Response (200):**
```json
{
  "count": 10,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "file_name": "salary_data.xlsx",
      "file_size": 2048576,
      "status": "done",
      "table_id": 1,
      "table_name": "salary_data",
      "row_count": 15000,
      "created_at": "2026-07-16T10:00:00Z"
    }
  ]
}
```

---

### 2.3 文件详情

```
GET /api/files/{id}/
```

**Headers:** `Authorization: Bearer <access_token>`

**Response (200):**
```json
{
  "id": 1,
  "file_name": "salary_data.xlsx",
  "file_size": 2048576,
  "status": "done",
  "table": {
    "id": 1,
    "table_name": "salary_data",
    "display_name": "salary_data",
    "row_count": 15000,
    "column_count": 8,
    "columns": [
      {"name": "department", "dtype": "object", "nullable": false, "sample_values": ["技术部", "市场部", "财务部"]},
      {"name": "salary", "dtype": "float64", "nullable": false, "sample_values": [15000, 12000, 18000]}
    ],
    "created_at": "2026-07-16T10:00:00Z"
  },
  "created_at": "2026-07-16T10:00:00Z"
}
```

---

### 2.4 预览文件数据

```
GET /api/files/{id}/preview/
```

**Headers:** `Authorization: Bearer <access_token>`

**Query Parameters:**
| 参数 | 类型 | 说明 |
|------|------|------|
| `rows` | Integer | 预览行数，默认 20，最大 100 |

**Response (200):**
```json
{
  "columns": ["department", "salary", "employee_name"],
  "rows": [
    ["技术部", 15000, "张三"],
    ["市场部", 12000, "李四"]
  ],
  "total_rows": 15000
}
```

---

### 2.5 删除文件

```
DELETE /api/files/{id}/
```

**Headers:** `Authorization: Bearer <access_token>`

**Response (204):** 无内容

**Error (409):**
```json
{
  "detail": "该文件已被会话引用，无法删除"
}
```

---

## 3. 数据表管理 (Tables)

### 3.1 获取用户所有数据表

```
GET /api/tables/
```

**Headers:** `Authorization: Bearer <access_token>`

**Response (200):**
```json
{
  "count": 3,
  "results": [
    {
      "id": 1,
      "table_name": "salary_data",
      "display_name": "薪资数据表",
      "row_count": 15000,
      "column_count": 8,
      "columns": [
        {"name": "department", "dtype": "object", "comment": "部门"},
        {"name": "salary", "dtype": "float64", "comment": "薪资"}
      ],
      "created_at": "2026-07-16T10:00:00Z"
    }
  ]
}
```

---

### 3.2 获取表结构详情

```
GET /api/tables/{id}/schema/
```

**Headers:** `Authorization: Bearer <access_token>`

**Response (200):**
```json
{
  "id": 1,
  "table_name": "salary_data",
  "columns": [
    {
      "name": "department",
      "dtype": "varchar(100)",
      "nullable": false,
      "sample_values": ["技术部", "市场部", "财务部"],
      "distinct_count": 5
    },
    {
      "name": "salary",
      "dtype": "decimal(10,2)",
      "nullable": false,
      "min": 5000.00,
      "max": 50000.00,
      "avg": 18500.00
    }
  ],
  "row_count": 15000,
  "size_mb": 3.2
}
```

---

## 4. 会话管理 (Conversations)

### 4.1 创建会话

```
POST /api/conversations/
```

**Headers:** `Authorization: Bearer <access_token>`

**Request Body:**
```json
{
  "title": "string (可选, 默认自动生成)",
  "table_ids": [1, 2]
}
```

**Response (201):**
```json
{
  "id": 1,
  "title": "薪资数据分析",
  "table_ids": [1, 2],
  "message_count": 0,
  "created_at": "2026-07-16T10:00:00Z",
  "updated_at": "2026-07-16T10:00:00Z"
}
```

---

### 4.2 会话列表

```
GET /api/conversations/
```

**Headers:** `Authorization: Bearer <access_token>`

**Query Parameters:**
| 参数 | 类型 | 说明 |
|------|------|------|
| `page` | Integer | 页码，默认 1 |
| `page_size` | Integer | 每页数量，默认 20 |
| `search` | String | 按标题搜索 |

**Response (200):**
```json
{
  "count": 5,
  "results": [
    {
      "id": 1,
      "title": "薪资数据分析",
      "message_count": 12,
      "last_message_preview": "技术部平均薪资是多少？",
      "created_at": "2026-07-16T10:00:00Z",
      "updated_at": "2026-07-16T11:30:00Z"
    }
  ]
}
```

---

### 4.3 会话详情（含消息列表）

```
GET /api/conversations/{id}/
```

**Headers:** `Authorization: Bearer <access_token>`

**Query Parameters:**
| 参数 | 类型 | 说明 |
|------|------|------|
| `page` | Integer | 消息页码，默认 1 |
| `page_size` | Integer | 每页消息数，默认 50 |

**Response (200):**
```json
{
  "id": 1,
  "title": "薪资数据分析",
  "table_ids": [1, 2],
  "messages": [
    {
      "id": 1,
      "role": "user",
      "content": "技术部平均薪资是多少？",
      "created_at": "2026-07-16T10:00:00Z"
    },
    {
      "id": 2,
      "role": "assistant",
      "content": "技术部的平均薪资为 18,500 元",
      "sql": "SELECT department, AVG(salary) as avg_salary FROM salary_data WHERE department = '技术部' GROUP BY department",
      "sql_result": [
        {"department": "技术部", "avg_salary": 18500.00}
      ],
      "execution_time": 0.15,
      "created_at": "2026-07-16T10:00:05Z"
    }
  ],
  "created_at": "2026-07-16T10:00:00Z",
  "updated_at": "2026-07-16T11:30:00Z"
}
```

---

### 4.4 更新会话标题

```
PUT /api/conversations/{id}/
```

**Headers:** `Authorization: Bearer <access_token>`

**Request Body:**
```json
{
  "title": "string (必填)"
}
```

**Response (200):**
```json
{
  "id": 1,
  "title": "2026年Q2薪资分析",
  "updated_at": "2026-07-16T12:00:00Z"
}
```

---

### 4.5 删除会话

```
DELETE /api/conversations/{id}/
```

**Headers:** `Authorization: Bearer <access_token>`

**Response (204):** 无内容

---

## 5. 消息与查询 (Messages/Query)

### 5.1 提问（核心 NL2SQL 接口）

```
POST /api/query/ask/
```

**Headers:** `Authorization: Bearer <access_token>`

**Request Body:**
```json
{
  "conversation_id": 1,
  "question": "各部门平均薪资是多少？按薪资降序排列"
}
```

**Response (200) — 执行成功:**
```json
{
  "message_id": 3,
  "role": "assistant",
  "content": "各部门平均薪资从高到低排列如下：\n1. 技术部 - 18,500 元\n2. 市场部 - 15,200 元\n3. 财务部 - 13,800 元",
  "sql": "SELECT department, AVG(salary) as avg_salary FROM salary_data GROUP BY department ORDER BY avg_salary DESC",
  "sql_result": [
    {"department": "技术部", "avg_salary": 18500.00},
    {"department": "市场部", "avg_salary": 15200.00},
    {"department": "财务部", "avg_salary": 13800.00}
  ],
  "columns": ["department", "avg_salary"],
  "row_count": 3,
  "execution_time": 0.15,
  "llm_latency": 2.3,
  "total_latency": 2.8,
  "tables_used": ["salary_data"]
}
```

**Response (200) — 执行失败但修正成功:**
```json
{
  "message_id": 3,
  "role": "assistant",
  "content": "各部门平均薪资从高到低排列如下：...",
  "sql": "SELECT ...",
  "sql_result": [...],
  "execution_time": 0.12,
  "correction_rounds": 1,
  "error_log": ["第一次执行失败: 字段名 salary 不存在，已修正为 salary_amount"],
  "total_latency": 4.5
}
```

**Response (200) — 执行失败且修正也失败:**
```json
{
  "message_id": 3,
  "role": "assistant",
  "content": "抱歉，我无法生成正确的 SQL 查询语句。错误原因：表 salary_data 中不存在与'利润'相关的字段。请尝试换个问法，或检查数据表中是否包含该字段。",
  "sql": null,
  "sql_result": null,
  "execution_time": null,
  "correction_rounds": 2,
  "error_log": ["第1次: ...", "第2次: ..."],
  "total_latency": 6.2
}
```

**Error (400):**
```json
{
  "detail": "会话不存在或无权访问"
}
```

---

### 5.2 重新生成

```
POST /api/query/regenerate/
```

**Headers:** `Authorization: Bearer <access_token>`

**Request Body:**
```json
{
  "message_id": 3
}
```

**Response (200):** 格式同 5.1 成功响应

---

### 5.3 解释 SQL

```
POST /api/query/explain/
```

**Headers:** `Authorization: Bearer <access_token>`

**Request Body:**
```json
{
  "message_id": 3
}
```

**Response (200):**
```json
{
  "message_id": 4,
  "role": "assistant",
  "content": "这条SQL的作用是查询各部门的平均薪资，并按平均薪资从高到低排序。\n\n- `SELECT department, AVG(salary) as avg_salary` — 选择部门字段并计算薪资金段的平均值\n- `FROM salary_data` — 从薪资数据表中查询\n- `GROUP BY department` — 按部门分组\n- `ORDER BY avg_salary DESC` — 按平均薪资降序排列"
}
```

---

### 5.4 获取单条消息详情

```
GET /api/messages/{id}/
```

**Headers:** `Authorization: Bearer <access_token>`

**Response (200):**
```json
{
  "id": 3,
  "conversation_id": 1,
  "role": "assistant",
  "content": "各部门平均薪资...",
  "sql": "SELECT ...",
  "sql_result": [...],
  "columns": ["department", "avg_salary"],
  "row_count": 3,
  "execution_time": 0.15,
  "total_latency": 2.8,
  "created_at": "2026-07-16T10:00:05Z"
}
```

---

## 6. 结果导出 (Export)

### 6.1 导出查询结果

```
POST /api/export/
```

**Headers:** `Authorization: Bearer <access_token>`

**Request Body:**
```json
{
  "message_id": 3,
  "format": "csv"
}
```

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `message_id` | Integer | 是 | 消息ID |
| `format` | String | 是 | 导出格式：`csv` 或 `xlsx` |

**Response (200):** 文件流下载

**Headers:**
```
Content-Type: text/csv
Content-Disposition: attachment; filename="query_result_20260716_100005.csv"
```

---

## 7. 异步任务状态 (Tasks)

### 7.1 查询任务状态

```
GET /api/tasks/{task_id}/
```

**Headers:** `Authorization: Bearer <access_token>`

**Response (200):**
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "processing",
  "progress": 45,
  "detail": "正在解析第 45000/100000 行数据...",
  "created_at": "2026-07-16T10:00:00Z"
}
```

**状态枚举:** `pending` → `processing` → `success` / `failure`

**Response when success:**
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "success",
  "progress": 100,
  "result": {
    "table_id": 1,
    "table_name": "large_data",
    "row_count": 100000,
    "columns": [...]
  }
}
```

---

## 8. 全局错误码

| HTTP 状态码 | 错误码 | 说明 |
|-------------|--------|------|
| 400 | `invalid_input` | 请求参数校验失败 |
| 401 | `unauthorized` | 未提供 token 或 token 已过期 |
| 403 | `permission_denied` | 无权访问该资源 |
| 404 | `not_found` | 资源不存在 |
| 409 | `conflict` | 资源冲突（如删除被引用的文件） |
| 413 | `file_too_large` | 文件超过大小限制（默认 100MB） |
| 415 | `unsupported_media_type` | 不支持的文件格式 |
| 429 | `rate_limited` | 请求频率超限 |
| 500 | `internal_error` | 服务器内部错误 |

**统一错误响应格式:**
```json
{
  "error_code": "invalid_input",
  "detail": "人类可读的错误描述",
  "fields": {
    "field_name": ["具体错误信息"]
  }
}
```

---

## 附：接口路径汇总

```
POST   /api/auth/register/
POST   /api/auth/login/
POST   /api/auth/token/refresh/
GET    /api/auth/me/
PUT    /api/auth/change-password/

POST   /api/files/upload/
GET    /api/files/
GET    /api/files/{id}/
GET    /api/files/{id}/preview/
DELETE /api/files/{id}/

GET    /api/tables/
GET    /api/tables/{id}/schema/

POST   /api/conversations/
GET    /api/conversations/
GET    /api/conversations/{id}/
PUT    /api/conversations/{id}/
DELETE /api/conversations/{id}/

POST   /api/query/ask/
POST   /api/query/regenerate/
POST   /api/query/explain/
GET    /api/messages/{id}/

POST   /api/export/

GET    /api/tasks/{task_id}/
```

---

> **文档版本:** v1.0  
> **最后更新:** 2026-07-16
