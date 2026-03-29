<template>
  <div class="profile-page">
    <div class="container">
      <h1 class="page-title">个人中心</h1>
      
      <el-row :gutter="20">
        <!-- 左侧：用户基本信息 -->
        <el-col :xs="24" :md="8">
          <el-card class="profile-card">
            <div class="avatar-section">
              <el-avatar 
                :size="100" 
                :src="userForm.avatar || defaultAvatar"
                class="profile-avatar"
              />
              <h2 class="username">{{ userInfo.username }}</h2>
              <el-tag :type="getRoleType(userInfo.role)" size="large" class="role-tag">
                {{ getRoleLabel(userInfo.role) }}
              </el-tag>
            </div>
            
            <el-divider />
            
            <div class="info-section">
              <div class="info-item">
                <span class="label">邮箱：</span>
                <span class="value">{{ userInfo.email }}</span>
              </div>
              <div class="info-item">
                <span class="label">注册时间：</span>
                <span class="value">{{ formatDate(userInfo.created_at) }}</span>
              </div>
            </div>
            
            <el-divider />
            
            <div class="action-buttons">
              <el-button type="primary" @click="showEditDialog = true" style="width: 100%; margin-bottom: 10px;">
                <el-icon><Edit /></el-icon> 编辑资料
              </el-button>
              <el-button @click="showPasswordDialog = true" style="width: 100%;">
                <el-icon><Lock /></el-icon> 修改密码
              </el-button>
            </div>
          </el-card>
          
          <!-- 等级和积分卡片 -->
          <el-card class="level-card" style="margin-top: 20px;">
            <template #header>
              <div class="card-header">
                <span>等级与积分</span>
              </div>
            </template>
            <div class="level-info">
              <div class="level-badge">
                <el-icon :size="40" color="#f7ba2a"><Trophy /></el-icon>
                <span class="level-text">Lv.{{ userStats.level }}</span>
              </div>
              <div class="points-info">
                <div class="points">{{ userStats.points }} 积分</div>
                <el-progress 
                  :percentage="getLevelProgress()" 
                  :stroke-width="10"
                  :show-text="false"
                  status="warning"
                />
                <div class="next-level">距离下一级还需 {{ userStats.next_level_points - userStats.points }} 积分</div>
              </div>
            </div>
          </el-card>
        </el-col>
        
        <!-- 右侧：学习统计和成就 -->
        <el-col :xs="24" :md="16">
          <!-- 学习统计 -->
          <el-card class="stats-card">
            <template #header>
              <div class="card-header">
                <span>学习统计</span>
                <el-tag type="info">累计学习 {{ userStats.study_days }} 天</el-tag>
              </div>
            </template>
            <el-row :gutter="20">
              <el-col :xs="12" :sm="6">
                <div class="stat-item">
                  <div class="stat-icon terms-icon">
                    <el-icon :size="32"><Document /></el-icon>
                  </div>
                  <div class="stat-value">{{ userStats.terms_learned }}</div>
                  <div class="stat-label">已学术语</div>
                </div>
              </el-col>
              <el-col :xs="12" :sm="6">
                <div class="stat-item">
                  <div class="stat-icon courses-icon">
                    <el-icon :size="32"><Reading /></el-icon>
                  </div>
                  <div class="stat-value">{{ userStats.courses_completed }}</div>
                  <div class="stat-label">完成课程</div>
                </div>
              </el-col>
              <el-col :xs="12" :sm="6">
                <div class="stat-item">
                  <div class="stat-icon time-icon">
                    <el-icon :size="32"><Timer /></el-icon>
                  </div>
                  <div class="stat-value">{{ formatTime(userStats.total_study_time) }}</div>
                  <div class="stat-label">学习时长</div>
                </div>
              </el-col>
              <el-col :xs="12" :sm="6">
                <div class="stat-item">
                  <div class="stat-icon days-icon">
                    <el-icon :size="32"><Calendar /></el-icon>
                  </div>
                  <div class="stat-value">{{ userStats.study_days }}</div>
                  <div class="stat-label">学习天数</div>
                </div>
              </el-col>
            </el-row>
          </el-card>
          
          <!-- 成就系统 -->
          <el-card class="achievements-card" style="margin-top: 20px;">
            <template #header>
              <div class="card-header">
                <span>我的成就</span>
                <el-tag type="success">已解锁 {{ unlockedCount }}/{{ userStats.achievements?.length || 0 }}</el-tag>
              </div>
            </template>
            <div class="achievements-grid">
              <div 
                v-for="achievement in userStats.achievements" 
                :key="achievement.id"
                class="achievement-item"
                :class="{ 'unlocked': achievement.unlocked, 'locked': !achievement.unlocked }"
              >
                <div class="achievement-icon">
                  <el-icon :size="32">
                    <component :is="achievement.icon" />
                  </el-icon>
                </div>
                <div class="achievement-info">
                  <div class="achievement-name">{{ achievement.name }}</div>
                  <div class="achievement-desc">{{ achievement.description }}</div>
                  <div v-if="achievement.unlocked && achievement.unlocked_at" class="achievement-time">
                    解锁于 {{ formatDate(achievement.unlocked_at) }}
                  </div>
                </div>
                <el-icon v-if="achievement.unlocked" class="unlock-icon" color="#67c23a" :size="20">
                  <CircleCheck />
                </el-icon>
                <el-icon v-else class="lock-icon" color="#c0c4cc" :size="20">
                  <Lock />
                </el-icon>
              </div>
            </div>
          </el-card>
          
          <!-- 个人简介 -->
          <el-card class="bio-card" style="margin-top: 20px;">
            <template #header>
              <div class="card-header">
                <span>个人简介</span>
              </div>
            </template>
            <p v-if="userInfo.bio" class="bio-content">{{ userInfo.bio }}</p>
            <el-empty v-else description="暂无简介" />
          </el-card>
        </el-col>
      </el-row>
    </div>
    
    <!-- 编辑资料对话框 -->
    <el-dialog
      v-model="showEditDialog"
      title="编辑个人资料"
      width="500px"
    >
      <el-form :model="userForm" :rules="userRules" ref="userFormRef" label-width="80px">
        <el-form-item label="头像">
          <el-input v-model="userForm.avatar" placeholder="请输入头像URL" />
        </el-form-item>
        <el-form-item label="姓名" prop="full_name">
          <el-input v-model="userForm.full_name" placeholder="请输入姓名" />
        </el-form-item>
        <el-form-item label="简介" prop="bio">
          <el-input
            v-model="userForm.bio"
            type="textarea"
            :rows="4"
            placeholder="介绍一下你自己..."
            maxlength="200"
            show-word-limit
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showEditDialog = false">取消</el-button>
        <el-button type="primary" @click="saveProfile" :loading="saving">保存</el-button>
      </template>
    </el-dialog>
    
    <!-- 修改密码对话框 -->
    <el-dialog
      v-model="showPasswordDialog"
      title="修改密码"
      width="400px"
    >
      <el-form :model="passwordForm" :rules="passwordRules" ref="passwordFormRef" label-width="100px">
        <el-form-item label="原密码" prop="old_password">
          <el-input 
            v-model="passwordForm.old_password" 
            type="password" 
            show-password
            placeholder="请输入原密码"
          />
        </el-form-item>
        <el-form-item label="新密码" prop="new_password">
          <el-input 
            v-model="passwordForm.new_password" 
            type="password" 
            show-password
            placeholder="请输入新密码（至少6位）"
          />
        </el-form-item>
        <el-form-item label="确认密码" prop="confirm_password">
          <el-input 
            v-model="passwordForm.confirm_password" 
            type="password" 
            show-password
            placeholder="请再次输入新密码"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showPasswordDialog = false">取消</el-button>
        <el-button type="primary" @click="changePassword" :loading="changingPassword">确认修改</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { 
  Edit, Lock, Trophy, Document, Reading, Timer, Calendar,
  CircleCheck, Star, Search
} from '@element-plus/icons-vue'
import { authApi } from '../api/auth'

