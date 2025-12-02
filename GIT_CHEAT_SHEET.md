# Git 速查卡 (Cheat Sheet)

快速查找常用 Git 命令。建议打印或保存到手机以便随时查阅。

---

## 📋 配置

```bash
# 查看配置
git config --list

# 设置用户信息
git config --global user.name "你的名字"
git config --global user.email "your.email@example.com"

# 设置编辑器
git config --global core.editor vim

# 设置别名
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.cm commit
```

---

## 🆕 创建仓库

```bash
# 初始化新仓库
git init

# 克隆远程仓库
git clone <url>
git clone <url> <directory-name>
```

---

## 📊 查看状态

```bash
# 查看工作区状态
git status

# 简洁模式
git status -s

# 查看差异
git diff                    # 工作区 vs 暂存区
git diff --staged          # 暂存区 vs 最后提交
git diff HEAD              # 工作区 vs 最后提交
git diff branch1 branch2   # 比较分支

# 查看历史
git log                    # 完整历史
git log --oneline          # 简洁模式
git log --graph            # 图形化
git log --all              # 所有分支
git log -n 5               # 最近 5 条
git log --author="name"    # 特定作者
git log --since="2 weeks"  # 时间范围
git log --grep="keyword"   # 搜索提交信息
git log -- filename        # 特定文件历史

# 查看某次提交详情
git show <commit-hash>

# 查看文件修改历史
git blame <filename>
```

---

## 📝 添加和提交

```bash
# 添加文件到暂存区
git add <filename>         # 添加特定文件
git add .                  # 添加所有修改
git add *.py               # 添加所有 .py 文件
git add src/               # 添加整个目录

# 提交
git commit -m "message"    # 提交并写消息
git commit                 # 打开编辑器写消息
git commit -a -m "msg"     # 跳过暂存区直接提交（已跟踪文件）
git commit --amend         # 修改最后一次提交

# 提交消息格式（推荐）
git commit -m "feat(scope): add new feature"
git commit -m "fix(scope): fix bug in module"
git commit -m "docs: update README"
```

---

## 🌿 分支操作

```bash
# 查看分支
git branch                 # 本地分支
git branch -r              # 远程分支
git branch -a              # 所有分支
git branch -v              # 显示最后一次提交

# 创建分支
git branch <branch-name>
git checkout -b <branch-name>           # 创建并切换
git checkout -b <branch> <start-point>  # 从指定点创建

# 切换分支
git checkout <branch-name>
git switch <branch-name>   # Git 2.23+

# 重命名分支
git branch -m <old-name> <new-name>
git branch -m <new-name>   # 重命名当前分支

# 删除分支
git branch -d <branch-name>     # 安全删除（已合并）
git branch -D <branch-name>     # 强制删除

# 合并分支
git merge <branch-name>         # 合并到当前分支
git merge --no-ff <branch>      # 禁用 fast-forward
git merge --squash <branch>     # 压缩合并

# 变基
git rebase <branch>
git rebase -i HEAD~3        # 交互式变基最近 3 次提交
```

---

## 🔄 同步和远程

```bash
# 查看远程仓库
git remote                 # 列出远程仓库
git remote -v              # 显示 URL
git remote show origin     # 详细信息

# 添加远程仓库
git remote add <name> <url>
git remote add origin git@github.com:user/repo.git

# 修改远程仓库 URL
git remote set-url origin <new-url>

# 删除远程仓库
git remote remove <name>

# 获取远程更新
git fetch                  # 获取所有远程分支
git fetch origin           # 获取 origin 的更新
git fetch origin branch    # 获取特定分支

# 拉取并合并
git pull                   # = fetch + merge
git pull origin main       # 拉取特定分支
git pull --rebase          # 使用 rebase 而不是 merge

# 推送
git push                   # 推送当前分支
git push origin main       # 推送到指定分支
git push -u origin main    # 推送并设置上游
git push --all             # 推送所有分支
git push --tags            # 推送所有标签
git push -f                # 强制推送（危险！）

# 删除远程分支
git push origin --delete <branch-name>
```

---

## ↩️ 撤销操作

```bash
# 撤销工作区修改（未 add）
git checkout -- <filename>
git restore <filename>     # Git 2.23+

# 撤销暂存（已 add 未 commit）
git reset HEAD <filename>
git restore --staged <filename>  # Git 2.23+

# 撤销提交
git reset --soft HEAD^     # 撤销提交，保留修改在暂存区
git reset --mixed HEAD^    # 撤销提交，保留修改在工作区（默认）
git reset --hard HEAD^     # 撤销提交，丢弃所有修改（危险！）
git reset --hard <commit>  # 回退到指定提交

# 修改最后一次提交
git commit --amend
git commit --amend --no-edit  # 不修改消息

# 反向提交（创建新提交来撤销）
git revert <commit-hash>
git revert HEAD            # 撤销最后一次提交

# 丢弃所有本地修改
git reset --hard HEAD
git clean -fd              # 删除未跟踪的文件和目录
```

---

## 💾 暂存工作

