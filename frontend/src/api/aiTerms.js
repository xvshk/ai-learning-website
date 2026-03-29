import api from './index'

export const aiTermsApi = {
  // 获取AI术语列表
  getTerms(params = {}) {
    return api.get('/ai-terms/', { params })
  },

  // 获取单个术语详情
  getTerm(id) {
    return api.get(`/ai-terms/${id}`)
  },

  // 搜索术语
  searchTerms(query) {
    return api.get('/ai-terms/search', { params: { q: query } })
  },

  // 获取分类列表
  getCategories() {
    return api.get('/ai-terms/categories')
  },

  // 获取随机术语
  getRandomTerms(count = 5) {
    return api.get('/ai-terms/random', { params: { count } })
  },

  // 根据难度获取术语
  getTermsByDifficulty(level, params = {}) {
    return api.get(`/ai-terms/difficulty/${level}`, { params })
  }
}