# 快速开始指南

本指南将帮助你快速上手项目的 Git 工作流。

## 📋 前提条件

- 已安装 Git
- 已配置 Git 用户信息
- 已配置 SSH 密钥（推荐）

## 🚀 第一次使用

### 1. 初始化 Git 仓库

```bash
cd /home/bubble/桌面/git_test

# 初始化 Git
git init

# 查看状态
git status
```

### 2. 配置提交模板（可选但推荐）

```bash
# 设置提交消息模板
git config commit.template .gitmessage

# 设置 hooks 目录
git config core.hooksPath .git-hooks
chmod +x .git-hooks/*
```

### 3. 创建初始提交

```bash
# 添加所有文件
git add .

# 创建初始提交
git commit -m "chore: initial project setup with ML pipeline structure"
```

### 4. 连接远程仓库

```bash
# 在 GitHub/GitLab 上创建新仓库，然后：

# 添加远程仓库
git remote add origin git@github.com:yourusername/your-repo.git

# 推送代码
git branch -M main
git push -u origin main
```

### 5. 创建 develop 分支

```bash
# 创建并切换到 develop 分支
git checkout -b develop

# 推送到远程
git push -u origin develop
```

## 💻 日常开发流程

### 开始新功能

```bash
# 1. 确保在最新的 develop 分支
git checkout develop
git pull origin develop

# 2. 创建功能分支（根据你要做的内容命名）
git checkout -b feature/your-feature-name

# 示例：
# git checkout -b feature/add-data-augmentation
# git checkout -b feature/implement-resnet
# git checkout -b bugfix/fix-training-bug
```

### 开发过程

```bash
# 编写代码...

# 查看改动
git status
git diff

# 添加改动
git add src/path/to/file.py
# 或添加所有改动
git add .

# 提交（会自动打开编辑器，使用模板）
git commit

# 或直接写提交信息
git commit -m "feat(model): add ResNet-50 implementation"

# 推送到远程
git push origin feature/your-feature-name
```

### 提交信息格式

遵循 Conventional Commits 规范：

```bash
# 新功能
git commit -m "feat(scope): description"

# 修复 bug
git commit -m "fix(scope): description"

# 文档
git commit -m "docs: description"

# 重构
git commit -m "refactor(scope): description"

# 性能优化
git commit -m "perf(scope): description"
```

**示例：**
```bash
git commit -m "feat(model): add ResNet-50 architecture"
git commit -m "fix(training): correct learning rate decay"
git commit -m "docs: update README with usage examples"
git commit -m "refactor(data): reorganize dataloader structure"
```

### 同步主分支更新

```bash
# 在功能分支开发时，定期同步 develop 的更新

# 1. 切换到 develop
git checkout develop

# 2. 拉取最新代码
git pull origin develop

# 3. 切回功能分支
git checkout feature/your-feature-name

# 4. 合并 develop 的更新
git merge develop

# 5. 如果有冲突，解决后提交
git add .
git commit -m "merge: sync with develop branch"
```

### 完成功能开发

```bash
# 1. 确保代码已提交并推送
git status
git push origin feature/your-feature-name

# 2. 在 GitHub/GitLab 上创建 Pull Request
#    - 基础分支: develop
#    - 比较分支: feature/your-feature-name
#    - 填写 PR 描述

# 3. 等待代码审查和合并

# 4. PR 合并后，更新本地 develop 并删除功能分支
git checkout develop
git pull origin develop
git branch -d feature/your-feature-name
git push origin --delete feature/your-feature-name
```

## 🔧 常用命令

### 查看状态和历史

```bash
# 查看当前状态
git status

# 查看提交历史
git log --oneline --graph --all

# 查看某个文件的改动
git diff src/file.py

# 查看某次提交的详细信息
git show commit_hash
```

### 撤销操作

```bash
# 撤销工作区的改动（还未 add）
git checkout -- filename

# 撤销暂存区的文件（已 add 但未 commit）
git reset HEAD filename

# 修改最后一次提交
git commit --amend

# 撤销最后一次提交（保留改动）
git reset --soft HEAD^
```

### 暂存工作

```bash
# 暂存当前工作（需要临时切换分支）
git stash

# 查看暂存列表
git stash list

# 恢复暂存
git stash pop
```

### 分支操作

```bash
# 查看所有分支
git branch -a

# 切换分支
git checkout branch-name

# 创建并切换分支
git checkout -b new-branch

# 删除本地分支
git branch -d branch-name

# 删除远程分支
git push origin --delete branch-name
```

## 📝 代码审查

### 创建 Pull Request

1. 推送功能分支到远程
2. 在 GitHub/GitLab 上点击 "New Pull Request"
3. 选择分支：develop ← feature/your-feature
4. 填写 PR 描述（会自动使用模板）
5. 指定审查者
6. 提交 PR

### 响应审查意见

```bash
# 根据审查意见修改代码
# 编辑文件...

# 提交修改
git add .
git commit -m "refactor: address PR review comments"

# 推送更新（PR 会自动更新）
git push origin feature/your-feature-name
```

## 🆘 紧急修复流程

```bash
# 1. 从 main 创建 hotfix 分支
git checkout main
git pull origin main
git checkout -b hotfix/critical-bug-fix

# 2. 修复 bug
# 编辑文件...
git add .
git commit -m "fix: resolve critical production bug"

# 3. 推送并创建 PR 到 main
git push origin hotfix/critical-bug-fix

# 4. 合并后，也合并到 develop
git checkout develop
git merge hotfix/critical-bug-fix
git push origin develop

# 5. 打版本标签
git tag -a v1.0.1 -m "Hotfix release 1.0.1"
git push origin v1.0.1
```

## ✅ 最佳实践检查清单

- [ ] 提交前运行测试
- [ ] 提交信息遵循规范
- [ ] 及时推送代码
- [ ] 定期同步 develop 分支
- [ ] 保持功能分支短小（1-3天完成）
- [ ] 积极参与代码审查
- [ ] 不要直接推送到 main/develop
- [ ] 解决冲突后进行测试

## 🔗 相关文档

- [完整 Git 工作流教程](GIT_WORKFLOW.md)
- [项目 README](README.md)
- [Git Hooks 安装](.git-hooks/README.md)

## 💡 小贴士

1. **频繁提交**: 小步提交，便于回滚和审查
2. **清晰的提交信息**: 让别人（和未来的你）理解改动
3. **及时同步**: 避免大的合并冲突
4. **代码审查**: 既是学习也是质量保证
5. **使用标签**: 标记重要的版本

---

**需要帮助？** 查看 [GIT_WORKFLOW.md](GIT_WORKFLOW.md) 获取详细教程。
