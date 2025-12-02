# 深度学习项目模板

这是一个标准的深度学习项目模板，采用规范的Git工作流进行团队协作。

## 🚀 快速开始

### 第一次使用？

**👉 请阅读: [START_HERE.md](START_HERE.md)**

这个文档会引导你完成从零开始的 Git 学习和项目管理。

### 自动初始化（推荐）

```bash
# 运行自动初始化脚本
./setup_git.sh
```

### 手动初始化

```bash
# 1. 初始化 Git
git init

# 2. 配置用户信息
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# 3. 创建初始提交
git add .
git commit -m "chore: initial project setup"
```

详细步骤请查看：[QUICK_START.md](QUICK_START.md)

## 项目结构

```
git_test/
├── src/                    # 源代码目录
│   ├── models/            # 模型定义
│   ├── data/              # 数据处理
│   ├── training/          # 训练脚本
│   ├── evaluation/        # 评估脚本
│   └── utils/             # 工具函数
├── data/                   # 数据目录
│   ├── raw/               # 原始数据
│   └── processed/         # 处理后的数据
├── models/                 # 保存的模型
│   └── saved_models/      # 训练好的模型文件
├── configs/                # 配置文件
├── tests/                  # 测试代码
├── notebooks/              # Jupyter notebooks
├── logs/                   # 训练日志
├── checkpoints/            # 模型检查点
├── .gitignore             # Git忽略文件
├── requirements.txt        # Python依赖
└── README.md              # 项目说明
```

## 快速开始

### 1. 克隆项目

```bash
git clone <repository-url>
cd git_test
```

### 2. 创建虚拟环境

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 运行训练

```bash
python src/training/train.py --config configs/default_config.yaml
```

## 📚 文档导航

- **[START_HERE.md](START_HERE.md)** - 📖 新手必读！完整的学习路径和文档索引
- **[QUICK_START.md](QUICK_START.md)** - ⚡ 快速上手指南
- **[GIT_WORKFLOW.md](GIT_WORKFLOW.md)** - 🔄 详细的 Git 工作流教程
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - 📁 项目结构说明
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - 🤝 贡献指南

## 开发规范

1. **分支命名**: feature/xxx, bugfix/xxx, hotfix/xxx
2. **提交信息**: 遵循 Conventional Commits 规范
3. **代码风格**: 使用 black 和 isort 进行代码格式化

## 贡献指南

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 许可证

MIT License
