<template>
  <div class="course-management">
    <div class="container">
      <div class="page-header">
        <h1 class="page-title">课程管理</h1>
        <el-button type="primary" @click="showAddDialog = true">
          <el-icon><Plus /></el-icon> 新建课程
        </el-button>
      </div>
      
      <!-- 课程列表 -->
      <el-card>
        <el-table :data="courses" v-loading="loading" style="width: 100%" border>
          <el-table-column prop="id" label="ID" width="80" />
          <el-table-column prop="title" label="课程标题" min-width="200" />
          <el-table-column prop="category" label="分类" width="120" />
          <el-table-column label="难度" width="100">
            <template #default="{ row }">
              <el-tag :type="getDifficultyType(row.difficulty_level)" size="small">
                {{ getDifficultyLabel(row.difficulty_level) }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="row.is_published ? 'success' : 'info'" size="small">
                {{ row.is_published ? '已发布' : '草稿' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="创建时间" width="180">
            <template #default="{ row }">
              {{ formatDate(row.created_at) }}
            </template>
          </el-table-column>
          <el-table-column label="操作" width="200" fixed="right">
            <template #default="{ row }">
              <el-button type="primary" size="small" @click="editCourse(row)">编辑</el-button>
              <el-button type="danger" size="small" @click="deleteCourse(row)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
        
        <!-- 分页 -->
        <div class="pagination">
          <el-pagination
            v-model:current-page="page"
            v-model:page-size="perPage"
            :total="total"
            :page-sizes="[10, 20, 50]"
            layout="total, sizes, prev, pager, next"
            @size-change="fetchCourses"
            @current-change="fetchCourses"
          />
        </div>
      </el-card>
      
      <!-- 添加/编辑课程对话框 -->
      <el-dialog
        v-model="showAddDialog"
        :title="editingCourse ? '编辑课程' : '新建课程'"
        width="600px"
      >
        <el-form :model="courseForm" :rules="courseRules" ref="courseFormRef" label-width="100px">
          <el-form-item label="课程标题" prop="title">
            <el-input v-model="courseForm.title" placeholder="请输入课程标题" />
          </el-form-item>
          <el-form-item label="分类" prop="category">
            <el-input v-model="courseForm.category" placeholder="请输入课程分类，如：机器学习、深度学习" />
          </el-form-item>
          <el-form-item label="难度" prop="difficulty_level">
            <el-select v-model="courseForm.difficulty_level" placeholder="请选择难度" style="width: 100%;">
              <el-option label="初级" :value="1" />
              <el-option label="中级" :value="2" />
              <el-option label="高级" :value="3" />
            </el-select>
          </el-form-item>
          <el-form-item label="时长(分钟)" prop="duration_minutes">
            <el-input-number v-model="courseForm.duration_minutes" :min="1" :max="1000" style="width: 100%;" />
          </el-form-item>
          <el-form-item label="发布状态" prop="is_published">
            <el-switch v-model="courseForm.is_published" active-text="发布" inactive-text="草稿" />
          </el-form-item>
          <el-form-item label="课程描述" prop="description">
            <el-input
              v-model="courseForm.description"
              type="textarea"
              :rows="4"
              placeholder="请输入课程描述"
            />
          </el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="showAddDialog = false">取消</el-button>
          <el-button type="primary" @click="saveCourse" :loading="saving">保存</el-button>
        </template>
      </el-dialog>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'
import { adminApi } from '../api/admin'
import { coursesApi } from '../api/courses'

const loading = ref(false)
const saving = ref(false)
const courses = ref([])
const total = ref(0)
const page = ref(1)
const perPage = ref(10)
const showAddDialog = ref(false)
const editingCourse = ref(null)
const courseFormRef = ref(null)

const courseForm = reactive({
  title: '',
  category: '',
  difficulty_level: 1,
  duration_minutes: 30,
  description: '',
  is_published: true
})

const courseRules = {
  title: [{ required: true, message: '请输入课程标题', trigger: 'blur' }],
  category: [{ required: true, message: '请输入课程分类', trigger: 'blur' }],
  difficulty_level: [{ required: true, message: '请选择难度', trigger: 'change' }],
  description: [{ required: true, message: '请输入课程描述', trigger: 'blur' }]
}

const getDifficultyType = (level) => {
  const map = { 1: 'success', 2: 'warning', 3: 'danger' }
  return map[level] || 'info'
}

const getDifficultyLabel = (level) => {
  const map = { 1: '初级', 2: '中级', 3: '高级' }
  return map[level] || '未知'
}

const formatDate = (date) => {
  if (!date) return '-'
  return new Date(date).toLocaleString('zh-CN')
}

const fetchCourses = async () => {
  try {
    loading.value = true
    const res = await coursesApi.getCourses({
      page: page.value,
      per_page: perPage.value
    })
    courses.value = res.courses
    total.value = res.total
  } catch (error) {
    ElMessage.error('获取课程列表失败')
    console.error(error)
  } finally {
    loading.value = false
  }
}

const editCourse = (course) => {
  editingCourse.value = course
  Object.assign(courseForm, {
    title: course.title,
    category: course.category,
    difficulty_level: course.difficulty_level,
    duration_minutes: course.duration || 30,
    description: course.description || '',
    is_published: course.is_published !== false
  })
  showAddDialog.value = true
}

const deleteCourse = async (course) => {
  try {
    await ElMessageBox.confirm(`确定要删除课程 "${course.title}" 吗？`, '警告', {
      type: 'warning',
      confirmButtonText: '确定删除',
      cancelButtonText: '取消'
    })
    await adminApi.deleteCourse(course.id)
    ElMessage.success('删除成功')
    fetchCourses()
  } catch (error) {
    if (error !== 'cancel') {
      console.error(error)
      ElMessage.error(error.response?.data?.error || '删除失败')
    }
  }
}

const saveCourse = async () => {
  try {
    await courseFormRef.value.validate()
    saving.value = true
    
    const data = {
      title: courseForm.title,
      category: courseForm.category,
      difficulty_level: courseForm.difficulty_level,
      duration_minutes: courseForm.duration_minutes,
      description: courseForm.description,
      is_published: courseForm.is_published
    }
    
    if (editingCourse.value) {
      await adminApi.updateCourse(editingCourse.value.id, data)
      ElMessage.success('更新成功')
    } else {
      await adminApi.createCourse(data)
      ElMessage.success('创建成功')
    }
    
    showAddDialog.value = false
    resetForm()
    fetchCourses()
  } catch (error) {
    console.error(error)
    ElMessage.error(error.response?.data?.error || '保存失败')
  } finally {
    saving.value = false
  }
}

const resetForm = () => {
  editingCourse.value = null
  courseForm.title = ''
  courseForm.category = ''
  courseForm.difficulty_level = 1
  courseForm.duration_minutes = 30
  courseForm.description = ''
  courseForm.is_published = true
}

onMounted(() => {
  fetchCourses()
})
</script>

<style scoped>
.course-management {
  padding: 40px 0;
  background-color: #f5f7fa;
  min-height: calc(100vh - 60px);
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.page-title {
  font-size: 28px;
  font-weight: 600;
  color: #303133;
  margin: 0;
}

.pagination {
  margin-top: 20px;
  display: flex;
  justify-content: center;
}
</style>
