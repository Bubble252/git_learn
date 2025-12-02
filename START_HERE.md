# 📚 Git 团队协作完整教程索引

欢迎使用本深度学习项目模板！本文档将引导你完成从零开始的 Git 学习和项目管理。

## 🎯 学习路径

### 第一步：了解项目结构
👉 **阅读**: [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

了解项目的文件组织和各个目录的用途。

### 第二步：快速上手
👉 **阅读**: [QUICK_START.md](QUICK_START.md)

学习如何初始化 Git 仓库和基本的日常开发流程。

**预计时间**: 30 分钟  
**你将学会**:
- 初始化 Git 仓库
- 创建第一次提交
- 连接远程仓库
- 创建和切换分支
- 基本的提交流程

### 第三步：深入学习 Git 工作流
👉 **阅读**: [GIT_WORKFLOW.md](GIT_WORKFLOW.md)

这是最详细的教程，包含所有你需要知道的 Git 知识。

**预计时间**: 2-3 小时  
**你将学会**:
- Git 基础配置
- 分支管理策略（Git Flow）
- 完整的开发工作流
- 提交规范（Conventional Commits）
- 代码审查流程
- 冲突解决技巧
- 最佳实践

### 第四步：参与贡献
👉 **阅读**: [CONTRIBUTING.md](CONTRIBUTING.md)

了解如何为项目做贡献。

## 📖 文档速查

### 核心文档

| 文档 | 用途 | 适合人群 |
|-----|------|---------|
| [README.md](README.md) | 项目概览和基本信息 | 所有人 |
| [QUICK_START.md](QUICK_START.md) | 快速开始指南 | 新手 |
| [GIT_WORKFLOW.md](GIT_WORKFLOW.md) | 完整 Git 教程 | 所有人 |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | 项目结构说明 | 开发者 |
| [CONTRIBUTING.md](CONTRIBUTING.md) | 贡献指南 | 贡献者 |

### 配置文件

| 文件 | 用途 |
|-----|------|
| [.gitignore](.gitignore) | Git 忽略文件配置 |
| [.gitmessage](.gitmessage) | 提交消息模板 |
| [requirements.txt](requirements.txt) | Python 依赖 |
| [configs/default_config.yaml](configs/default_config.yaml) | 训练配置 |

### Git 相关

| 目录/文件 | 用途 |
|----------|------|
| [.git-hooks/](.git-hooks/) | Git Hooks 脚本 |
| [.github/](.github/) | GitHub 配置和模板 |

## 🎓 学习计划建议

### 第 1 天：基础入门
- [ ] 阅读 PROJECT_STRUCTURE.md
- [ ] 阅读 QUICK_START.md
- [ ] 完成第一次 Git 初始化和提交
- [ ] 创建并推送 develop 分支

### 第 2-3 天：深入学习
- [ ] 完整阅读 GIT_WORKFLOW.md
- [ ] 练习创建功能分支
- [ ] 练习提交代码（使用规范的提交信息）
- [ ] 练习同步和合并

### 第 4-5 天：实践演练
- [ ] 创建一个实际的功能分支
- [ ] 进行开发并提交多次
- [ ] 创建 Pull Request
- [ ] 练习解决模拟的冲突

### 第 6-7 天：团队协作
- [ ] 与团队成员一起练习代码审查
- [ ] 处理真实的 PR 审查意见
- [ ] 学习处理复杂的合并场景

## 🔥 常见场景快速查找

### 我是新手，从未用过 Git
1. 先阅读 [QUICK_START.md](QUICK_START.md) 的"前提条件"部分
2. 按照 [GIT_WORKFLOW.md](GIT_WORKFLOW.md) 第 1 节配置 Git
3. 跟着 [QUICK_START.md](QUICK_START.md) 完成第一次使用

### 我要开始一个新功能
👉 查看 [QUICK_START.md](QUICK_START.md) 的"开始新功能"部分

```bash
git checkout develop
git pull origin develop
git checkout -b feature/your-feature-name
```

### 我的提交信息应该怎么写？
👉 查看 [GIT_WORKFLOW.md](GIT_WORKFLOW.md) 第 5 节"提交规范"

快速参考：
```bash
feat(scope): 新功能描述
fix(scope): 修复描述
docs: 文档更新
refactor(scope): 重构描述
```

### 我遇到了合并冲突
👉 查看 [GIT_WORKFLOW.md](GIT_WORKFLOW.md) 第 7 节"冲突解决"

### 我想撤销一些改动
👉 查看 [QUICK_START.md](QUICK_START.md) 的"撤销操作"部分

### 我要创建 Pull Request
👉 查看 [QUICK_START.md](QUICK_START.md) 的"完成功能开发"部分

### 我要审查别人的代码
👉 查看 [GIT_WORKFLOW.md](GIT_WORKFLOW.md) 第 6 节"代码审查流程"

### 生产环境出现严重 bug 需要紧急修复
👉 查看 [QUICK_START.md](QUICK_START.md) 的"紧急修复流程"部分

## 🛠️ 工具和配置

### 安装 Git Hooks
```bash
cd /home/bubble/桌面/git_test
git config core.hooksPath .git-hooks
chmod +x .git-hooks/*
```

详见：[.git-hooks/README.md](.git-hooks/README.md)

### 设置提交模板
```bash
git config commit.template .gitmessage
```

### 安装开发依赖
```bash
pip install -r requirements.txt
pip install black isort flake8 pytest
```

## 📋 速查表

### Git 命令速查

```bash
# 查看状态
git status

# 创建分支
git checkout -b feature/new-feature

# 提交
git add .
git commit -m "feat: add new feature"

# 推送
git push origin feature/new-feature

# 同步主分支
git checkout develop
git pull origin develop

# 合并
git merge develop

# 查看历史
git log --oneline --graph
```

### 分支命名规范

```
feature/add-resnet          # 新功能
bugfix/fix-training-loss    # 修复 bug
hotfix/critical-fix         # 紧急修复
release/v1.0.0             # 版本发布
```

### 提交类型

```
feat:     新功能
fix:      修复 bug
docs:     文档
style:    格式
refactor: 重构
perf:     性能
test:     测试
chore:    构建/工具
```

## 🎬 视频教程（推荐）

### Git 基础
- [Git 官方教程](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)

### 深度学习项目管理
- 推荐搜索：DVC (Data Version Control)
- 推荐搜索：MLflow

## 💬 获取帮助

### 遇到问题？

1. **查找文档**: 先在本教程中搜索关键词
2. **查看示例**: 查看已有的提交和 PR
3. **询问团队**: 在团队聊天群中提问
4. **创建 Issue**: 使用 Issue 模板报告问题

### 反馈建议

如果你发现教程中有：
- 错误或不清楚的地方
- 缺失的重要信息
- 改进建议

请创建 Issue 或直接提交 PR 改进文档！

## 🎯 学习目标检查清单

完成学习后，你应该能够：

- [ ] 独立初始化和配置 Git 仓库
- [ ] 创建和管理分支
- [ ] 编写符合规范的提交信息
- [ ] 使用 Git Flow 工作流进行开发
- [ ] 创建和审查 Pull Request
- [ ] 解决合并冲突
- [ ] 使用 Git 标签管理版本
- [ ] 配置和使用 Git Hooks
- [ ] 遵循团队协作最佳实践

## 🚀 下一步

学完 Git 工作流后，你可以：

1. **深入学习深度学习项目开发**
   - 阅读 `src/` 目录下的示例代码
   - 运行训练脚本
   - 实验不同的模型架构

2. **学习 CI/CD**
   - 设置 GitHub Actions
   - 自动化测试和部署

3. **探索数据版本控制**
   - 学习使用 DVC
   - 管理大型数据集和模型

4. **学习实验跟踪**
   - 使用 TensorBoard
   - 尝试 Weights & Biases 或 MLflow

---

## 📞 联系方式

如有任何问题或建议，欢迎通过以下方式联系：

- 创建 Issue
- 发起 Discussion
- 联系项目维护者

---

**开始你的 Git 学习之旅吧！祝你学习愉快！** 🎉

> 💡 **提示**: 建议将本文档添加到浏览器书签，方便随时查阅。
