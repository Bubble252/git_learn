# Git Hooks 安装指南

Git Hooks 可以在特定 Git 事件（如提交、推送）时自动执行脚本。

## 安装步骤

### 1. 复制 hooks 到 .git 目录

```bash
# 进入项目根目录
cd /home/bubble/桌面/git_test

# 复制 pre-commit hook
cp .git-hooks/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit

# 复制 commit-msg hook
cp .git-hooks/commit-msg .git/hooks/commit-msg
chmod +x .git/hooks/commit-msg
```

### 2. 或使用 Git 配置

```bash
# 设置 hooks 目录（Git 2.9+）
git config core.hooksPath .git-hooks
```

### 3. 安装依赖工具

```bash
# 安装代码格式化和检查工具
pip install black isort flake8
```

## 包含的 Hooks

### pre-commit
- 自动格式化代码（black）
- 自动排序导入（isort）
- 检查代码质量（flake8）

### commit-msg
- 检查提交信息格式
- 确保符合 Conventional Commits 规范

## 测试 Hooks

```bash
# 测试 pre-commit
git add .
git commit -m "test: verify hooks are working"

# 如果提交信息格式正确，并且代码通过检查，提交将成功
```

## 跳过 Hooks（不推荐）

```bash
# 紧急情况下可以跳过 hooks
git commit --no-verify -m "emergency fix"
```

## 团队使用

确保每个团队成员都安装了 hooks：

1. 克隆仓库后立即运行安装命令
2. 在 README 中添加 hooks 安装说明
3. 使用 CI/CD 确保代码质量
