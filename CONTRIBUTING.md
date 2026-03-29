# 贡献指南

感谢您对本项目的关注！我们欢迎各种形式的贡献，包括但不限于：

- 提交 Bug 报告
- 提出新功能建议
- 改进文档
- 提交代码修复
- 分享使用经验

## 🚀 如何贡献

### 1. 提交 Issue

如果您发现了 Bug 或有新功能建议，请通过 GitHub Issue 告诉我们：

1. 点击仓库的 "Issues" 标签
2. 点击 "New Issue" 按钮
3. 选择合适的模板（Bug 报告或功能建议）
4. 详细描述您的问题或建议，包括：
   - 问题的具体表现
   - 复现步骤
   - 期望的行为
   - 相关截图（如果适用）
   - 环境信息（操作系统、浏览器版本等）

### 2. 提交代码

#### 准备工作

1. Fork 本仓库到您的 GitHub 账号
2. 克隆您的 Fork 到本地：
   ```bash
   git clone https://github.com/YOUR_USERNAME/ai-learning-website.git
   cd ai-learning-website
   ```
3. 添加上游仓库：
   ```bash
   git remote add upstream https://github.com/xvshk/ai-learning-website.git
   ```
4. 创建虚拟环境并安装依赖：
   ```bash
   # 后端
   cd backend
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # macOS/Linux
   pip install -r requirements.txt
   
   # 前端
   cd ../frontend
   npm install
   ```

#### 开发流程

1. 从上游主分支拉取最新代码：
   ```bash
   git checkout master
   git pull upstream master
   ```

2. 创建新分支：
   ```bash
   git checkout -b feature/your-feature-name
   # 或
   git checkout -b fix/your-bug-fix
   ```

3. 进行代码修改

4. 提交更改：
   ```bash
   git add .
   git commit -m "描述您的更改"
   ```

5. 推送到您的 Fork：
   ```bash
   git push origin feature/your-feature-name
   ```

6. 创建 Pull Request，填写：
   - 清晰的标题
   - 详细的描述
   - 相关 Issue 的链接
   - 更改的类型（Bug 修复、新功能、文档等）

#### 代码规范

- **Python 代码**：
  - 遵循 PEP 8 规范
  - 使用 4 个空格缩进
  - 每行不超过 88 个字符
  - 函数和类要有文档字符串

- **JavaScript/Vue 代码**：
  - 遵循 ESLint 配置
  - 使用 2 个空格缩进
  - 组件命名使用 PascalCase
  - 变量和方法使用 camelCase

- **提交信息**：使用清晰、描述性的提交信息
  - `feat:` 新功能
  - `fix:` 修复 Bug
  - `docs:` 文档更新
  - `style:` 代码格式调整
  - `refactor:` 代码重构
  - `test:` 测试相关
  - `chore:` 构建过程或辅助工具的变动

### 3. 开发环境设置

请参考 [README.md](README.md) 中的"快速开始"部分设置开发环境。

### 4. 测试指南

在提交代码前，请确保：

- 后端 API 测试：
  ```bash
  cd backend
  python -m pytest  # 如果有测试文件
  ```

- 前端构建测试：
  ```bash
  cd frontend
  npm run build
  ```

## 📋 提交前检查清单

在提交 Pull Request 之前，请确保：

- [ ] 代码可以正常运行
- [ ] 已添加必要的测试（如果适用）
- [ ] 所有测试通过
- [ ] 代码符合项目规范
- [ ] 已更新相关文档
- [ ] 提交信息清晰明了
- [ ] 已解决相关 Issue

## 🤝 行为准则

参与本项目即表示您同意遵守以下行为准则：

- 使用友善和包容的语言
- 尊重不同的观点和经验
- 优雅地接受建设性批评
- 关注对社区最有利的事情
- 对其他社区成员表示同理心
- 避免使用贬低性、歧视性或冒犯性的语言
- 专注于项目的改进，而不是个人攻击

## 📞 联系方式

如果您有任何问题，可以通过以下方式联系我们：

- 提交 GitHub Issue：[xvshk/ai-learning-website/issues](https://github.com/xvshk/ai-learning-website/issues)
- 发送邮件到：[2595790981@qq.com](mailto:2595790981@qq.com)

## 🏆 贡献者

感谢所有为本项目做出贡献的开发者！

## 📝 许可证

本项目基于 [MIT License](LICENSE) 开源协议。
