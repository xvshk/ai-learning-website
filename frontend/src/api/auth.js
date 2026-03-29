import api from './index'

export const authApi = {
  // 用户注册
  register(data) {
    return api.post('/auth/register', data)
  },

  // 用户登录
  login(data) {
    return api.post('/auth/login', data)
  },

  // 获取用户资料
  getProfile() {
    return api.get('/auth/profile')
  },

  // 更新用户资料
  updateProfile(data) {
    return api.put('/auth/profile', data)
  },

  // 修改密码
  changePassword(data) {
    return api.post('/auth/change-password', data)
  },

  // 获取用户学习统计
  getUserStats() {
    return api.get('/auth/stats')
  }
}
