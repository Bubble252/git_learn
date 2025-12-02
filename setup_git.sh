#!/bin/bash

# Git 项目初始化脚本
# 这个脚本会帮助你快速设置 Git 仓库和相关配置

set -e  # 遇到错误立即退出

echo "================================================"
echo "   深度学习项目 Git 初始化脚本"
echo "================================================"
echo ""

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 检查是否已经初始化
if [ -d ".git" ]; then
    echo -e "${YELLOW}⚠️  检测到 .git 目录已存在${NC}"
    read -p "是否要重新初始化？这将删除现有的 Git 历史 (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf .git
        echo -e "${GREEN}✅ 已删除现有 .git 目录${NC}"
    else
        echo -e "${BLUE}ℹ️  保持现有 Git 配置${NC}"
        exit 0
    fi
fi

# 1. 检查 Git 是否安装
echo -e "${BLUE}📋 步骤 1/7: 检查 Git 安装...${NC}"
if ! command -v git &> /dev/null; then
    echo -e "${RED}❌ Git 未安装！${NC}"
    echo "请先安装 Git:"
    echo "  Ubuntu/Debian: sudo apt-get install git"
    echo "  CentOS/RHEL:  sudo yum install git"
    echo "  macOS:        brew install git"
    exit 1
fi
echo -e "${GREEN}✅ Git 已安装: $(git --version)${NC}"
echo ""

# 2. 配置 Git 用户信息
echo -e "${BLUE}📋 步骤 2/7: 配置 Git 用户信息...${NC}"
read -p "请输入你的名字 (例如: Zhang San): " user_name
read -p "请输入你的邮箱 (例如: zhangsan@example.com): " user_email

git config --global user.name "$user_name"
git config --global user.email "$user_email"
echo -e "${GREEN}✅ Git 用户信息已配置${NC}"
echo ""

# 3. 配置 Git 别名和编辑器
echo -e "${BLUE}📋 步骤 3/7: 配置 Git 别名和设置...${NC}"
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.cm commit
git config --global alias.lg "log --graph --pretty=format:'%Cred%h%Creset -%C(yellow)%d%Creset %s %Cgreen(%cr) %C(bold blue)<%an>%Creset' --abbrev-commit"
git config --global core.editor vim
echo -e "${GREEN}✅ Git 别名和设置已配置${NC}"
echo ""

# 4. 初始化 Git 仓库
echo -e "${BLUE}📋 步骤 4/7: 初始化 Git 仓库...${NC}"
git init
echo -e "${GREEN}✅ Git 仓库已初始化${NC}"
echo ""

# 5. 配置提交模板和 Hooks
echo -e "${BLUE}📋 步骤 5/7: 配置提交模板和 Git Hooks...${NC}"
git config commit.template .gitmessage
git config core.hooksPath .git-hooks
chmod +x .git-hooks/* 2>/dev/null || true
echo -e "${GREEN}✅ 提交模板和 Hooks 已配置${NC}"
echo ""

# 6. 创建初始提交
echo -e "${BLUE}📋 步骤 6/7: 创建初始提交...${NC}"
git add .
git commit -m "chore: initial project setup with ML pipeline structure

- Add project directory structure
- Add Git workflow documentation
- Add configuration files and templates
- Add example deep learning code
- Configure Git hooks and commit templates"
echo -e "${GREEN}✅ 初始提交已创建${NC}"
echo ""

# 7. 创建 develop 分支
echo -e "${BLUE}📋 步骤 7/7: 创建 develop 分支...${NC}"
git checkout -b develop
git checkout main 2>/dev/null || git checkout master 2>/dev/null || true
echo -e "${GREEN}✅ develop 分支已创建${NC}"
echo ""

# 询问是否连接远程仓库
echo -e "${YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}是否要连接到远程 Git 仓库？${NC}"
read -p "输入远程仓库 URL (留空跳过): " remote_url

if [ -n "$remote_url" ]; then
    echo -e "${BLUE}正在添加远程仓库...${NC}"
    git remote add origin "$remote_url"
    echo -e "${GREEN}✅ 远程仓库已添加${NC}"
    
    read -p "是否立即推送到远程？(y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo -e "${BLUE}推送 main 分支...${NC}"
        git push -u origin main 2>/dev/null || git push -u origin master 2>/dev/null || true
        echo -e "${BLUE}推送 develop 分支...${NC}"
        git push -u origin develop
        echo -e "${GREEN}✅ 代码已推送到远程仓库${NC}"
    fi
fi
echo ""

# 显示完成信息
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}🎉 Git 初始化完成！${NC}"
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "${BLUE}📚 接下来你可以：${NC}"
echo "  1. 阅读 START_HERE.md 了解完整学习路径"
echo "  2. 阅读 QUICK_START.md 学习日常使用"
echo "  3. 阅读 GIT_WORKFLOW.md 深入学习 Git 工作流"
echo ""
echo -e "${BLUE}📊 当前 Git 状态：${NC}"
git status
echo ""
echo -e "${BLUE}🌿 当前分支：${NC}"
git branch
echo ""
echo -e "${YELLOW}💡 提示：使用 'git lg' 查看美化的提交历史${NC}"
echo ""