```bash
# 暂存当前工作
git stash
git stash save "message"

# 查看暂存列表
git stash list

# 恢复暂存
git stash pop              # 恢复并删除暂存
git stash apply            # 恢复但保留暂存
git stash apply stash@{0}  # 恢复特定暂存

# 删除暂存
git stash drop stash@{0}
git stash clear            # 清空所有暂存

# 查看暂存内容
git stash show
git stash show -p          # 显示完整差异
```

---

## 🏷️ 标签

```bash
# 查看标签
git tag
git tag -l "v1.*"          # 列出匹配的标签

# 创建标签
git tag <tag-name>              # 轻量标签
git tag -a v1.0.0 -m "message"  # 附注标签
git tag -a v1.0.0 <commit>      # 给特定提交打标签

# 查看标签信息
git show <tag-name>

# 推送标签
git push origin <tag-name>
git push origin --tags     # 推送所有标签

# 删除标签
git tag -d <tag-name>                    # 删除本地标签
git push origin --delete <tag-name>      # 删除远程标签
git push origin :refs/tags/<tag-name>    # 删除远程标签（旧语法）

# 检出标签
git checkout <tag-name>
```

---

## 🔍 搜索

```bash
# 搜索内容
git grep "search-text"
git grep -n "search-text"  # 显示行号
git grep -i "search-text"  # 忽略大小写

# 搜索提交消息
git log --grep="keyword"

# 搜索代码修改
git log -S "function_name"  # 查找添加或删除该文本的提交
git log -G "pattern"        # 使用正则表达式
```

---

## 🧹 清理

```bash
# 查看哪些文件会被删除
git clean -n
git clean -n -d            # 包括目录

# 删除未跟踪的文件
git clean -f
git clean -fd              # 包括目录
git clean -fdx             # 包括被忽略的文件

# 清理远程分支引用
git remote prune origin
git fetch --prune
```

---

## 🆘 常见场景

### 场景 1: 开始新功能
```bash
git checkout develop
git pull origin develop
git checkout -b feature/new-feature
# 开发...
git add .
git commit -m "feat: add new feature"
git push origin feature/new-feature
```

### 场景 2: 同步主分支更新
```bash
git checkout develop
git pull origin develop
git checkout feature/my-feature
git merge develop
# 解决冲突（如果有）
git add .
git commit -m "merge: sync with develop"
```

### 场景 3: 修改上次提交
```bash
# 修改文件...
git add .
git commit --amend --no-edit
```

### 场景 4: 撤销最近的提交
```bash
# 保留修改
git reset --soft HEAD^

# 丢弃修改（危险！）
git reset --hard HEAD^
```

### 场景 5: 临时保存工作
```bash
git stash
git checkout other-branch
# 做其他事情...
git checkout original-branch
git stash pop
```

### 场景 6: 解决冲突
```bash
git merge branch-name
# 出现冲突...
# 手动编辑冲突文件
git add resolved-file
git commit -m "merge: resolve conflicts"
```

### 场景 7: 查看谁改了这行代码
```bash
git blame filename
git blame -L 10,20 filename  # 只看 10-20 行
```

---

## 💡 有用的别名

添加到 `~/.gitconfig` 的 `[alias]` 部分：

```ini
[alias]
    st = status
    co = checkout
    br = branch
    cm = commit
    cp = cherry-pick
    unstage = reset HEAD --
    last = log -1 HEAD
    visual = log --graph --oneline --all
    lg = log --graph --pretty=format:'%Cred%h%Creset -%C(yellow)%d%Creset %s %Cgreen(%cr) %C(bold blue)<%an>%Creset' --abbrev-commit
```

---

## 📖 提交消息规范

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type 类型
- **feat**: 新功能
- **fix**: 修复 bug
- **docs**: 文档
- **style**: 格式（不影响代码运行）
- **refactor**: 重构
- **perf**: 性能优化
- **test**: 测试
- **chore**: 构建/工具
- **ci**: CI 配置

### 示例
```bash
git commit -m "feat(model): add ResNet-50 implementation"
git commit -m "fix(training): correct learning rate decay"
git commit -m "docs: update installation instructions"
```

---

## 🔐 SSH 配置

```bash
# 生成 SSH 密钥
ssh-keygen -t rsa -b 4096 -C "your.email@example.com"

# 查看公钥
cat ~/.ssh/id_rsa.pub

# 测试连接
ssh -T git@github.com
```

---

## ⚙️ 全局配置推荐

```bash
# 彩色输出
git config --global color.ui auto

# 默认编辑器
git config --global core.editor vim

# 合并工具
git config --global merge.tool vimdiff

# 推送策略
git config --global push.default simple

# 自动换行（Windows）
git config --global core.autocrlf true

# 自动换行（Linux/Mac）
git config --global core.autocrlf input

# 忽略文件权限变化
git config --global core.filemode false
```

---

**💾 保存此速查卡以备不时之需！**

更多详细信息请查看：
- [QUICK_START.md](QUICK_START.md)
- [GIT_WORKFLOW.md](GIT_WORKFLOW.md)