const defaultAvatar = 'https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png'

const loading = ref(false)
const saving = ref(false)
const changingPassword = ref(false)
const showEditDialog = ref(false)
const showPasswordDialog = ref(false)

const userFormRef = ref(null)
const passwordFormRef = ref(null)

const userInfo = ref({
  username: '',
  email: '',
  full_name: '',
  avatar: '',
  bio: '',
  role: 'student',
  created_at: null
})

const userForm = reactive({
  full_name: '',
  avatar: '',
  bio: ''
})

const passwordForm = reactive({
  old_password: '',
  new_password: '',
  confirm_password: ''
})

const userStats = ref({
  terms_learned: 0,
  courses_completed: 0,
  study_days: 0,
  total_study_time: 0,
  points: 0,
  level: 1,
  next_level_points: 100,
  achievements: []
})

const userRules = {
  full_name: [
    { max: 50, message: '姓名长度不能超过50个字符', trigger: 'blur' }
  ],
  bio: [
    { max: 200, message: '简介长度不能超过200个字符', trigger: 'blur' }
  ]
}

const passwordRules = {
  old_password: [
    { required: true, message: '请输入原密码', trigger: 'blur' }
  ],
  new_password: [
    { required: true, message: '请输入新密码', trigger: 'blur' },
    { min: 6, message: '密码长度至少6位', trigger: 'blur' }
  ],
  confirm_password: [
    { required: true, message: '请确认新密码', trigger: 'blur' },
    {
      validator: (rule, value, callback) => {
        if (value !== passwordForm.new_password) {
          callback(new Error('两次输入的密码不一致'))
        } else {
          callback()
        }
      },
      trigger: 'blur'
    }
  ]
}

