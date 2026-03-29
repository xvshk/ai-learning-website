# API 接口文档

本文档详细说明 AI学习网站 的所有后端 API 接口。

**基础URL**: `http://localhost:5000/api`

**数据格式**: 所有请求和响应均为 JSON 格式

**认证方式**: JWT Token (Bearer Token)

---

## 📋 目录

1. [认证接口](#认证接口)
2. [用户接口](#用户接口)
3. [课程接口](#课程接口)
4. [AI术语接口](#ai术语接口)
5. [后台管理接口](#后台管理接口)
6. [错误码说明](#错误码说明)

---

## 认证接口

### 1. 用户注册

**接口**: `POST /auth/register`

**描述**: 注册新用户账号

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| username | string | 是 | 用户名，3-20个字符 |
| email | string | 是 | 邮箱地址 |
| password | string | 是 | 密码，至少6位 |
| full_name | string | 否 | 真实姓名 |

**请求示例**:
```json
{
  "username": "testuser",
  "email": "test@example.com",
  "password": "123456",
  "full_name": "测试用户"
}
```

**成功响应** (201):
```json
{
  "message": "注册成功",
  "user": {
    "id": 5,
    "username": "testuser",
    "email": "test@example.com",
    "full_name": "测试用户",
    "avatar": null,
    "bio": null,
    "role": "student",
    "level": 1,
    "points": 0,
    "created_at": "2026-03-29T10:00:00"
  }
}
```

**错误响应** (400):
```json
{
  "error": "用户名已存在"
}
```

---

### 2. 用户登录

**接口**: `POST /auth/login`

**描述**: 用户登录获取 JWT Token

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| username | string | 是 | 用户名 |
| password | string | 是 | 密码 |

**请求示例**:
```json
{
  "username": "admin",
  "password": "admin123"
}
```

**成功响应** (200):
```json
{
  "message": "登录成功",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com",
    "full_name": "管理员",
    "avatar": null,
    "role": "admin",
    "level": 1,
    "points": 0
  }
}
```

**错误响应** (401):
```json
{
  "error": "用户名或密码错误"
}
```

---

### 3. 获取用户资料

**接口**: `GET /auth/profile`

**描述**: 获取当前登录用户的详细资料

**认证**: 需要 JWT Token

**请求头**:
```
Authorization: Bearer <token>
```

**成功响应** (200):
```json
{
  "id": 1,
  "username": "admin",
  "email": "admin@example.com",
  "full_name": "管理员",
  "avatar": "https://example.com/avatar.jpg",
  "bio": "这是个人简介",
  "role": "admin",
  "level": 1,
  "points": 0,
  "created_at": "2026-03-28T16:22:44",
  "updated_at": "2026-03-29T10:00:00"
}
```

**错误响应** (401):
```json
{
  "error": "Authorization required",
  "message": "请先登录"
}
```

---

### 4. 更新用户资料

**接口**: `PUT /auth/profile`

**描述**: 更新当前用户的个人资料

**认证**: 需要 JWT Token

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| full_name | string | 否 | 真实姓名，最多50字符 |
| avatar | string | 否 | 头像URL |
| bio | string | 否 | 个人简介，最多200字符 |

**请求示例**:
```json
{
  "full_name": "新姓名",
  "avatar": "https://example.com/new-avatar.jpg",
  "bio": "这是新的个人简介"
}
```

**成功响应** (200):
```json
{
  "message": "资料更新成功",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com",
    "full_name": "新姓名",
    "avatar": "https://example.com/new-avatar.jpg",
    "bio": "这是新的个人简介",
    "role": "admin",
    "level": 1,
    "points": 0
  }
}
```

---

### 5. 修改密码

**接口**: `POST /auth/change-password`

**描述**: 修改当前用户密码

**认证**: 需要 JWT Token

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| old_password | string | 是 | 原密码 |
| new_password | string | 是 | 新密码，至少6位 |

**请求示例**:
```json
{
  "old_password": "admin123",
  "new_password": "newpassword456"
}
```

**成功响应** (200):
```json
{
  "message": "密码修改成功"
}
```

**错误响应** (400):
```json
{
  "error": "原密码错误"
}
```

---

### 6. 获取用户学习统计

**接口**: `GET /auth/stats`

**描述**: 获取当前用户的学习统计数据和成就

**认证**: 需要 JWT Token

**成功响应** (200):
```json
{
  "terms_learned": 10,
  "courses_completed": 2,
  "study_days": 30,
  "total_study_time": 360,
  "points": 150,
  "level": 2,
  "next_level_points": 200,
  "achievements": [
    {
      "id": 1,
      "name": "初学者",
      "description": "完成首次登录",
      "icon": "Star",
      "unlocked": true,
      "unlocked_at": "2026-03-28T16:22:44"
    },
    {
      "id": 2,
      "name": "学习者",
      "description": "累计学习7天",
      "icon": "Calendar",
      "unlocked": true,
      "unlocked_at": null
    }
  ]
}
```

---

## 用户接口

### 获取用户列表（管理员）

**接口**: `GET /admin/users`

**描述**: 获取所有用户列表（支持分页和筛选）

**认证**: 需要 JWT Token + 管理员权限

**查询参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| page | integer | 否 | 页码，默认1 |
| per_page | integer | 否 | 每页数量，默认10 |
| role | string | 否 | 角色筛选（student/teacher/admin）|

**请求示例**:
```
GET /api/admin/users?page=1&per_page=10&role=student
```

**成功响应** (200):
```json
{
  "users": [
    {
      "id": 1,
      "username": "admin",
      "email": "admin@example.com",
      "full_name": "管理员",
      "role": "admin",
      "created_at": "2026-03-28T16:22:44"
    }
  ],
  "total": 4,
  "pages": 1,
  "current_page": 1
}
```

---

### 创建用户（管理员）

**接口**: `POST /admin/users`

**描述**: 管理员创建新用户

**认证**: 需要 JWT Token + 管理员权限

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| username | string | 是 | 用户名 |
| email | string | 是 | 邮箱 |
| password | string | 是 | 密码 |
| role | string | 否 | 角色，默认student |
| full_name | string | 否 | 真实姓名 |

**请求示例**:
```json
{
  "username": "newuser",
  "email": "new@example.com",
  "password": "123456",
  "role": "student",
  "full_name": "新用户"
}
```

**成功响应** (201):
```json
{
  "message": "用户创建成功",
  "user": {
    "id": 6,
    "username": "newuser",
    "email": "new@example.com",
    "full_name": "新用户",
    "role": "student"
  }
}
```

---

### 更新用户（管理员）

**接口**: `PUT /admin/users/{user_id}`

**描述**: 管理员更新用户信息

**认证**: 需要 JWT Token + 管理员权限

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| user_id | integer | 用户ID |

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| username | string | 否 | 用户名 |
| email | string | 否 | 邮箱 |
| full_name | string | 否 | 真实姓名 |
| role | string | 否 | 角色 |
| password | string | 否 | 新密码（留空则不修改）|

**成功响应** (200):
```json
{
  "message": "用户更新成功",
  "user": {
    "id": 6,
    "username": "newuser",
    "email": "new@example.com",
    "full_name": "更新的姓名",
    "role": "teacher"
  }
}
```

---

### 删除用户（管理员）

**接口**: `DELETE /admin/users/{user_id}`

**描述**: 管理员删除用户

**认证**: 需要 JWT Token + 管理员权限

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| user_id | integer | 用户ID |

**成功响应** (200):
```json
{
  "message": "用户删除成功"
}
```

**错误响应** (400):
```json
{
  "error": "不能删除当前登录的用户"
}
```

---

## 课程接口

### 获取课程列表

**接口**: `GET /courses/`

**描述**: 获取所有课程列表

**查询参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| page | integer | 否 | 页码，默认1 |
| per_page | integer | 否 | 每页数量，默认10 |
| category | string | 否 | 分类筛选 |
| difficulty_level | integer | 否 | 难度等级筛选（1-3）|

**请求示例**:
```
GET /api/courses/?page=1&per_page=10&category=机器学习
```

**成功响应** (200):
```json
{
  "courses": [
    {
      "id": 1,
      "title": "机器学习基础",
      "description": "介绍机器学习的基本概念和算法",
      "category": "机器学习",
      "difficulty_level": 1,
      "duration": 120,
      "image_url": "https://example.com/course1.jpg",
      "is_published": true,
      "created_at": "2026-03-28T16:22:44"
    }
  ],
  "total": 3,
  "pages": 1,
  "current_page": 1
}
```

---

### 获取课程详情

**接口**: `GET /courses/{course_id}`

**描述**: 获取单个课程的详细信息

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| course_id | integer | 课程ID |

**成功响应** (200):
```json
{
  "id": 1,
  "title": "机器学习基础",
  "description": "详细介绍机器学习的基本概念和算法...",
  "category": "机器学习",
  "difficulty_level": 1,
  "duration": 120,
  "image_url": "https://example.com/course1.jpg",
  "is_published": true,
  "created_at": "2026-03-28T16:22:44",
  "updated_at": "2026-03-29T10:00:00"
}
```

**错误响应** (404):
```json
{
  "error": "课程不存在"
}
```

---

### 创建课程（管理员/教师）

**接口**: `POST /admin/courses`

**描述**: 创建新课程

**认证**: 需要 JWT Token + 教师/管理员权限

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| title | string | 是 | 课程标题 |
| description | string | 是 | 课程描述 |
| category | string | 是 | 课程分类 |
| difficulty_level | integer | 否 | 难度等级（1-3），默认1 |
| duration_minutes | integer | 否 | 课程时长（分钟）|
| image_url | string | 否 | 课程封面图URL |
| is_published | boolean | 否 | 是否发布，默认true |

**请求示例**:
```json
{
  "title": "深度学习入门",
  "description": "介绍深度学习的基本原理和应用",
  "category": "深度学习",
  "difficulty_level": 2,
  "duration_minutes": 180,
  "is_published": true
}
```

**成功响应** (201):
```json
{
  "message": "课程创建成功",
  "course": {
    "id": 4,
    "title": "深度学习入门",
    "description": "介绍深度学习的基本原理和应用",
    "category": "深度学习",
    "difficulty_level": 2,
    "duration": 180,
    "is_published": true
  }
}
```

---

### 更新课程（管理员/教师）

**接口**: `PUT /admin/courses/{course_id}`

**描述**: 更新课程信息

**认证**: 需要 JWT Token + 教师/管理员权限

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| course_id | integer | 课程ID |

**请求参数**: 同创建课程

**成功响应** (200):
```json
{
  "message": "课程更新成功",
  "course": {
    "id": 1,
    "title": "更新的标题",
    "description": "更新的描述",
    "category": "机器学习",
    "difficulty_level": 1
  }
}
```

---

### 删除课程（管理员/教师）

**接口**: `DELETE /admin/courses/{course_id}`

**描述**: 删除课程

**认证**: 需要 JWT Token + 教师/管理员权限

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| course_id | integer | 课程ID |

**成功响应** (200):
```json
{
  "message": "课程删除成功"
}
```

---

## AI术语接口

### 获取术语列表

**接口**: `GET /ai-terms/`

**描述**: 获取AI术语列表

**查询参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| page | integer | 否 | 页码，默认1 |
| per_page | integer | 否 | 每页数量，默认10 |
| category | string | 否 | 分类筛选 |
| difficulty_level | integer | 否 | 难度等级筛选 |
| search | string | 否 | 搜索关键词 |

**请求示例**:
```
GET /api/ai-terms/?search=神经网络&category=深度学习
```

**成功响应** (200):
```json
{
  "terms": [
    {
      "id": 1,
      "term": "神经网络",
      "definition": "模拟生物神经网络的计算模型...",
      "category": "深度学习",
      "difficulty_level": 2,
      "example": "例如卷积神经网络(CNN)...",
      "created_at": "2026-03-28T16:22:44"
    }
  ],
  "total": 6,
  "pages": 1,
  "current_page": 1
}
```

---

### 获取术语详情

**接口**: `GET /ai-terms/{term_id}`

**描述**: 获取单个术语的详细信息

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| term_id | integer | 术语ID |

**成功响应** (200):
```json
{
  "id": 1,
  "term": "神经网络",
  "definition": "模拟生物神经网络的计算模型...",
  "detailed_explanation": "神经网络由大量的节点（神经元）和它们之间的连接组成...",
  "category": "深度学习",
  "difficulty_level": 2,
  "example": "例如卷积神经网络(CNN)用于图像识别...",
  "related_terms": "深度学习、卷积神经网络、反向传播",
  "created_at": "2026-03-28T16:22:44"
}
```

---

### 创建术语（管理员）

**接口**: `POST /admin/terms`

**描述**: 创建新术语

**认证**: 需要 JWT Token + 管理员权限

**请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| term | string | 是 | 术语名称 |
| definition | string | 是 | 术语定义 |
| category | string | 是 | 分类 |
| difficulty_level | integer | 否 | 难度等级，默认1 |
| example | string | 否 | 示例说明 |

**成功响应** (201):
```json
{
  "message": "术语创建成功",
  "term": {
    "id": 7,
    "term": "新术语",
    "definition": "术语定义",
    "category": "基础概念",
    "difficulty_level": 1
  }
}
```

---

### 更新术语（管理员）

**接口**: `PUT /admin/terms/{term_id}`

**描述**: 更新术语信息

**认证**: 需要 JWT Token + 管理员权限

**路径参数**:

| 参数名 | 类型 | 说明 |
|--------|------|------|
| term_id | integer | 术语ID |

**成功响应** (200):
```json
{
  "message": "术语更新成功",
  "term": {
    "id": 1,
    "term": "更新的术语",
    "definition": "更新的定义"
  }
}
```

---

### 删除术语（管理员）

**接口**: `DELETE /admin/terms/{term_id}`

**描述**: 删除术语

**认证**: 需要 JWT Token + 管理员权限

**成功响应** (200):
```json
{
  "message": "术语删除成功"
}
```

---

## 后台管理接口

### 获取系统统计

**接口**: `GET /admin/stats`

**描述**: 获取系统统计数据

**认证**: 需要 JWT Token + 管理员权限

**成功响应** (200):
```json
{
  "users": 10,
  "courses": 5,
  "terms": 20,
  "learning_records": 100
}
```

---

## 错误码说明

### HTTP状态码

| 状态码 | 含义 | 说明 |
|--------|------|------|
| 200 | OK | 请求成功 |
| 201 | Created | 创建成功 |
| 400 | Bad Request | 请求参数错误 |
| 401 | Unauthorized | 未认证或Token过期 |
| 403 | Forbidden | 无权限访问 |
| 404 | Not Found | 资源不存在 |
| 405 | Method Not Allowed | 请求方法不允许 |
| 500 | Internal Server Error | 服务器内部错误 |

### 业务错误码

| 错误信息 | 说明 | 解决方案 |
|----------|------|----------|
| 用户名已存在 | 注册时用户名重复 | 更换用户名 |
| 邮箱已被注册 | 注册时邮箱重复 | 更换邮箱或使用登录 |
| 用户名或密码错误 | 登录凭证错误 | 检查用户名密码 |
| 原密码错误 | 修改密码时原密码不对 | 输入正确的原密码 |
| 需要管理员权限 | 非管理员访问管理接口 | 使用管理员账号登录 |
| 不能删除当前登录的用户 | 尝试删除自己 | 不要删除自己的账号 |

---

## 🔐 认证说明

### 获取 Token

登录成功后，响应中包含 `access_token`：

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": { ... }
}
```

### 使用 Token

在需要认证的接口请求头中添加：

```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Token 过期

Token 默认有效期为1小时。过期后需要重新登录获取新 Token。

---

## 📊 分页说明

列表接口都支持分页，返回格式统一为：

```json
{
  "data": [...],        // 数据列表
  "total": 100,         // 总数量
  "pages": 10,          // 总页数
  "current_page": 1     // 当前页码
}
```

**分页参数**：
- `page`: 页码，从1开始
- `per_page`: 每页数量，默认10，最大100

---

## 🧪 测试示例

### 使用 curl 测试

```bash
# 登录
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'

# 获取用户资料（替换 <token>）
curl -X GET http://localhost:5000/api/auth/profile \
  -H "Authorization: Bearer <token>"

# 获取课程列表
curl -X GET http://localhost:5000/api/courses/
```

### 使用 Python requests

```python
import requests

# 登录
res = requests.post('http://localhost:5000/api/auth/login', json={
    'username': 'admin',
    'password': 'admin123'
})
token = res.json()['access_token']

# 使用 token 访问受保护接口
headers = {'Authorization': f'Bearer {token}'}
profile = requests.get('http://localhost:5000/api/auth/profile', headers=headers)
print(profile.json())
```

---

**文档版本**: 1.0  
**最后更新**: 2026-03-29
