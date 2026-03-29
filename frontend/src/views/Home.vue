<template>
  <div class="home">
    <el-row :gutter="20">
      <el-col :span="16">
        <el-card class="welcome-card">
          <template #header>
            <div class="card-header">
              <h2>欢迎来到AI学习网站</h2>
            </div>
          </template>
          <div class="welcome-content">
            <p>在这里，您将系统学习人工智能的核心概念、技术和应用。</p>
            <p>从基础概念到前沿技术，从理论到实践，全面提升您的AI技能。</p>
            <el-button type="primary" size="large" @click="goToAITerms">
              开始学习AI术语
            </el-button>
          </div>
        </el-card>

        <el-card class="features-card">
          <template #header>
            <div class="card-header">
              <h3>学习特色</h3>
            </div>
          </template>
          <el-row :gutter="20">
            <el-col :span="8">
              <div class="feature-item">
                <el-icon><Reading /></el-icon>
                <h4>系统学习</h4>
                <p>从基础到进阶的系统化学习路径</p>
              </div>
            </el-col>
            <el-col :span="8">
              <div class="feature-item">
                <el-icon><Cpu /></el-icon>
                <h4>前沿技术</h4>
                <p>涵盖最新的AI技术和应用场景</p>
              </div>
            </el-col>
            <el-col :span="8">
              <div class="feature-item">
                <el-icon><Trophy /></el-icon>
                <h4>实践导向</h4>
                <p>理论结合实践，提升实际应用能力</p>
              </div>
            </el-col>
          </el-row>
        </el-card>
      </el-col>

      <el-col :span="8">
        <el-card class="stats-card">
          <template #header>
            <div class="card-header">
              <h3>学习统计</h3>
            </div>
          </template>
          <div class="stats-content">
            <div class="stat-item">
              <span class="stat-number">{{ totalTerms }}</span>
              <span class="stat-label">AI术语</span>
            </div>
            <div class="stat-item">
              <span class="stat-number">{{ categories.length }}</span>
              <span class="stat-label">学习分类</span>
            </div>
            <div class="stat-item">
              <span class="stat-number">{{ randomTerms.length }}</span>
              <span class="stat-label">今日推荐</span>
            </div>
          </div>
        </el-card>

        <el-card class="random-terms-card">
          <template #header>
            <div class="card-header">
              <h3>今日推荐术语</h3>
            </div>
          </template>
          <div class="random-terms-list">
            <div
              v-for="term in randomTerms"
              :key="term.id"
              class="random-term-item"
              @click="goToTerm(term.id)"
            >
              <h4>{{ term.term }}</h4>
              <p>{{ term.definition }}</p>
              <el-tag size="small" :type="getCategoryType(term.category)">
                {{ term.category }}
              </el-tag>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { aiTermsApi } from '../api/aiTerms'
import { Reading, Cpu, Trophy } from '@element-plus/icons-vue'

const router = useRouter()
const totalTerms = ref(0)
const categories = ref([])
const randomTerms = ref([])

const fetchStats = async () => {
  try {
    // 获取术语总数
    const termsResponse = await aiTermsApi.getTerms({ per_page: 1 })
    totalTerms.value = termsResponse.total

    // 获取分类
    const categoriesResponse = await aiTermsApi.getCategories()
    categories.value = categoriesResponse.categories

    // 获取随机术语
    const randomResponse = await aiTermsApi.getRandomTerms(3)
    randomTerms.value = randomResponse.terms
  } catch (error) {
    console.error('获取统计数据失败:', error)
  }
}

const goToAITerms = () => {
  router.push('/ai-terms')
}

const goToTerm = (id) => {
  router.push(`/ai-terms/${id}`)
}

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

onMounted(() => {
  fetchStats()
})
</script>

<style scoped>
.home {
  padding: 20px;
}

.welcome-card {
  margin-bottom: 20px;
}

.welcome-content {
  text-align: center;
  padding: 20px;
}

.welcome-content p {
  margin: 15px 0;
  font-size: 16px;
  color: #606266;
}

.features-card {
  margin-bottom: 20px;
}

.feature-item {
  text-align: center;
  padding: 20px;
}

.feature-item .el-icon {
  font-size: 48px;
  color: #409EFF;
  margin-bottom: 10px;
}

.feature-item h4 {
  margin: 10px 0;
  color: #303133;
}

.feature-item p {
  color: #606266;
  font-size: 14px;
}

.stats-card {
  margin-bottom: 20px;
}

.stats-content {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.stat-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px;
  background-color: #f8f9fa;
  border-radius: 4px;
}

.stat-number {
  font-size: 24px;
  font-weight: bold;
  color: #409EFF;
}

.stat-label {
  color: #606266;
}

.random-terms-card {
  max-height: 400px;
  overflow-y: auto;
}

.random-term-item {
  padding: 15px;
  border-bottom: 1px solid #ebeef5;
  cursor: pointer;
  transition: background-color 0.3s;
}

.random-term-item:hover {
  background-color: #f5f7fa;
}

.random-term-item:last-child {
  border-bottom: none;
}

.random-term-item h4 {
  margin: 0 0 8px 0;
  color: #303133;
  font-size: 16px;
}

.random-term-item p {
  margin: 0 0 8px 0;
  color: #606266;
  font-size: 14px;
  line-height: 1.4;
}
</style>