const unlockedCount = computed(() => {
  return userStats.value.achievements?.filter(a => a.unlocked).length || 0
})

const getRoleType = (role) => {
  const map = { 'student': 'info', 'teacher': 'success', 'admin': 'danger' }
  return map[role] || 'info'
}

const getRoleLabel = (role) => {
  const map = { 'student': '学生', 'teacher': '教师', 'admin': '管理员' }
  return map[role] || role
}

const formatDate = (date) => {
  if (!date) return '-'
  return new Date(date).toLocaleDateString('zh-CN')
}

const formatTime = (minutes) => {
  if (!minutes || minutes === 0) return '0分钟'
  if (minutes < 60) return `${minutes}分钟`
  const hours = Math.floor(minutes / 60)
  const mins = minutes % 60
  return mins > 0 ? `${hours}小时${mins}分钟` : `${hours}小时`
}

const getLevelProgress = () => {
  const current = userStats.value.points || 0
  const next = userStats.value.next_level_points || 100
  const prev = (userStats.value.level - 1) * 100
  return Math.min(100, Math.round(((current - prev) / (next - prev)) * 100))
}

const fetchUserInfo = async () => {
  try {
    const res = await authApi.getProfile()
    userInfo.value = res
    Object.assign(userForm, {
      full_name: res.full_name || '',
      avatar: res.avatar || '',
      bio: res.bio || ''
    })
  } catch (error) {
    console.error('获取用户信息失败:', error)
    ElMessage.error('获取用户信息失败')
  }
}

const fetchUserStats = async () => {
  try {
    const res = await authApi.getUserStats()
    userStats.value = res
  } catch (error) {
    console.error('获取学习统计失败:', error)
    ElMessage.error('获取学习统计失败')
  }
}

const saveProfile = async () => {
  try {
    await userFormRef.value.validate()
    saving.value = true
    
    await authApi.updateProfile({
      full_name: userForm.full_name,
      avatar: userForm.avatar,
      bio: userForm.bio
    })
    
    ElMessage.success('资料更新成功')
    showEditDialog.value = false
    fetchUserInfo()
    
    // 更新localStorage中的用户信息
    const savedUserInfo = localStorage.getItem('userInfo')
    if (savedUserInfo) {
      const userData = JSON.parse(savedUserInfo)
      userData.full_name = userForm.full_name
      userData.avatar = userForm.avatar
      localStorage.setItem('userInfo', JSON.stringify(userData))
    }
  } catch (error) {
    console.error('更新资料失败:', error)
    ElMessage.error(error.response?.data?.error || '更新失败')
  } finally {
    saving.value = false
  }
}

