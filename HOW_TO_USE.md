# 🎯 如何使用这个项目模板

## 两种使用方式

### 方式一：自动初始化（推荐新手）

使用我们提供的初始化脚本，一键完成所有配置：

```bash
# 进入项目目录
cd /home/bubble/桌面/git_test

# 运行初始化脚本
./setup_git.sh
```

脚本会自动完成：
- ✅ 检查 Git 安装
- ✅ 配置用户信息
- ✅ 设置 Git 别名
- ✅ 初始化仓库
- ✅ 配置提交模板和 Hooks
- ✅ 创建初始提交
- ✅ 创建 develop 分支
- ✅ 连接远程仓库（可选）

### 方式二：手动初始化（适合有经验的用户）

按照文档逐步操作：

```bash
# 1. 初始化 Git
git init

# 2. 配置用户信息（如果还没配置）
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# 3. 配置提交模板和 Hooks
git config commit.template .gitmessage
git config core.hooksPath .git-hooks
chmod +x .git-hooks/*

# 4. 创建初始提交
git add .
git commit -m "chore: initial project setup"

# 5. 创建 develop 分支
git checkout -b develop
git checkout main
```

详细步骤请查看：[QUICK_START.md](QUICK_START.md)

## 📚 学习文档导航

### 🌟 从这里开始
**[START_HERE.md](START_HERE.md)** - 完整的学习路径和所有文档的索引

### 📖 核心文档（按推荐阅读顺序）

1. **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** (10分钟)
   - 了解项目文件组织
   - 理解各个目录的用途

2. **[QUICK_START.md](QUICK_START.md)** (30分钟)
   - 快速上手 Git 基本操作
   - 学习日常开发流程
   - 常用命令速查

3. **[GIT_WORKFLOW.md](GIT_WORKFLOW.md)** (2-3小时)
   - 完整的 Git 工作流教程
   - 分支管理策略
   - 提交规范详解
   - 代码审查流程
   - 冲突解决技巧

4. **[CONTRIBUTING.md](CONTRIBUTING.md)** (20分钟)
   - 如何为项目做贡献
   - 代码规范要求

## 🔧 环境准备

### 1. 安装 Python 依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装项目依赖
pip install -r requirements.txt

# 安装开发工具
pip install black isort flake8 pytest
```

### 2. 验证安装

```bash
# 检查 Python 包
python -c "import torch; print('PyTorch version:', torch.__version__)"

# 运行测试
pytest tests/
```

## 🚀 开始开发

### 第一个功能开发示例

```bash
# 1. 从 develop 创建功能分支
git checkout develop
git pull origin develop
git checkout -b feature/my-first-feature

# 2. 进行开发
# 编辑文件，比如修改 src/models/cnn_model.py

# 3. 查看修改
git status
git diff

# 4. 提交改动
git add src/models/cnn_model.py
git commit -m "feat(model): add new layer to CNN architecture"

# 5. 推送到远程
git push origin feature/my-first-feature

# 6. 在 GitHub/GitLab 创建 Pull Request
```

## 📊 项目文件说明

### 重要文件

| 文件 | 说明 |
|-----|------|
| `setup_git.sh` | Git 自动初始化脚本 |
| `.gitignore` | Git 忽略文件配置 |
| `.gitmessage` | 提交消息模板 |
| `requirements.txt` | Python 依赖列表 |

### 重要目录

| 目录 | 说明 |
|-----|------|
| `src/` | 源代码 |
| `tests/` | 测试代码 |
| `configs/` | 配置文件 |
| `data/` | 数据文件（不提交到 Git）|
| `models/` | 模型文件（不提交到 Git）|
| `.git-hooks/` | Git Hooks 脚本 |
| `.github/` | GitHub 配置和模板 |

## 💡 快速命令参考

### 日常开发

```bash
# 查看状态
git status

# 创建功能分支
git checkout -b feature/new-feature

# 添加和提交
git add .
git commit -m "feat: add new feature"

# 推送
git push origin feature/new-feature

# 同步主分支
git checkout develop
git pull origin develop
git checkout feature/new-feature
git merge develop
```

### 查看历史

```bash
# 美化的历史（已配置别名）
git lg

# 或使用完整命令
git log --oneline --graph --all
```

## ✅ 检查清单

### 初次设置完成后，确认：

- [ ] Git 已初始化（存在 .git 目录）
- [ ] 用户信息已配置（`git config user.name` 和 `git config user.email`）
- [ ] 提交模板已配置（`git config commit.template`）
- [ ] Git Hooks 已配置（`.git-hooks/` 文件有执行权限）
- [ ] 已创建 develop 分支
- [ ] 已连接远程仓库（如果需要）

### 开始开发前，确认：

- [ ] 已阅读 START_HERE.md
- [ ] 已阅读 QUICK_START.md
- [ ] 理解项目结构
- [ ] 知道如何创建分支
- [ ] 知道如何提交代码
- [ ] 知道提交消息格式

## 🆘 遇到问题？

### 查找答案的顺序

1. **查看文档**
   - [QUICK_START.md](QUICK_START.md) - 快速参考
   - [GIT_WORKFLOW.md](GIT_WORKFLOW.md) - 详细教程

2. **查看示例**
   - 查看已有的提交：`git log`
   - 查看已有的分支：`git branch -a`

3. **常见问题**
   - [GIT_WORKFLOW.md](GIT_WORKFLOW.md) 第 9 节包含常见问题解答

4. **寻求帮助**
   - 向团队成员询问
   - 在项目中创建 Issue

## 🎓 学习建议

### 新手（从未用过 Git）

1. 运行 `./setup_git.sh` 完成自动设置
2. 阅读 [QUICK_START.md](QUICK_START.md)
3. 完成第一个功能开发
4. 慢慢阅读 [GIT_WORKFLOW.md](GIT_WORKFLOW.md)

### 有经验的用户

1. 直接阅读 [GIT_WORKFLOW.md](GIT_WORKFLOW.md)
2. 关注分支策略和提交规范
3. 配置 Git Hooks
4. 开始开发

### 团队负责人

1. 阅读所有文档
2. 在 GitHub/GitLab 设置分支保护
3. 配置 CI/CD
4. 组织团队培训

## 📞 其他资源

- [Pro Git 书籍（中文）](https://git-scm.com/book/zh/v2)
- [Git 官方文档](https://git-scm.com/doc)
- [Conventional Commits](https://www.conventionalcommits.org/)

---

**准备好了吗？开始你的 Git 之旅！** 🚀

下一步：👉 [START_HERE.md](START_HERE.md)
