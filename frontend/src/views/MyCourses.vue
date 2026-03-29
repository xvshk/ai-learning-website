<template>
  <div class="my-courses">
    <div class="container">
      <h1 class="page-title">我的课程</h1>
      
      <el-row :gutter="20" v-loading="loading">
        <el-col :span="8" v-for="course in courses" :key="course.id">
          <el-card class="course-card" shadow="hover">
            <template #header>
              <div class="course-header">
                <h3>{{ course.title }}</h3>
                <el-tag size="small" :type="getDifficultyType(course.difficulty_level)">
                  {{ getDifficultyLabel(course.difficulty_level) }}
                </el-tag>
              </div>
            </template>
            <p class="course-desc">{{ course.description }}</p>
            <div class="course-stats">
              <span><el-icon><User /></el-icon> {{ course.student_count || 0 }} 学员</span>
              <span><el-icon><View /></el-icon> {{ course.view_count || 0 }} 浏览</span>
            </div>
            <div class="course-footer">
              <el-tag size="small">{{ course.category }}</el-tag>
              <el-button type="primary" size="small" @click="editCourse(course)">编辑</el-button>
            </div>
          </el-card>
        </el-col>
      </el-row>
      
      <el-empty v-if="!loading && courses.length === 0" description="暂无课程" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { User, View } from '@element-plus/icons-vue'
import { coursesApi } from '../api/courses'

const loading = ref(false)
const courses = ref([])

const getDifficultyType = (level) => {
  const map = { 1: 'success', 2: 'warning', 3: 'danger' }
  return map[level] || 'info'
}

const getDifficultyLabel = (level) => {
  const map = { 1: '初级', 2: '中级', 3: '高级' }
  return map[level] || '未知'
}

const fetchMyCourses = async () => {
  try {
    loading.value = true
    // TODO: 调用获取我的课程API
    // 模拟数据
    courses.value = [
      {
        id: 1,
        title: 'Python基础入门',
        description: '从零开始学习Python编程语言',
        category: '编程基础',
        difficulty_level: 1,
        student_count: 128,
        view_count: 1024
      },
      {
        id: 2,
        title: '机器学习实战',
        description: '使用Python实现常用机器学习算法',
        category: '机器学习',
        difficulty_level: 2,
        student_count: 86,
        view_count: 756
      }
    ]
  } catch (error) {
    ElMessage.error('获取课程列表失败')
    console.error(error)
  } finally {
    loading.value = false
  }
}

const editCourse = (course) => {
  // TODO: 跳转到编辑页面
  ElMessage.info('编辑课程功能开发中')
}

onMounted(() => {
  fetchMyCourses()
})
</script>

<style scoped>
.my-courses {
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

.course-card {
  margin-bottom: 20px;
  height: 100%;
}

.course-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.course-header h3 {
  margin: 0;
  font-size: 16px;
}

.course-desc {
  color: #606266;
  font-size: 14px;
  line-height: 1.6;
  margin-bottom: 15px;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.course-stats {
  display: flex;
  gap: 20px;
  margin-bottom: 15px;
  color: #909399;
  font-size: 13px;
}

.course-stats span {
  display: flex;
  align-items: center;
  gap: 5px;
}

.course-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
