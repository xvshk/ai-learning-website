# AI学习网站

[!\[Python\](https://img.shields.io/badge/Python-3.12+-blue.svg null)](https://www.python.org/)
[!\[Flask\](https://img.shields.io/badge/Flask-3.0.3-green.svg null)](https://flask.palletsprojects.com/)
[!\[Vue.js\](https://img.shields.io/badge/Vue.js-3.5.12-brightgreen.svg null)](https://vuejs.org/)
[!\[License\](https://img.shields.io/badge/License-MIT-yellow.svg null)](LICENSE)

一个基于 **Flask + Vue3** 的全栈AI学习平台，帮助用户学习人工智能核心概念和术语。

[English](README_EN.md) | 简体中文

## 🎯 项目简介

本项目是一个面向AI初学者的学习平台，包含：

- **AI术语库**：涵盖机器学习、深度学习、大模型等领域的核心概念
- **课程系统**：提供结构化的AI学习课程
- **用户系统**：支持注册、登录、个人中心管理
- **后台管理**：管理员可进行用户、课程、术语的管理
- **成就系统**：激励用户持续学习的积分和等级机制

## 🏗️ 项目结构

```
ai-learning-website/
├── backend/                    # Flask后端
│   ├── app/
│   │   ├── __init__.py        # Flask应用初始化（应用工厂模式）
│   │   ├── models/            # 数据模型
│   │   │   ├── ai_term.py     # AI术语和课程模型
│   │   │   └── user.py        # 用户模型（含密码加密、积分等级）
│   │   └── routes/            # API路由（蓝图）
│   │       ├── admin.py       # 后台管理API（用户/课程/术语CRUD）
│   │       ├── ai_terms.py    # AI术语API（列表/详情/搜索）
│   │       ├── auth.py        # 认证API（注册/登录/资料/统计）
│   │       └── courses.py     # 课程API（列表/详情）
│   ├── config.py              # 配置文件（多环境支持）
│   ├── init_database.py       # 数据库初始化脚本
│   ├── requirements.txt       # Python依赖包
│   └── run.py                 # 应用启动入口
│
├── frontend/                   # Vue3前端
│   └── src/
│       ├── api/               # API接口封装
│       │   ├── admin.js       # 后台管理API
│       │   ├── aiTerms.js     # AI术语API
│       │   ├── auth.js        # 认证API
│       │   ├── courses.js     # 课程API
│       │   └── index.js       # Axios配置（拦截器）
│       ├── router/            # Vue Router路由
│       │   └── index.js       # 路由配置（含权限守卫）
│       ├── views/             # 页面组件
│       │   ├── Admin.vue      # 后台管理（统计/用户管理）
│       │   ├── AITerms.vue    # AI术语列表（搜索/筛选）
│       │   ├── AITermDetail.vue # 术语详情
│       │   ├── CourseManagement.vue # 课程管理（教师/管理员）
│       │   ├── Courses.vue    # 课程列表
│       │   ├── Home.vue       # 首页
│       │   ├── Login.vue      # 登录页
│       │   ├── MyCourses.vue  # 我的课程
│       │   ├── NotFound.vue   # 404页面
│       │   ├── Profile.vue    # 个人中心（资料/统计/成就）
│       │   └── Register.vue   # 注册页
│       ├── App.vue            # 根组件（导航栏/登录状态）
│       └── main.js            # 入口文件
│
└── venv/                       # Python虚拟环境
```

## 🛠️ 技术栈

### 后端技术

| 技术                         | 版本    | 用途            |
| -------------------------- | ----- | ------------- |
| **Python**                 | 3.12+ | 编程语言          |
| **Flask**                  | 3.0.3 | Web框架         |
| **Flask-SQLAlchemy**       | 3.1.1 | ORM数据库操作      |
| **Flask-JWT-Extended**     | 4.6.0 | JWT身份认证       |
| **Flask-CORS**             | 5.0.0 | 跨域处理          |
| **Flask-Migrate**          | 4.0.7 | 数据库迁移         |
| **MySQL**                  | 8.0+  | 数据库           |
| **mysql-connector-python** | 9.1.0 | MySQL驱动       |
| **Werkzeug**               | 3.1.3 | WSGI工具库（密码加密） |

### 前端技术

| 技术               | 版本     | 用途     |
| ---------------- | ------ | ------ |
| **Vue.js**       | 3.5.12 | 前端框架   |
| **Vue Router**   | 4.4.5  | 路由管理   |
| **Element Plus** | 2.9.0  | UI组件库  |
| **Axios**        | 1.7.8  | HTTP请求 |
| **Vite**         | 6.0.1  | 构建工具   |

## 🚀 快速开始

### 环境要求

- Python 3.12+
- Node.js 18+
- MySQL 8.0+

### 1. 克隆项目

```bash
git clone <项目地址>
cd ai-learning-website
```

### 2. 后端配置

#### 创建虚拟环境

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

#### 安装依赖

```bash
pip install -r requirements.txt
```

#### 配置数据库

1. 创建MySQL数据库：

```sql
CREATE DATABASE ai_learning_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

1. 复制环境变量模板：

```bash
cp .env.example .env
```

1. 编辑 `.env` 文件，配置数据库连接：

```env
DATABASE_URL=mysql+mysqlconnector://用户名:密码@localhost:3306/ai_learning_db
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret-key
```

#### 初始化数据库

```bash
python init_database.py
```

#### 启动后端服务

```bash
python run.py
```

后端服务将在 <http://localhost:5000> 运行

### 3. 前端配置

```bash
cd frontend
npm install
npm run dev
```

前端服务将在 <http://localhost:3001> 运行

### 4. 访问应用

打开浏览器访问 <http://localhost:3001>

默认管理员账号：

- 用户名：`admin`
- 密码：`admin123`

## 📖 使用说明

### 1. 注册与登录

1. 打开首页，点击右上角"注册"按钮
2. 填写用户名、邮箱、密码完成注册
3. 使用注册的账号登录
4. 登录后右上角显示用户名和角色

### 2. 浏览AI术语

1. 点击导航栏"AI术语"进入术语列表
2. 使用搜索框搜索特定术语
3. 点击分类标签筛选术语
4. 点击术语卡片查看详情

### 3. 学习课程

1. 点击导航栏"课程"查看所有课程
2. 点击课程卡片进入课程详情
3. （教师/管理员）可在"课程管理"中创建和编辑课程

### 4. 个人中心

1. 点击右上角用户名，选择"个人中心"
2. 查看和编辑个人资料
3. 查看学习统计和成就
4. 修改密码

### 5. 后台管理（仅管理员）

1. 管理员账号登录后，导航栏显示"后台管理"
2. 查看系统统计数据
3. 管理用户（新增、编辑、删除、筛选）
4. 管理系统内容

***

## 🔧 软件基本原理

### 前后端分离架构

```
┌─────────────┐      HTTP/REST API      ┌─────────────┐
│   前端      │  <------------------>   │   后端      │
│  (Vue3)     │    JSON数据交互          │  (Flask)    │
└─────────────┘                         └─────────────┘
     │                                        │
     │  页面路由                              │  API路由
     │  组件渲染                              │  业务逻辑
     │  状态管理                              │  数据库操作
     │                                        │
┌─────────────┐                         ┌─────────────┐
│  Vue Router │                         │  Flask蓝图  │
│  Element UI │                         │  SQLAlchemy │
│  Axios      │                         │  JWT        │
└─────────────┘                         └─────────────┘
```

### 认证流程（JWT）

```
1. 用户登录
   前端: 提交用户名+密码
          ↓
   后端: 验证身份 → 生成JWT Token → 返回给前端
          ↓
   前端: 保存Token到localStorage

2. 访问受保护资源
   前端: 请求API时在Header中携带 Token
          Authorization: Bearer <token>
          ↓
   后端: 验证Token有效性 → 解析用户ID → 执行操作
          ↓
   前端: 接收响应数据

3. Token过期处理
   后端: 返回401状态码
          ↓
   前端: 拦截器捕获 → 提示重新登录 → 跳转登录页
```

### 数据库关系

```
users (用户表)
├── id: 主键
├── username: 用户名
├── email: 邮箱
├── password_hash: 密码哈希
├── role: 角色 (student/teacher/admin)
├── level: 等级
├── points: 积分
└── created_at: 创建时间

ai_terms (AI术语表)
├── id: 主键
├── term: 术语名称
├── definition: 定义
├── category: 分类
├── difficulty_level: 难度等级
└── ...

ai_courses (课程表)
├── id: 主键
├── title: 课程标题
├── description: 描述
├── category: 分类
├── difficulty_level: 难度
└── ...
```

### 权限控制流程

```
用户访问页面
    ↓
路由守卫检查
    ↓
是否需要登录? ──否──> 允许访问
    ↓ 是
是否有Token? ──否──> 跳转登录页
    ↓ 是
是否需要特定角色? ──否──> 允许访问
    ↓ 是
用户角色是否符合? ──否──> 跳转403页面
    ↓ 是
允许访问
```

***

## ❓ 常见问题

### Q1: 后端启动报错 "ModuleNotFoundError"

**原因**：Python依赖包未安装或虚拟环境未激活

**解决**：

```bash
cd backend
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

### Q2: 数据库连接失败

**原因**：MySQL服务未启动或配置错误

**解决**：

1. 检查MySQL服务是否运行
2. 检查 `.env` 文件中的数据库连接字符串
3. 确认数据库 `ai_learning_db` 已创建
4. 确认用户名密码正确

### Q3: 前端无法连接后端API

**原因**：跨域问题或后端服务未启动

**解决**：

1. 确认后端服务已启动（`python run.py`）
2. 检查后端CORS配置（`app/__init__.py`）
3. 检查前端API基础URL（`src/api/index.js`）

### Q4: 登录后页面不跳转

**原因**：Token未正确存储或路由守卫问题

**解决**：

1. 检查浏览器localStorage是否有token
2. 检查浏览器控制台是否有错误信息
3. 清除浏览器缓存后重试

### Q5: 修改代码后没有热更新

**原因**：Vite热更新失效或端口被占用

**解决**：

```bash
# 前端
Ctrl+C 停止服务
npm run dev

# 后端（Flask自带热重载）
# 修改代码后会自动重启
```

### Q6: 如何重置数据库

**解决**：

```bash
cd backend
python init_database.py
# 或手动删除表后重新运行
```

### Q7: 如何修改端口号

**解决**：

- 后端：修改 `run.py` 中的 `port` 参数，或设置环境变量 `FLASK_PORT`
- 前端：修改 `vite.config.js` 中的 `server.port`

### Q8: 生产环境如何部署

**建议**：

1. 后端：使用 Gunicorn + Nginx
2. 前端：使用 `npm run build` 构建静态文件，用Nginx托管
3. 数据库：使用生产级MySQL，配置备份策略
4. 详细部署文档待补充...

***

## 📚 各文件作用详解

### 后端文件

#### `app/__init__.py`

**作用**：Flask应用工厂，创建和配置应用实例
**关键功能**：

- 应用工厂模式 `create_app()`
- 注册扩展（数据库、JWT、CORS、迁移）
- 注册蓝图（路由）
- 全局错误处理器（400/404/500）
- JWT错误处理器

#### `app/models/user.py`

**作用**：用户数据模型
**关键功能**：

- 用户字段定义（用户名、邮箱、密码哈希、角色等）
- 密码加密 `set_password()` 使用 Werkzeug
- 密码验证 `check_password()`
- 数据序列化 `to_dict()`
- 积分和等级系统

#### `app/models/ai_term.py`

**作用**：AI术语和课程数据模型
**关键功能**：

- `AITerm`：AI术语（名称、定义、分类、难度等）
- `AICourse`：课程（标题、描述、分类、时长等）
- SQLAlchemy关系定义

#### `app/routes/auth.py`

**作用**：用户认证相关API
**接口列表**：

- `POST /api/auth/register` - 用户注册
- `POST /api/auth/login` - 用户登录
- `GET /api/auth/profile` - 获取用户资料
- `PUT /api/auth/profile` - 更新用户资料
- `POST /api/auth/change-password` - 修改密码
- `GET /api/auth/stats` - 获取学习统计和成就

#### `app/routes/courses.py`

**作用**：课程相关API
**接口列表**：

- `GET /api/courses/` - 获取课程列表（支持分页、筛选）
- `GET /api/courses/<id>` - 获取课程详情

#### `app/routes/ai_terms.py`

**作用**：AI术语相关API
**接口列表**：

- `GET /api/ai-terms/` - 获取术语列表（支持搜索、分类筛选）
- `GET /api/ai-terms/<id>` - 获取术语详情

#### `app/routes/admin.py`

**作用**：后台管理API（需要管理员权限）
**接口列表**：

- `GET /api/admin/stats` - 获取统计数据
- `GET/POST /api/admin/users` - 用户列表/创建用户
- `GET/PUT/DELETE /api/admin/users/<id>` - 用户详情/更新/删除
- `POST /api/admin/courses` - 创建课程
- `PUT/DELETE /api/admin/courses/<id>` - 更新/删除课程
- `POST /api/admin/terms` - 创建术语
- `PUT/DELETE /api/admin/terms/<id>` - 更新/删除术语

#### `config.py`

**作用**：应用配置
**配置类**：

- `Config`：基础配置
- `DevelopmentConfig`：开发环境
- `ProductionConfig`：生产环境
- `TestingConfig`：测试环境

### 前端文件

#### `src/api/index.js`

**作用**：Axios配置
**功能**：

- 创建axios实例
- 请求拦截器（添加token）
- 响应拦截器（错误处理）

#### `src/router/index.js`

**作用**：Vue Router配置
**功能**：

- 路由定义
- 路由守卫（登录验证、角色权限）
- 动态导入组件

#### `src/App.vue`

**作用**：根组件
**功能**：

- 导航栏（根据登录状态显示不同菜单）
- 用户下拉菜单（个人中心、退出登录）
- 登录状态管理

#### `src/views/Profile.vue`

**作用**：个人中心页面
**功能**：

- 显示用户基本信息
- 编辑个人资料（头像、姓名、简介）
- 修改密码
- 学习统计（已学术语、完成课程、学习时长、天数）
- 等级和积分系统
- 成就系统（4个成就，根据条件解锁）

#### `src/views/Admin.vue`

**作用**：后台管理页面
**功能**：

- 统计数据展示（用户数、课程数、术语数）
- 用户管理（列表、筛选、新增、编辑、删除）
- 系统设置

## 🔐 权限系统

### 角色定义

| 角色            | 权限                  |
| ------------- | ------------------- |
| `student`（学生） | 浏览课程、术语，学习课程，查看个人中心 |
| `teacher`（教师） | 学生权限 + 课程管理         |
| `admin`（管理员）  | 所有权限 + 后台管理         |

### 路由权限

```javascript
// 需要登录
meta: { requiresAuth: true }

// 需要特定角色
meta: { requiresAuth: true, roles: ['teacher', 'admin'] }
```

## 🎮 核心功能流程

### 用户注册/登录流程

1. 前端提交用户名、邮箱、密码
2. 后端验证数据，密码使用 Werkzeug 生成密码哈希
3. 后端生成 JWT token，返回给前端
4. 前端存储 token 到 localStorage
5. 后续请求在 Header 中携带 `Authorization: Bearer <token>`

### JWT认证流程

1. 用户登录获取 token
2. 前端请求时在 Header 中携带 token
3. 后端使用 `@jwt_required()` 装饰器验证 token
4. 通过 `get_jwt_identity()` 获取用户ID
5. 验证用户角色权限

### 成就系统逻辑

- **初学者**：注册即自动解锁
- **学习者**：注册天数 >= 7天
- **探索者**：已学术语 >= 10个（待实现）
- **课程达人**：完成课程 >= 1个（待实现）

## ⚠️ 项目不足与改进方向

### 当前不足

#### 1. 数据持久化

- **问题**：学习记录、课程进度等数据未持久化
- **影响**：刷新页面后学习进度丢失
- **改进**：创建 `learning_records` 表记录学习行为

#### 2. 文件上传

- **问题**：头像只能使用URL，不支持本地上传
- **影响**：用户体验不佳
- **改进**：集成 OSS 或本地文件存储

#### 3. 缓存机制

- **问题**：没有使用Redis等缓存
- **影响**：高并发时数据库压力大
- **改进**：添加Redis缓存热点数据

#### 4. 前端状态管理

- **问题**：使用 localStorage 存储用户信息，没有使用 Pinia/Vuex
- **影响**：状态管理混乱，跨组件通信困难
- **改进**：引入 Pinia 进行全局状态管理

#### 5. 表单验证

- **问题**：前端表单验证不够完善
- **影响**：用户体验和安全性
- **改进**：使用 VeeValidate 或自定义验证规则

#### 6. 响应式设计

- **问题**：部分页面移动端适配不完善
- **影响**：移动端用户体验差
- **改进**：完善移动端布局和交互

#### 7. 测试覆盖

- **问题**：缺少单元测试和集成测试
- **影响**：代码质量难以保证
- **改进**：添加 pytest 和 Vitest 测试

#### 8. 日志记录

- **问题**：没有统一的日志系统
- **影响**：问题排查困难
- **改进**：添加日志中间件，记录请求和错误

#### 9. API文档

- **问题**：没有自动生成API文档
- **影响**：前后端协作效率低
- **改进**：集成 Swagger/OpenAPI

#### 10. 部署配置

- **问题**：缺少生产环境部署配置
- **影响**：无法直接部署到服务器
- **改进**：添加 Docker 配置、Nginx 配置、Gunicorn 配置

### 建议学习顺序

对于初学者，建议按以下顺序学习本项目：

1. **基础篇**
   - 了解 Flask 基础（路由、请求、响应）
   - 了解 Vue3 基础（组件、模板、响应式）
   - 跑通项目，理解前后端如何交互
2. **进阶篇**
   - 学习 Flask-SQLAlchemy ORM操作
   - 学习 JWT 认证原理
   - 学习 Vue Router 路由守卫
   - 理解 Axios 拦截器
3. **实战篇**
   - 尝试添加新的API接口
   - 尝试添加新的页面组件
   - 尝试实现文件上传功能
   - 尝试添加Redis缓存
4. **部署篇**
   - 学习 Docker 容器化
   - 学习 Nginx 反向代理
   - 学习 Gunicorn WSGI服务器
   - 完成生产环境部署

## 📖 相关文档

- [项目介绍和部署指南](README.md) - 本文档
- [API接口文档](API.md) - 详细的API接口说明
- [贡献指南](CONTRIBUTING.md) - 如何参与项目贡献
- [Flask官方文档](https://flask.palletsprojects.com/)
- [Vue3官方文档](https://vuejs.org/)
- [Element Plus文档](https://element-plus.org/)
- [Flask-JWT-Extended文档](https://flask-jwt-extended.readthedocs.io/)

## 🤝 贡献指南

我们欢迎各种形式的贡献！请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解如何参与项目。

主要贡献方式：

- 🐛 提交 Bug 报告
- 💡 提出新功能建议
- 📝 改进文档
- 🔧 提交代码修复

## 📄 许可证

本项目基于 [MIT License](LICENSE) 开源协议。

## 🙏 致谢

感谢以下开源项目：

- [Flask](https://flask.palletsprojects.com/) - Web框架
- [Vue.js](https://vuejs.org/) - 前端框架
- [Element Plus](https://element-plus.org/) - UI组件库
- [SQLAlchemy](https://www.sqlalchemy.org/) - ORM工具

## 👨‍💻 作者

- **Your Name** - [GitHub](https://github.com/yourusername)

如有问题或建议，欢迎通过 [GitHub Issues](https://github.com/yourusername/ai-learning-website/issues) 联系我们。

***

**如果这个项目对您有帮助，请给个 ⭐ Star 支持一下！**

**Happy Learning! 🎉**