const changePassword = async () => {
  try {
    await passwordFormRef.value.validate()
    changingPassword.value = true
    
    await authApi.changePassword({
      old_password: passwordForm.old_password,
      new_password: passwordForm.new_password
    })
    
    ElMessage.success('密码修改成功')
    showPasswordDialog.value = false
    
    // 重置表单
    passwordForm.old_password = ''
    passwordForm.new_password = ''
    passwordForm.confirm_password = ''
  } catch (error) {
    console.error('修改密码失败:', error)
    ElMessage.error(error.response?.data?.error || '修改失败')
  } finally {
    changingPassword.value = false
  }
}

onMounted(() => {
  fetchUserInfo()
  fetchUserStats()
})
</script>

<style scoped>
.profile-page {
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

.profile-card {
  text-align: center;
}

.avatar-section {
  padding: 20px 0;
}

.profile-avatar {
  margin-bottom: 15px;
}

.username {
  font-size: 24px;
  font-weight: 600;
  margin: 10px 0;
}

.role-tag {
  margin-top: 10px;
}

.info-section {
  text-align: left;
  padding: 10px 0;
}

.info-item {
  margin-bottom: 12px;
  font-size: 14px;
}

.info-item .label {
  color: #909399;
}

.info-item .value {
  color: #303133;
  font-weight: 500;
}

.action-buttons {
  padding: 10px 0;
}

.level-card {
  text-align: center;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.level-info {
  padding: 20px 0;
}

.level-badge {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  margin-bottom: 20px;
}

.level-text {
  font-size: 24px;
  font-weight: bold;
  color: #f7ba2a;
}

.points-info {
  text-align: center;
}

.points {
  font-size: 20px;
  font-weight: 600;
  color: #303133;
  margin-bottom: 10px;
}

.next-level {
  font-size: 12px;
  color: #909399;
  margin-top: 8px;
}

.stats-card {
  margin-bottom: 20px;
}

.stat-item {
  text-align: center;
  padding: 20px 0;
}

.stat-icon {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 10px;
}

.terms-icon {
  background-color: #ecf5ff;
  color: #409eff;
}

.courses-icon {
  background-color: #f0f9eb;
  color: #67c23a;
}

.time-icon {
  background-color: #fdf6ec;
  color: #e6a23c;
}

.days-icon {
  background-color: #f4f4f5;
  color: #909399;
}

.stat-value {
  font-size: 24px;
  font-weight: bold;
  color: #303133;
  margin-bottom: 5px;
}

.stat-label {
  font-size: 14px;
  color: #909399;
}

.achievements-card {
  margin-bottom: 20px;
}

.achievements-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 15px;
}

.achievement-item {
  display: flex;
  align-items: center;
  padding: 15px;
  border-radius: 8px;
  border: 1px solid #ebeef5;
  transition: all 0.3s;
}

.achievement-item.unlocked {
  background-color: #f0f9eb;
  border-color: #c2e7b0;
}

.achievement-item.locked {
  background-color: #f5f7fa;
  opacity: 0.7;
}

.achievement-icon {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background-color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 15px;
  flex-shrink: 0;
}

.achievement-item.unlocked .achievement-icon {
  background-color: #67c23a;
  color: #fff;
}

.achievement-item.locked .achievement-icon {
  background-color: #e4e7ed;
  color: #c0c4cc;
}

.achievement-info {
  flex: 1;
}

.achievement-name {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
  margin-bottom: 4px;
}

.achievement-desc {
  font-size: 13px;
  color: #909399;
}

.achievement-time {
  font-size: 12px;
  color: #67c23a;
  margin-top: 4px;
}

.unlock-icon, .lock-icon {
  margin-left: 10px;
}

.bio-content {
  font-size: 15px;
  line-height: 1.8;
  color: #606266;
  white-space: pre-wrap;
}
</style>
