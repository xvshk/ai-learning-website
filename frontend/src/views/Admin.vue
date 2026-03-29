<template>
  <div class="admin-page">
    <div class="container">
      <h1 class="page-title">后台管理</h1>
      
      <!-- 统计卡片 -->
      <el-row :gutter="20" class="stats-row">
        <el-col :xs="24" :sm="12" :md="6">
          <el-card class="stat-card">
            <div class="stat-icon user-icon">
              <el-icon :size="40"><User /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.users }}</div>
              <div class="stat-label">总用户数</div>
            </div>
          </el-card>
        </el-col>
        <el-col :xs="24" :sm="12" :md="6">
          <el-card class="stat-card">
            <div class="stat-icon course-icon">
              <el-icon :size="40"><Reading /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.courses }}</div>
              <div class="stat-label">课程总数</div>
            </div>
          </el-card>
        </el-col>
        <el-col :xs="24" :sm="12" :md="6">
          <el-card class="stat-card">
            <div class="stat-icon term-icon">
              <el-icon :size="40"><Document /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.terms }}</div>
              <div class="stat-label">术语总数</div>
            </div>
          </el-card>
        </el-col>
        <el-col :xs="24" :sm="12" :md="6">
          <el-card class="stat-card">
            <div class="stat-icon study-icon">
              <el-icon :size="40"><TrendCharts /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.learningRecords }}</div>
              <div class="stat-label">学习记录</div>
            </div>
          </el-card>
        </el-col>
      </el-row>
      
      <!-- 用户管理 -->
      <el-card class="management-card">
        <template #header>
          <div class="card-header">
            <span>用户管理</span>
            <div>
              <el-button type="success" size="small" @click="showCreateUserDialog" style="margin-right: 10px;">
                <el-icon><Plus /></el-icon>新增用户
              </el-button>
              <el-button type="primary" size="small" @click="fetchUsers">
                <el-icon><Refresh /></el-icon>刷新
              </el-button>
            </div>
          </div>
        </template>
        
        <!-- 筛选 -->
        <div class="filter-bar">
          <el-select v-model="userFilter.role" placeholder="全部角色" clearable @change="fetchUsers" style="width: 150px;">
            <el-option label="学生" value="student" />
            <el-option label="教师" value="teacher" />
            <el-option label="管理员" value="admin" />
          </el-select>
        </div>
        
        <el-table :data="users" v-loading="loading" style="width: 100%" border>
          <el-table-column prop="id" label="ID" width="80" />
          <el-table-column prop="username" label="用户名" min-width="120" />
          <el-table-column prop="email" label="邮箱" min-width="180" />
          <el-table-column prop="full_name" label="姓名" min-width="120" />
          <el-table-column label="角色" width="100">
            <template #default="{ row }">
              <el-tag :type="getRoleType(row.role)" size="small">
                {{ getRoleLabel(row.role) }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="注册时间" width="180">
            <template #default="{ row }">
              {{ formatDate(row.created_at) }}
            </template>
          </el-table-column>
          <el-table-column label="操作" width="180" fixed="right">
            <template #default="{ row }">
              <el-button type="primary" size="small" @click="editUser(row)">编辑</el-button>
              <el-button type="danger" size="small" @click="deleteUser(row)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
        
        <!-- 分页 -->
        <div class="pagination-bar">
          <el-pagination
            v-model:current-page="pagination.page"
            v-model:page-size="pagination.per_page"
            :total="pagination.total"
            :page-sizes="[10, 20, 50]"
            layout="total, sizes, prev, pager, next"
            @size-change="fetchUsers"
            @current-change="fetchUsers"
          />
        </div>
      </el-card>
      
      <!-- 课程管理 -->
      <el-card class="management-card">
        <template #header>
          <div class="card-header">
            <span>课程管理</span>
            <el-button type="primary" size="small" @click="$router.push('/course-management')">
              进入课程管理
            </el-button>
          </div>
        </template>
        <p class="hint-text">点击上方按钮进入课程管理页面，可以进行课程的增删改查操作。</p>
      </el-card>
      
      <!-- 系统设置 -->
      <el-card class="management-card">
        <template #header>
          <div class="card-header">
            <span>系统设置</span>
          </div>
        </template>
        <el-form label-width="120px">
          <el-form-item label="网站名称">
            <el-input v-model="settings.siteName" placeholder="请输入网站名称" />
          </el-form-item>
          <el-form-item label="注册开放">
            <el-switch v-model="settings.allowRegister" />
          </el-form-item>
          <el-form-item label="维护模式">
            <el-switch v-model="settings.maintenanceMode" />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="saveSettings">保存设置</el-button>
          </el-form-item>
        </el-form>
      </el-card>
    </div>
    
    <!-- 创建/编辑用户对话框 -->
    <el-dialog
      v-model="userDialog.visible"
      :title="userDialog.isEdit ? '编辑用户' : '新增用户'"
      width="500px"
    >
      <el-form :model="userDialog.form" :rules="userDialog.rules" ref="userFormRef" label-width="80px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="userDialog.form.username" :disabled="userDialog.isEdit" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="userDialog.form.email" />
        </el-form-item>
        <el-form-item label="姓名" prop="full_name">
          <el-input v-model="userDialog.form.full_name" />
        </el-form-item>
        <el-form-item label="角色" prop="role">
          <el-select v-model="userDialog.form.role" style="width: 100%;">
            <el-option label="学生" value="student" />
            <el-option label="教师" value="teacher" />
            <el-option label="管理员" value="admin" />
          </el-select>
        </el-form-item>
        <el-form-item label="密码" prop="password" v-if="!userDialog.isEdit">
          <el-input v-model="userDialog.form.password" type="password" show-password />
        </el-form-item>
        <el-form-item label="新密码" prop="password" v-else>
          <el-input v-model="userDialog.form.password" type="password" show-password placeholder="不修改请留空" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="userDialog.visible = false">取消</el-button>
        <el-button type="primary" @click="saveUser" :loading="userDialog.loading">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { User, Reading, Document, TrendCharts, Plus, Refresh } from '@element-plus/icons-vue'
import { adminApi } from '../api/admin'

const loading = ref(false)
const users = ref([])
const userFormRef = ref(null)

// 统计数据
const stats = reactive({
  users: 0,
  courses: 0,
  terms: 0,
  learningRecords: 0
})

// 用户筛选
const userFilter = reactive({
  role: ''
})

// 分页
const pagination = reactive({
  page: 1,
  per_page: 10,
  total: 0,
  pages: 1
})

// 系统设置
const settings = reactive({
  siteName: 'AI学习网站',
  allowRegister: true,
  maintenanceMode: false
})

// 用户对话框
const userDialog = reactive({
  visible: false,
  isEdit: false,
  loading: false,
  form: {
    id: null,
    username: '',
    email: '',
    full_name: '',
    role: 'student',
    password: ''
  },
  rules: {
    username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
    email: [
      { required: true, message: '请输入邮箱', trigger: 'blur' },
      { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
    ],
    role: [{ required: true, message: '请选择角色', trigger: 'change' }],
    password: [{ required: true, message: '请输入密码', trigger: 'blur', validator: (rule, value, callback) => {
      if (!userDialog.isEdit && !value) {
        callback(new Error('请输入密码'))
      } else {
        callback()
      }
    }}]
  }
})

const getRoleType = (role) => {
  const map = {
    'student': 'info',
    'teacher': 'success',
    'admin': 'danger'
  }
  return map[role] || 'info'
}

const getRoleLabel = (role) => {
  const map = {
    'student': '学生',
    'teacher': '教师',
    'admin': '管理员'
  }
  return map[role] || role
}

const formatDate = (date) => {
  if (!date) return '-'
  return new Date(date).toLocaleString('zh-CN')
}

// 获取统计数据
const fetchStats = async () => {
  try {
    const res = await adminApi.getStats()
    Object.assign(stats, res)
  } catch (error) {
    console.error('获取统计数据失败:', error)
    ElMessage.error('获取统计数据失败')
  }
}

// 获取用户列表
const fetchUsers = async () => {
  try {
    loading.value = true
    const params = {
      page: pagination.page,
      per_page: pagination.per_page
    }
    if (userFilter.role) {
      params.role = userFilter.role
    }
    
    const res = await adminApi.getUsers(params)
    users.value = res.users
    pagination.total = res.total
    pagination.pages = res.pages
  } catch (error) {
    console.error('获取用户列表失败:', error)
    ElMessage.error('获取用户列表失败')
  } finally {
    loading.value = false
  }
}

// 显示创建用户对话框
const showCreateUserDialog = () => {
  userDialog.isEdit = false
  userDialog.form = {
    id: null,
    username: '',
    email: '',
    full_name: '',
    role: 'student',
    password: ''
  }
  userDialog.visible = true
}

// 编辑用户
const editUser = (user) => {
  userDialog.isEdit = true
  userDialog.form = {
    id: user.id,
    username: user.username,
    email: user.email,
    full_name: user.full_name || '',
    role: user.role,
    password: ''
  }
  userDialog.visible = true
}

// 保存用户
const saveUser = async () => {
  try {
    await userFormRef.value.validate()
    userDialog.loading = true
    
    if (userDialog.isEdit) {
      // 更新用户
      const data = {
        username: userDialog.form.username,
        email: userDialog.form.email,
        full_name: userDialog.form.full_name,
        role: userDialog.form.role
      }
      if (userDialog.form.password) {
        data.password = userDialog.form.password
      }
      await adminApi.updateUser(userDialog.form.id, data)
      ElMessage.success('用户更新成功')
    } else {
      // 创建用户
      await adminApi.createUser(userDialog.form)
      ElMessage.success('用户创建成功')
    }
    
    userDialog.visible = false
    fetchUsers()
    fetchStats()
  } catch (error) {
    console.error('保存用户失败:', error)
    ElMessage.error(error.response?.data?.error || '保存失败')
  } finally {
    userDialog.loading = false
  }
}

// 删除用户
const deleteUser = async (user) => {
  try {
    await ElMessageBox.confirm(`确定要删除用户 "${user.username}" 吗？此操作不可恢复！`, '警告', {
      type: 'warning',
      confirmButtonText: '确定删除',
      cancelButtonText: '取消'
    })
    
    await adminApi.deleteUser(user.id)
    ElMessage.success('删除成功')
    fetchUsers()
    fetchStats()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('删除用户失败:', error)
      ElMessage.error(error.response?.data?.error || '删除失败')
    }
  }
}

// 保存设置
const saveSettings = () => {
  // TODO: 调用保存设置API
  ElMessage.success('设置已保存')
}

onMounted(() => {
  fetchStats()
  fetchUsers()
})
</script>

<style scoped>
.admin-page {
  padding: 40px 0;
  background-color: #f5f7fa;
  min-height: calc(100vh - 60px);
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.page-title {
  font-size: 28px;
  font-weight: 600;
  color: #303133;
  margin-bottom: 30px;
}

.stats-row {
  margin-bottom: 30px;
}

.stat-card {
  display: flex;
  align-items: center;
  padding: 20px;
  margin-bottom: 20px;
}

.stat-icon {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 15px;
}

.user-icon {
  background-color: #ecf5ff;
  color: #409eff;
}

.course-icon {
  background-color: #f0f9eb;
  color: #67c23a;
}

.term-icon {
  background-color: #fdf6ec;
  color: #e6a23c;
}

.study-icon {
  background-color: #f4f4f5;
  color: #909399;
}

.stat-info {
  flex: 1;
}

.stat-number {
  font-size: 24px;
  font-weight: bold;
  color: #303133;
}

.stat-label {
  font-size: 14px;
  color: #909399;
  margin-top: 5px;
}

.management-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.filter-bar {
  margin-bottom: 20px;
}

.pagination-bar {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

.hint-text {
  color: #909399;
  font-size: 14px;
}
</style>
