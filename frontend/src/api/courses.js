import api from './index'

export const coursesApi = {
  // 获取课程列表
  getCourses(params = {}) {
    return api.get('/courses/', { params })
  },

  // 获取单个课程详情
  getCourse(id) {
    return api.get(`/courses/${id}`)
  },

  // 获取课程分类
  getCategories() {
    return api.get('/courses/categories')
  },

  // 获取推荐课程
  getRecommendedCourses(count = 5) {
    return api.get('/courses/recommended', { params: { count } })
  }
}
