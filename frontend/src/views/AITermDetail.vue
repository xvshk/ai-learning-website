<template>
  <div class="ai-term-detail">
    <el-card v-if="term" class="detail-card">
      <template #header>
        <div class="card-header">
          <h1>{{ term.term }}</h1>
          <div>
            <el-tag :type="getCategoryType(term.category)">{{ term.category }}</el-tag>
            <el-tag :type="getDifficultyType(term.difficulty_level)" style="margin-left: 8px;">
              {{ getDifficultyLabel(term.difficulty_level) }}
            </el-tag>
          </div>
        </div>
      </template>

      <div class="term-content">
        <div class="section">
          <h3>定义</h3>
          <p class="description">{{ term.definition }}</p>
        </div>

        <div v-if="term.detailed_explanation" class="section">
          <h3>详细解释</h3>
          <div class="detailed-content">{{ term.detailed_explanation }}</div>
        </div>

        <div v-if="term.examples" class="section">
          <h3>示例</h3>
          <div class="example">{{ term.examples }}</div>
        </div>

        <div v-if="term.related_terms" class="section">
          <h3>相关术语</h3>
          <p>{{ term.related_terms }}</p>
        </div>
      </div>

      <template #footer>
        <el-button @click="$router.back()">返回</el-button>
      </template>
    </el-card>

    <el-empty v-else-if="loading" description="加载中..." />
    <el-empty v-else description="术语不存在或已删除" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { aiTermsApi } from '../api/aiTerms'

const route = useRoute()
const term = ref(null)
const loading = ref(false)

const getDifficultyType = (level) => {
  const map = { 1: 'success', 2: 'warning', 3: 'danger', 4: 'danger', 5: 'danger' }
  return map[level] || 'info'
}

const getDifficultyLabel = (level) => {
  const map = { 1: '初级', 2: '中级', 3: '高级', 4: '专家', 5: '大师' }
  return map[level] || '未知'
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

onMounted(async () => {
  try {
    loading.value = true
    const id = route.params.id
    const res = await aiTermsApi.getTerm(id)
    term.value = res
  } catch (error) {
    console.error('获取术语详情失败:', error)
    ElMessage.error('获取术语详情失败')
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.ai-term-detail {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.detail-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header h1 {
  margin: 0;
  font-size: 24px;
}

.term-content {
  padding: 20px 0;
}

.section {
  margin-bottom: 25px;
}

.section h3 {
  font-size: 18px;
  margin-bottom: 10px;
  color: #303133;
  border-left: 4px solid #409eff;
  padding-left: 10px;
}

.description {
  font-size: 16px;
  line-height: 1.8;
  color: #606266;
}

.detailed-content {
  font-size: 15px;
  line-height: 1.8;
  color: #606266;
}

.example {
  background-color: #f5f7fa;
  padding: 15px;
  border-radius: 4px;
  font-family: monospace;
  white-space: pre-wrap;
  line-height: 1.6;
}
</style>
