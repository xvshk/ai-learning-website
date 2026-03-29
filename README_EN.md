# AI Learning Website

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.3-green.svg)](https://flask.palletsprojects.com/)
[![Vue.js](https://img.shields.io/badge/Vue.js-3.5.12-brightgreen.svg)](https://vuejs.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A full-stack AI learning platform based on **Flask + Vue3**, helping users learn core AI concepts and terminology.

[简体中文](README.md) | English

## 📸 Screenshots

> Project screenshots to be added

## 🎯 Project Introduction

This project is a learning platform for AI beginners, including:

- **AI Terminology Library**: Covering core concepts in machine learning, deep learning, large models, and other fields
- **Course System**: Providing structured AI learning courses
- **User System**: Supporting registration, login, and personal center management
- **Admin Dashboard**: Administrators can manage users, courses, and terminology
- **Achievement System**: Points and level mechanisms to motivate continuous learning

## 🏗️ Project Structure

```
ai-learning-website/
├── backend/                    # Flask Backend
│   ├── app/
│   │   ├── __init__.py        # Flask App Initialization (Factory Pattern)
│   │   ├── models/            # Data Models
│   │   │   ├── ai_term.py     # AI Term and Course Models
│   │   │   └── user.py        # User Model (Password Encryption, Points, Levels)
│   │   └── routes/            # API Routes (Blueprints)
│   │       ├── admin.py       # Admin API (User/Course/Term CRUD)
│   │       ├── ai_terms.py    # AI Term API (List/Detail/Search)
│   │       ├── auth.py        # Auth API (Register/Login/Profile/Stats)
│   │       └── courses.py     # Course API (List/Detail)
│   ├── config.py              # Configuration File (Multi-environment Support)
│   ├── init_database.py       # Database Initialization Script
│   ├── requirements.txt       # Python Dependencies
│   └── run.py                 # Application Entry Point
│
├── frontend/                   # Vue3 Frontend
│   └── src/
│       ├── api/               # API Interface Encapsulation
│       │   ├── admin.js       # Admin API
│       │   ├── aiTerms.js     # AI Term API
│       │   ├── auth.js        # Auth API
│       │   ├── courses.js     # Course API
│       │   └── index.js       # Axios Configuration (Interceptors)
│       ├── router/            # Vue Router
│       │   └── index.js       # Route Configuration (with Guards)
│       ├── views/             # Page Components
│       │   ├── Admin.vue      # Admin Dashboard (Stats/User Management)
│       │   ├── AITerms.vue    # AI Term List (Search/Filter)
│       │   ├── AITermDetail.vue # Term Detail
│       │   ├── CourseManagement.vue # Course Management (Teacher/Admin)
│       │   ├── Courses.vue    # Course List
│       │   ├── Home.vue       # Home Page
│       │   ├── Login.vue      # Login Page
│       │   ├── MyCourses.vue  # My Courses
│       │   ├── NotFound.vue   # 404 Page
│       │   ├── Profile.vue    # Personal Center (Profile/Stats/Achievements)
│       │   └── Register.vue   # Register Page
│       ├── App.vue            # Root Component (Navbar/Login Status)
│       └── main.js            # Entry File
│
└── venv/                       # Python Virtual Environment
```

## 🛠️ Tech Stack

### Backend Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.12+ | Programming Language |
| **Flask** | 3.0.3 | Web Framework |
| **Flask-SQLAlchemy** | 3.1.1 | ORM Database Operations |
| **Flask-JWT-Extended** | 4.6.0 | JWT Authentication |
| **Flask-CORS** | 5.0.0 | Cross-origin Handling |
| **Flask-Migrate** | 4.0.7 | Database Migration |
| **MySQL** | 8.0+ | Database |
| **mysql-connector-python** | 9.1.0 | MySQL Driver |
| **Werkzeug** | 3.1.3 | WSGI Utilities (Password Hashing) |

### Frontend Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| **Vue.js** | 3.5.12 | Frontend Framework |
| **Vue Router** | 4.4.5 | Route Management |
| **Element Plus** | 2.9.0 | UI Component Library |
| **Axios** | 1.7.8 | HTTP Requests |
| **Vite** | 6.0.1 | Build Tool |

## 🚀 Quick Start

### Requirements
- Python 3.12+
- Node.js 18+
- MySQL 8.0+

### 1. Clone Project
```bash
git clone https://github.com/xvshk/ai-learning-website.git
cd ai-learning-website
```

### 2. Backend Configuration

#### Create Virtual Environment
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

#### Install Dependencies
```bash
pip install -r requirements.txt
```

#### Configure Database
1. Create MySQL database:
```sql
CREATE DATABASE ai_learning_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. Copy environment variable template:
```bash
cp .env.example .env
```

3. Edit `.env` file, configure database connection:
```env
DATABASE_URL=mysql+mysqlconnector://username:password@localhost:3306/ai_learning_db
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret-key
```

#### Initialize Database
```bash
python init_database.py
```

#### Start Backend Service
```bash
python run.py
```
Backend service will run at http://localhost:5000

### 3. Frontend Configuration

```bash
cd frontend
npm install
npm run dev
```
Frontend service will run at http://localhost:3001

### 4. Access Application
Open browser and visit http://localhost:3001

Default admin account:
- Username: `admin`
- Password: `admin123`

## 📖 User Guide

### 1. Register and Login
1. Open homepage, click "Register" button in top right
2. Fill in username, email, password to complete registration
3. Login with registered account
4. After login, username and role displayed in top right

### 2. Browse AI Terms
1. Click "AI Terms" in navbar to enter term list
2. Use search box to search specific terms
3. Click category tags to filter terms
4. Click term card to view details

### 3. Learn Courses
1. Click "Courses" in navbar to view all courses
2. Click course card to enter course details
3. (Teacher/Admin) Can create and edit courses in "Course Management"

### 4. Personal Center
1. Click username in top right, select "Personal Center"
2. View and edit personal profile
3. View learning statistics and achievements
4. Change password

### 5. Admin Dashboard (Admin Only)
1. After admin login, "Admin Dashboard" shown in navbar
2. View system statistics
3. Manage users (add, edit, delete, filter)
4. Manage system content

---

## 🔧 Basic Principles

### Frontend-Backend Separation Architecture
```
┌─────────────┐      HTTP/REST API      ┌─────────────┐
│  Frontend   │  <------------------>   │  Backend    │
│  (Vue3)     │    JSON Data Exchange   │  (Flask)    │
└─────────────┘                         └─────────────┘
     │                                        │
     │  Page Routing                          │  API Routes
     │  Component Rendering                   │  Business Logic
     │  State Management                      │  Database Operations
     │                                        │
┌─────────────┐                         ┌─────────────┐
│ Vue Router  │                         │ Flask Blueprints  │
│ Element UI  │                         │ SQLAlchemy  │
│ Axios       │                         │ JWT         │
└─────────────┘                         └─────────────┘
```

### Authentication Flow (JWT)
```
1. User Login
   Frontend: Submit username + password
          ↓
   Backend: Verify identity → Generate JWT Token → Return to Frontend
          ↓
   Frontend: Save Token to localStorage

2. Access Protected Resources
   Frontend: Include Token in Header when requesting API
          Authorization: Bearer <token>
          ↓
   Backend: Verify Token validity → Parse User ID → Execute Operation
          ↓
   Frontend: Receive response data

3. Token Expiration Handling
   Backend: Return 401 status code
          ↓
   Frontend: Interceptor catches → Prompt to re-login → Redirect to login page
```

### Database Relations
```
users (User Table)
├── id: Primary Key
├── username: Username
├── email: Email
├── password_hash: Password Hash
├── role: Role (student/teacher/admin)
├── level: Level
├── points: Points
└── created_at: Creation Time

ai_terms (AI Terms Table)
├── id: Primary Key
├── term: Term Name
├── definition: Definition
├── category: Category
├── difficulty_level: Difficulty Level
└── ...

ai_courses (Courses Table)
├── id: Primary Key
├── title: Course Title
├── description: Description
├── category: Category
├── difficulty_level: Difficulty
└── ...
```

### Permission Control Flow
```
User Accesses Page
    ↓
Route Guard Checks
    ↓
Login Required? ──No──> Allow Access
    ↓ Yes
Has Token? ──No──> Redirect to Login
    ↓ Yes
Specific Role Required? ──No──> Allow Access
    ↓ Yes
User Role Matches? ──No──> Redirect to 403
    ↓ Yes
Allow Access
```

---

## ❓ FAQ

### Q1: Backend startup error "ModuleNotFoundError"
**Reason**: Python dependencies not installed or virtual environment not activated

**Solution**:
```bash
cd backend
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

### Q2: Database connection failed
**Reason**: MySQL service not started or configuration error

**Solution**:
1. Check if MySQL service is running
2. Check database connection string in `.env` file
3. Confirm database `ai_learning_db` is created
4. Confirm username and password are correct

### Q3: Frontend cannot connect to backend API
**Reason**: CORS issue or backend service not started

**Solution**:
1. Confirm backend service is started (`python run.py`)
2. Check backend CORS configuration (`app/__init__.py`)
3. Check frontend API base URL (`src/api/index.js`)

### Q4: Page doesn't redirect after login
**Reason**: Token not properly stored or route guard issue

**Solution**:
1. Check browser localStorage for token
2. Check browser console for error messages
3. Clear browser cache and retry

### Q5: No hot reload after code changes
**Reason**: Vite hot reload failed or port occupied

**Solution**:
```bash
# Frontend
Ctrl+C to stop service
npm run dev

# Backend (Flask has built-in hot reload)
# Automatically restarts after code changes
```

### Q6: How to reset database
**Solution**:
```bash
cd backend
python init_database.py
# Or manually delete tables and re-run
```

### Q7: How to change port
**Solution**:
- Backend: Modify `port` parameter in `run.py`, or set environment variable `FLASK_PORT`
- Frontend: Modify `server.port` in `vite.config.js`

### Q8: How to deploy to production
**Suggestion**:
1. Backend: Use Gunicorn + Nginx
2. Frontend: Use `npm run build` to build static files, host with Nginx
3. Database: Use production-grade MySQL, configure backup strategy
4. Detailed deployment documentation to be added...

---

## 📚 File Structure Details

### Backend Files

#### `app/__init__.py`
**Purpose**: Flask application factory, creates and configures app instance
**Key Features**:
- Application factory pattern `create_app()`
- Register extensions (database, JWT, CORS, migration)
- Register blueprints (routes)
- Global error handlers (400/404/500)
- JWT error handlers

#### `app/models/user.py`
**Purpose**: User data model
**Key Features**:
- User field definitions (username, email, password hash, role, etc.)
- Password encryption `set_password()` using Werkzeug
- Password verification `check_password()`
- Data serialization `to_dict()`
- Points and level system

#### `app/models/ai_term.py`
**Purpose**: AI term and course data models
**Key Features**:
- `AITerm`: AI terms (name, definition, category, difficulty, etc.)
- `AICourse`: Courses (title, description, category, duration, etc.)
- SQLAlchemy relationship definitions

#### `app/routes/auth.py`
**Purpose**: User authentication related APIs
**API List**:
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `GET /api/auth/profile` - Get user profile
- `PUT /api/auth/profile` - Update user profile
- `POST /api/auth/change-password` - Change password
- `GET /api/auth/stats` - Get learning statistics and achievements

#### `app/routes/courses.py`
**Purpose**: Course related APIs
**API List**:
- `GET /api/courses/` - Get course list (supports pagination, filtering)
- `GET /api/courses/<id>` - Get course details

#### `app/routes/ai_terms.py`
**Purpose**: AI term related APIs
**API List**:
- `GET /api/ai-terms/` - Get term list (supports search, category filtering)
- `GET /api/ai-terms/<id>` - Get term details

#### `app/routes/admin.py`
**Purpose**: Admin dashboard APIs (requires admin permission)
**API List**:
- `GET /api/admin/stats` - Get statistics
- `GET/POST /api/admin/users` - User list/create user
- `GET/PUT/DELETE /api/admin/users/<id>` - User detail/update/delete
- `POST /api/admin/courses` - Create course
- `PUT/DELETE /api/admin/courses/<id>` - Update/delete course
- `POST /api/admin/terms` - Create term
- `PUT/DELETE /api/admin/terms/<id>` - Update/delete term

#### `config.py`
**Purpose**: Application configuration
**Config Classes**:
- `Config`: Base configuration
- `DevelopmentConfig`: Development environment
- `ProductionConfig`: Production environment
- `TestingConfig`: Testing environment

### Frontend Files

#### `src/api/index.js`
**Purpose**: Axios configuration
**Features**:
- Create axios instance
- Request interceptor (add token)
- Response interceptor (error handling)

#### `src/router/index.js`
**Purpose**: Vue Router configuration
**Features**:
- Route definitions
- Route guards (login verification, role permissions)
- Dynamic component imports

#### `src/App.vue`
**Purpose**: Root component
**Features**:
- Navbar (display different menus based on login status)
- User dropdown menu (personal center, logout)
- Login status management

#### `src/views/Profile.vue`
**Purpose**: Personal center page
**Features**:
- Display user basic information
- Edit personal profile (avatar, name, bio)
- Change password
- Learning statistics (terms learned, courses completed, study time, days)
- Level and points system
- Achievement system (4 achievements, unlock based on conditions)

#### `src/views/Admin.vue`
**Purpose**: Admin dashboard page
**Features**:
- Statistics display (user count, course count, term count)
- User management (list, filter, add, edit, delete)
- System settings

---

## 🔐 Permission System

### Role Definitions
| Role | Permissions |
|------|-------------|
| `student` | Browse courses, terms, learn courses, view personal center |
| `teacher` | Student permissions + Course management |
| `admin` | All permissions + Admin dashboard |

### Route Permissions
```javascript
// Login required
meta: { requiresAuth: true }

// Specific role required
meta: { requiresAuth: true, roles: ['teacher', 'admin'] }
```

---

## ⚠️ Current Limitations and Improvement Directions

### Current Limitations

#### 1. Data Persistence
- **Issue**: Learning records, course progress not persisted
- **Impact**: Learning progress lost after page refresh
- **Improvement**: Create `learning_records` table to record learning activities

#### 2. File Upload
- **Issue**: Avatar can only use URL, local upload not supported
- **Impact**: Poor user experience
- **Improvement**: Integrate OSS or local file storage

#### 3. Caching Mechanism
- **Issue**: No Redis or other caching used
- **Impact**: High database pressure under high concurrency
- **Improvement**: Add Redis caching for hot data

#### 4. Frontend State Management
- **Issue**: Uses localStorage for user info, no Pinia/Vuex
- **Impact**: Chaotic state management, difficult cross-component communication
- **Improvement**: Introduce Pinia for global state management

#### 5. Form Validation
- **Issue**: Frontend form validation not comprehensive
- **Impact**: User experience and security
- **Improvement**: Use VeeValidate or custom validation rules

#### 6. Responsive Design
- **Issue**: Some pages not fully adapted for mobile
- **Impact**: Poor mobile user experience
- **Improvement**: Improve mobile layout and interactions

#### 7. Test Coverage
- **Issue**: Lack of unit and integration tests
- **Impact**: Code quality hard to guarantee
- **Improvement**: Add pytest and Vitest tests

#### 8. Logging
- **Issue**: No unified logging system
- **Impact**: Problem troubleshooting difficult
- **Improvement**: Add logging middleware, record requests and errors

#### 9. API Documentation
- **Issue**: No auto-generated API documentation
- **Impact**: Low frontend-backend collaboration efficiency
- **Improvement**: Integrate Swagger/OpenAPI

#### 10. Deployment Configuration
- **Issue**: Lack of production environment deployment config
- **Impact**: Cannot directly deploy to server
- **Improvement**: Add Docker config, Nginx config, Gunicorn config

### Suggested Learning Order

For beginners, suggested learning order:

1. **Basics**
   - Learn Flask basics (routes, requests, responses)
   - Learn Vue3 basics (components, templates, reactivity)
   - Run the project, understand how frontend and backend interact

2. **Intermediate**
   - Learn Flask-SQLAlchemy ORM operations
   - Learn JWT authentication principles
   - Learn Vue Router route guards
   - Understand Axios interceptors

3. **Practical**
   - Try adding new API interfaces
   - Try adding new page components
   - Try implementing file upload feature
   - Try adding Redis caching

4. **Deployment**
   - Learn Docker containerization
   - Learn Nginx reverse proxy
   - Learn Gunicorn WSGI server
   - Complete production environment deployment

---

## 📖 Related Documentation

- [Project Introduction and Deployment Guide](README.md) - This document
- [API Interface Documentation](API.md) - Detailed API interface description
- [Contributing Guide](CONTRIBUTING.md) - How to contribute to the project
- [Flask Official Documentation](https://flask.palletsprojects.com/)
- [Vue3 Official Documentation](https://vuejs.org/)
- [Element Plus Documentation](https://element-plus.org/)
- [Flask-JWT-Extended Documentation](https://flask-jwt-extended.readthedocs.io/)

---

## 🤝 Contributing Guide

We welcome contributions of all forms! Please read [CONTRIBUTING.md](CONTRIBUTING.md) to learn how to participate.

Main contribution methods:
- 🐛 Submit Bug reports
- 💡 Suggest new features
- 📝 Improve documentation
- 🔧 Submit code fixes

---

## 📄 License

This project is licensed under [MIT License](LICENSE).

---

## 🙏 Acknowledgments

Thanks to the following open source projects:
- [Flask](https://flask.palletsprojects.com/) - Web Framework
- [Vue.js](https://vuejs.org/) - Frontend Framework
- [Element Plus](https://element-plus.org/) - UI Component Library
- [SQLAlchemy](https://www.sqlalchemy.org/) - ORM Tool

---

## 👨‍💻 Author

- **Xu Shengkai** - [GitHub](https://github.com/xvshk)

For questions or suggestions, please contact us through [GitHub Issues](https://github.com/xvshk/ai-learning-website/issues).

---

**If this project helps you, please give it a ⭐ Star!**

**Happy Learning! 🎉**
