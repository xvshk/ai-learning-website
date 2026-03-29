<template>
  <div class="courses-page">
    <div class="container">
      <h1 class="page-title">课程学习</h1>
      
      <!-- 分类筛选 -->
      <el-card class="filter-card">
        <el-form :inline="true">
          <el-form-item label="分类">
            <el-select v-model="filter.category" placeholder="全部分类" clearable @change="handleFilter">
              <el-option
                v-for="cat in categories"
                :key="cat"
                :label="cat"
                :value="cat"
              />
            </el-select>
          </el-form-item>
          <el-form-item label="难度">
            <el-select v-model="filter.difficulty" placeholder="全部难度" clearable @change="handleFilter">
              <el-option label="初级" :value="1" />
              <el-option label="中级" :value="2" />
              <el-option label="高级" :value="3" />
            </el-select>
          </el-form-item>
        </el-form>
      </el-card>
      
      <!-- 课程列表 -->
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
            <div class="course-footer">
              <el-tag size="small">{{ course.category }}</el-tag>
              <el-button type="primary" size="small" @click="goToCourse(course.id)">
                开始学习
              </el-button>
            </div>
          </el-card>
        </el-col>
      </el-row>
      
      <!-- 空状态 -->
      <el-empty v-if="!loading && courses.length === 0" description="暂无课程" />
      
      <!-- 分页 -->
      <div class="pagination" v-if="total > 0">
        <el-pagination
          v-model:current-page="page"
          v-model:page-size="perPage"
          :total="total"
          layout="prev, pager, next"
          @current-change="fetchCourses"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { coursesApi } from '../api/courses'

const router = useRouter()
const loading = ref(false)
const courses = ref([])
const categories = ref([])
const total = ref(0)
const page = ref(1)
const perPage = ref(9)

const filter = reactive({
  category: '',
  difficulty: null
})

const getDifficultyType = (level) => {
  const map = { 1: 'success', 2: 'warning', 3: 'danger' }
  return map[level] || 'info'
}

const getDifficultyLabel = (level) => {
  const map = { 1: '初级', 2: '中级', 3: '高级' }
  return map[level] || '未知'
}

const fetchCourses = async () => {
  try {
    loading.value = true
    const params = {
      page: page.value,
      per_page: perPage.value,
      ...filter
    }
    const res = await coursesApi.getCourses(params)
    courses.value = res.courses
    total.value = res.total
  } catch (error) {
    ElMessage.error('获取课程列表失败')
    console.error('获取课程列表失败:', error)
  } finally {
    loading.value = false
  }
}

const fetchCategories = async () => {
  try {
    const res = await coursesApi.getCategories()
    categories.value = res.categories
  } catch (error) {
    console.error('获取分类失败:', error)
  }
}

const handleFilter = () => {
  page.value = 1
  fetchCourses()
}

const goToCourse = (id) => {
  // TODO: 跳转到课程详情页
  ElMessage.info('课程详情功能开发中')
}

onMounted(() => {
  fetchCourses()
  fetchCategories()
})
</script>

<style scoped>
.courses-page {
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

.filter-card {
  margin-bottom: 20px;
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

.course-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.pagination {
  margin-top: 30px;
  display: flex;
  justify-content: center;
}
</style>
