<template>
  <div id="app">
    <el-container style="min-height: 100vh;">
      <el-header class="header">
        <div class="header-content">
          <div class="logo" @click="$router.push('/')">
            <el-icon :size="28" color="#fff">
              <Reading />
            </el-icon>
            <span>AI学习</span>
          </div>
          
          <el-menu
            class="nav-menu"
            mode="horizontal"
            :default-active="activeIndex"
            background-color="#409EFF"
            text-color="#fff"
            active-text-color="#ffd04b"
            router
          >
            <el-menu-item index="/">首页</el-menu-item>
            <el-menu-item index="/courses">课程</el-menu-item>
            <el-menu-item index="/ai-terms">AI术语</el-menu-item>
            <template v-if="isLoggedIn">
              <el-menu-item index="/my-courses" v-if="userInfo.role === 'student'">我的课程</el-menu-item>
              <el-menu-item index="/course-management" v-if="['teacher', 'admin'].includes(userInfo.role)">课程管理</el-menu-item>
              <el-menu-item index="/admin" v-if="userInfo.role === 'admin'">后台管理</el-menu-item>
            </template>
          </el-menu>
          
          <div class="user-section">
            <template v-if="isLoggedIn">
              <el-dropdown @command="handleCommand">
                <span class="user-info">
                  <el-avatar :size="32" :src="userInfo.avatar || defaultAvatar" />
                  <span class="username">{{ userInfo.username }}</span>
                  <el-tag v-if="userInfo.role" class="role-tag" :type="userInfo.role === 'admin' ? 'danger' : userInfo.role === 'teacher' ? 'warning' : 'success'">
                    {{ userInfo.role === 'admin' ? '管理员' : userInfo.role === 'teacher' ? '教师' : '学生' }}
                  </el-tag>
                  <el-icon><ArrowDown /></el-icon>
                </span>
                <template #dropdown>
                  <el-dropdown-menu>
                    <el-dropdown-item command="profile">个人中心</el-dropdown-item>
                    <el-dropdown-item divided command="logout">退出登录</el-dropdown-item>
                  </el-dropdown-menu>
                </template>
              </el-dropdown>
            </template>
            <template v-else>
              <el-button type="primary" plain @click="$router.push('/login')">登录</el-button>
              <el-button type="warning" @click="$router.push('/register')">注册</el-button>
            </template>
          </div>
        </div>
      </el-header>

      <el-main style="padding: 0;">
        <router-view />
      </el-main>

      <el-footer style="text-align: center; padding: 20px; background-color: #f5f5f5;">
        <p>© 2026 AI学习网站 - 掌握人工智能核心概念</p>
      </el-footer>
    </el-container>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Reading, ArrowDown } from '@element-plus/icons-vue'
import { authApi } from './api/auth'

const route = useRoute()
const router = useRouter()
const activeIndex = computed(() => route.path)

const defaultAvatar = 'https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png'
const isLoggedIn = ref(false)
const userInfo = ref({
  username: '',
  avatar: '',
  role: ''
})

const checkLoginStatus = () => {
  const token = localStorage.getItem('token')
  const savedUserInfo = localStorage.getItem('userInfo')
  
  isLoggedIn.value = !!token
  
  if (savedUserInfo) {
    try {
      userInfo.value = JSON.parse(savedUserInfo)
    } catch (e) {
      userInfo.value = { username: '', avatar: '', role: '' }
    }
  }
  
  if (token && !savedUserInfo) {
    fetchUserInfo()
  }
}

const fetchUserInfo = async () => {
  try {
    const res = await authApi.getProfile()
    userInfo.value = res
    localStorage.setItem('userInfo', JSON.stringify(res))
  } catch (error) {
    console.error('获取用户信息失败:', error)
    if (error.response?.status === 401 || error.response?.status === 422) {
      logout()
    }
  }
}

const handleCommand = (command) => {
  if (command === 'profile') {
    router.push('/profile')
  } else if (command === 'logout') {
    logout()
  }
}

const logout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('userInfo')
  isLoggedIn.value = false
  userInfo.value = { username: '', avatar: '', role: '' }
  ElMessage.success('已退出登录')
  router.push('/')
}

watch(() => route.path, () => {
  checkLoginStatus()
})

onMounted(() => {
  checkLoginStatus()
})
</script>

<style scoped>
.header {
  background-color: #409EFF;
  padding: 0;
  height: 60px;
}

.header-content {
  max-width: 1200px;
  margin: 0 auto;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
}

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
  font-size: 20px;
  font-weight: bold;
  color: white;
}

.nav-menu {
  flex: 1;
  margin: 0 40px;
  border-bottom: none;
}

.nav-menu :deep(.el-menu-item) {
  font-size: 16px;
}

.user-section {
  display: flex;
  align-items: center;
  gap: 10px;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  color: white;
  padding: 5px 10px;
  border-radius: 4px;
  transition: background-color 0.3s;
}

.user-info:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

.username {
  max-width: 100px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.role-tag {
  margin-left: 5px;
}
</style>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Helvetica Neue', Arial, sans-serif;
  background-color: #f8f9fa;
}

#app {
  min-height: 100vh;
}
</style>
