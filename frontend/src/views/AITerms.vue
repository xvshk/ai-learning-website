<template>
  <div class="ai-terms">
    <el-container>
      <!-- 侧边栏 -->
      <el-aside width="250px">
        <el-card class="filter-card">
          <template #header>
            <div class="card-header">
              <span>筛选条件</span>
            </div>
          </template>

          <!-- 搜索框 -->
          <el-input
            v-model="searchQuery"
            placeholder="搜索AI术语..."
            prefix-icon="Search"
            @input="handleSearch"
            clearable
          />

          <!-- 分类筛选 -->
          <div class="filter-section">
            <h4>分类</h4>
            <el-radio-group v-model="selectedCategory" @change="handleFilterChange">
              <el-radio-button label="">全部</el-radio-button>
              <el-radio-button
                v-for="category in categories"
                :key="category"
                :label="category"
              >
                {{ category }}
              </el-radio-button>
            </el-radio-group>
          </div>

          <!-- 难度筛选 -->
          <div class="filter-section">
            <h4>难度等级</h4>
            <el-radio-group v-model="selectedDifficulty" @change="handleFilterChange">
              <el-radio-button label="">全部</el-radio-button>
              <el-radio-button
                v-for="level in difficultyLevels"
                :key="level"
                :label="level"
              >
                {{ level }}级
              </el-radio-button>
            </el-radio-group>
          </div>
        </el-card>
      </el-aside>

      <!-- 主内容区 -->
      <el-main>
        <div class="main-header">
          <h2>AI术语词典</h2>
          <el-button type="primary" @click="getRandomTerms">
            随机学习
          </el-button>
        </div>

        <!-- 术语列表 -->
        <el-row :gutter="20">
          <el-col
            v-for="term in terms"
            :key="term.id"
            :span="8"
            :xs="24"
            :sm="12"
            :md="8"
          >
            <el-card
              class="term-card"
              @click="goToTermDetail(term.id)"
              :body-style="{ padding: '15px' }"
            >
              <div class="term-header">
                <h3 class="term-title">{{ term.term }}</h3>
                <el-tag size="small" :type="getCategoryType(term.category)">
                  {{ term.category }}
                </el-tag>
              </div>
              <p class="term-definition">{{ term.definition }}</p>
              <div class="term-footer">
                <el-rate
                  v-model="term.difficulty_level"
                  disabled
                  show-score
                  text-color="#ff9900"
                />
              </div>
            </el-card>
          </el-col>
        </el-row>

        <!-- 分页 -->
        <div class="pagination-container">
          <el-pagination
            v-model:current-page="currentPage"
            v-model:page-size="pageSize"
            :page-sizes="[12, 24, 36, 48]"
            :total="total"
            layout="total, sizes, prev, pager, next, jumper"
            @size-change="handleSizeChange"
            @current-change="handleCurrentChange"
          />
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import { aiTermsApi } from '../api/aiTerms'

const router = useRouter()
const terms = ref([])
const categories = ref([])
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(12)
const searchQuery = ref('')
const selectedCategory = ref('')
const selectedDifficulty = ref('')

const difficultyLevels = [1, 2, 3, 4, 5]

// 获取术语列表
const fetchTerms = async () => {
  try {
    const params = {
      page: currentPage.value,
      per_page: pageSize.value,
      category: selectedCategory.value || undefined,
      difficulty: selectedDifficulty.value || undefined,
      search: searchQuery.value || undefined
    }

    const response = await aiTermsApi.getTerms(params)
    terms.value = response.terms
    total.value = response.total
  } catch (error) {
    console.error('获取术语列表失败:', error)
  }
}

// 获取分类列表
const fetchCategories = async () => {
  try {
    const response = await aiTermsApi.getCategories()
    categories.value = response.categories
  } catch (error) {
    console.error('获取分类列表失败:', error)
  }
}

// 获取随机术语
const getRandomTerms = async () => {
  try {
    const response = await aiTermsApi.getRandomTerms(6)
    terms.value = response.terms
    total.value = response.terms.length
  } catch (error) {
    console.error('获取随机术语失败:', error)
  }
}

// 搜索处理
let searchTimeout = null
const handleSearch = () => {
  clearTimeout(searchTimeout)
  searchTimeout = setTimeout(() => {
    currentPage.value = 1
    fetchTerms()
  }, 300)
}

// 筛选条件变化
const handleFilterChange = () => {
  currentPage.value = 1
  fetchTerms()
}

// 分页处理
const handleSizeChange = (val) => {
  pageSize.value = val
  fetchTerms()
}

const handleCurrentChange = (val) => {
  currentPage.value = val
  fetchTerms()
}

// 跳转到术语详情
const goToTermDetail = (id) => {
  router.push(`/ai-terms/${id}`)
}

// 获取分类标签类型
const getCategoryType = (category) => {
  const types = {
    '基础概念': 'info',
    '机器学习': 'primary',
    '深度学习': 'success',
    '大模型': 'warning',
    '自然语言处理': 'danger'
  }
  return types[category] || 'info'
}

// 监听搜索查询
watch(searchQuery, () => {
  handleSearch()
})

// 初始化
onMounted(() => {
  fetchCategories()
  fetchTerms()
})
</script>

<style scoped>
.ai-terms {
  min-height: 100vh;
  padding: 20px;
}

.filter-card {
  margin-bottom: 20px;
}

.filter-section {
  margin-top: 20px;
}

.filter-section h4 {
  margin-bottom: 10px;
  color: #606266;
}

.main-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.term-card {
  margin-bottom: 20px;
  cursor: pointer;
  transition: all 0.3s;
}

.term-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.term-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 10px;
}

.term-title {
  margin: 0;
  color: #303133;
  font-size: 18px;
}

.term-definition {
  color: #606266;
  font-size: 14px;
  line-height: 1.5;
  margin-bottom: 15px;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.term-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.pagination-container {
  display: flex;
  justify-content: center;
  margin-top: 30px;
}
</style>