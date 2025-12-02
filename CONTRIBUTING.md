# Contributing Guidelines

感谢你考虑为本项目做出贡献！

## 如何贡献

### 报告 Bug

1. 在提交 bug 之前，先搜索现有的 Issues
2. 使用 Bug 报告模板创建新 Issue
3. 提供详细的复现步骤和环境信息

### 提出新功能

1. 先创建一个 Feature Request Issue 讨论
2. 等待维护者反馈
3. 获得批准后再开始实现

### 提交代码

1. Fork 本仓库
2. 创建功能分支（`git checkout -b feature/AmazingFeature`）
3. 遵循代码规范
4. 编写测试
5. 提交改动（`git commit -m 'feat: Add some AmazingFeature'`）
6. 推送到分支（`git push origin feature/AmazingFeature`）
7. 创建 Pull Request

## 代码规范

- 遵循 PEP 8 编码风格
- 使用 black 格式化代码
- 使用 isort 排序导入
- 添加适当的注释和文档字符串
- 提交信息遵循 Conventional Commits

## 开发环境设置

```bash
# 克隆仓库
git clone https://github.com/yourusername/project-name.git
cd project-name

# 创建虚拟环境
python -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 安装开发工具
pip install black isort flake8 pytest

# 设置 Git hooks
git config core.hooksPath .git-hooks
chmod +x .git-hooks/*
```

## 测试

```bash
# 运行测试
pytest tests/

# 运行带覆盖率的测试
pytest --cov=src tests/
```

## 代码审查

所有提交都需要经过代码审查。审查者会检查：

- 代码质量和风格
- 测试覆盖率
- 文档完整性
- 性能影响

## 行为准则

- 尊重所有贡献者
- 接受建设性批评
- 专注于对项目最有利的事情
- 保持友好和专业

---

再次感谢你的贡献！
