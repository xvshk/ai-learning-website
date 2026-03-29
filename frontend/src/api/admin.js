import api from './index'

export const adminApi = {
  // 获取统计数据
  getStats() {
    return api.get('/admin/stats')
  },

  // 获取用户列表
  getUsers(params = {}) {
    return api.get('/admin/users', { params })
  },

  // 获取单个用户
  getUser(userId) {
    return api.get(`/admin/users/${userId}`)
  },

  // 创建用户
  createUser(data) {
    return api.post('/admin/users', data)
  },

  // 更新用户
  updateUser(userId, data) {
    return api.put(`/admin/users/${userId}`, data)
  },

  // 删除用户
  deleteUser(userId) {
    return api.delete(`/admin/users/${userId}`)
  },

  // 创建课程
  createCourse(data) {
    return api.post('/admin/courses', data)
  },

  // 更新课程
  updateCourse(courseId, data) {
    return api.put(`/admin/courses/${courseId}`, data)
  },

  // 删除课程
  deleteCourse(courseId) {
    return api.delete(`/admin/courses/${courseId}`)
  },

  // 创建术语
  createTerm(data) {
    return api.post('/admin/terms', data)
  },

  // 更新术语
  updateTerm(termId, data) {
    return api.put(`/admin/terms/${termId}`, data)
  },

  // 删除术语
  deleteTerm(termId) {
    return api.delete(`/admin/terms/${termId}`)
  }
}
