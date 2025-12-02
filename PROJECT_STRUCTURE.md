# 项目结构说明

本文档详细说明了项目的目录结构和各文件的用途。

## 📁 完整目录结构

```
git_test/
├── .git/                          # Git 仓库数据（自动生成）
├── .github/                       # GitHub 配置
│   ├── ISSUE_TEMPLATE/           # Issue 模板
│   │   ├── bug_report.md        # Bug 报告模板
│   │   └── feature_request.md   # 功能请求模板
│   └── PULL_REQUEST_TEMPLATE.md # PR 模板
├── .git-hooks/                    # Git Hooks 脚本
│   ├── pre-commit               # 提交前检查
│   ├── commit-msg               # 提交信息检查
│   └── README.md                # Hooks 安装说明
├── src/                           # 源代码目录
│   ├── __init__.py              # 包初始化
│   ├── models/                  # 模型定义
│   │   └── cnn_model.py        # CNN 模型实现
│   ├── data/                    # 数据处理
│   │   └── dataloader.py       # 数据加载器
│   ├── training/                # 训练相关
│   │   └── train.py            # 训练脚本
│   ├── evaluation/              # 评估相关
│   └── utils/                   # 工具函数
│       ├── __init__.py         # 工具包初始化
│       ├── logger.py           # 日志配置
│       └── metrics.py          # 评估指标
├── data/                          # 数据目录
│   ├── raw/                     # 原始数据
│   │   └── .gitkeep            # 保持目录
│   └── processed/               # 处理后的数据
│       └── .gitkeep            # 保持目录
├── models/                        # 模型保存目录
│   └── saved_models/            # 训练好的模型
│       └── .gitkeep            # 保持目录
├── configs/                       # 配置文件
│   └── default_config.yaml     # 默认训练配置
├── tests/                         # 测试代码
│   └── test_basic.py           # 基础测试
├── notebooks/                     # Jupyter notebooks
├── logs/                          # 训练日志
│   └── .gitkeep                # 保持目录
├── checkpoints/                   # 模型检查点
│   └── .gitkeep                # 保持目录
├── .gitignore                     # Git 忽略文件配置
├── .gitmessage                    # Git 提交消息模板
├── requirements.txt               # Python 依赖
├── README.md                      # 项目说明
├── GIT_WORKFLOW.md               # Git 工作流教程
├── QUICK_START.md                # 快速开始指南
├── CONTRIBUTING.md               # 贡献指南
└── PROJECT_STRUCTURE.md          # 本文件
```

## 📝 目录说明

### 核心代码目录

#### `src/` - 源代码
所有 Python 源代码都放在这里，按功能模块组织：

- **`models/`**: 神经网络模型定义
  - 包含各种深度学习模型架构
  - 示例：CNN, ResNet, Transformer 等

- **`data/`**: 数据处理模块
  - 数据加载器
  - 数据预处理
  - 数据增强

- **`training/`**: 训练相关
  - 训练主脚本
  - 训练器类
  - 训练循环逻辑

- **`evaluation/`**: 评估模块
  - 模型评估脚本
  - 性能分析工具

- **`utils/`**: 工具函数
  - 日志配置
  - 评估指标计算
  - 可视化工具
  - 其他辅助函数

### 数据和模型目录

#### `data/` - 数据目录
存放训练和测试数据：

- **`raw/`**: 原始数据（不应提交到 Git）
- **`processed/`**: 预处理后的数据（不应提交到 Git）

> 注意：`.gitkeep` 文件用于保持空目录在 Git 中的存在

#### `models/` - 模型文件
存放训练好的模型权重：

- **`saved_models/`**: 最终训练好的模型（不应提交到 Git）

#### `checkpoints/` - 检查点
存放训练过程中的模型检查点（不应提交到 Git）

#### `logs/` - 日志文件
存放训练日志和 TensorBoard 日志（不应提交到 Git）

### 配置和文档

#### `configs/` - 配置文件
存放各种配置文件：

- **`default_config.yaml`**: 默认训练配置
- 可以添加不同实验的配置文件

#### `notebooks/` - Jupyter Notebooks
用于数据探索、可视化和实验：

- 数据分析 notebooks
- 模型可视化 notebooks
- 实验记录 notebooks

#### `tests/` - 测试代码
单元测试和集成测试：

- 使用 pytest 框架
- 测试各个模块的功能

### Git 相关

#### `.gitignore`
指定 Git 应该忽略的文件和目录：

- Python 缓存文件
- 虚拟环境
- 数据文件
- 模型文件
- 日志文件
- IDE 配置

#### `.gitmessage`
Git 提交消息模板：

- 提供提交消息的标准格式
- 帮助遵循 Conventional Commits

#### `.git-hooks/`
Git Hooks 脚本：

- **`pre-commit`**: 提交前自动格式化和检查代码
- **`commit-msg`**: 检查提交消息格式

#### `.github/`
GitHub 特定配置：

- **Issue 模板**: 标准化问题报告
- **PR 模板**: 标准化 Pull Request 描述

### 文档文件

#### `README.md`
项目主要说明文档：

- 项目介绍
- 安装说明
- 使用方法
- 快速开始

#### `GIT_WORKFLOW.md`
详细的 Git 工作流教程：

- Git 基础配置
- 分支管理策略
- 日常开发流程
- 提交规范
- 冲突解决

#### `QUICK_START.md`
快速开始指南：

- 新手友好的简化教程
- 常用命令速查
- 开发流程概览

#### `CONTRIBUTING.md`
贡献指南：

- 如何贡献代码
- 代码规范
- 开发环境设置

#### `requirements.txt`
Python 依赖列表：

- PyTorch 及深度学习框架
- 数据处理库
- 可视化工具
- 开发工具

## 🔧 文件命名规范

### Python 文件
- 使用小写字母和下划线：`data_loader.py`
- 类名使用驼峰命名：`SimpleCNN`
- 函数和变量使用小写下划线：`get_model()`

### 配置文件
- YAML 配置：`config_name.yaml`
- 使用描述性名称：`training_config.yaml`

### 文档文件
- 使用大写：`README.md`
- 使用下划线或连字符：`GIT_WORKFLOW.md` 或 `git-workflow.md`

## 📦 模块化原则

1. **单一职责**: 每个模块/文件只负责一个功能
2. **高内聚**: 相关功能放在一起
3. **低耦合**: 模块之间依赖最小化
4. **可重用**: 代码可以在不同项目中重用

## 🚀 扩展项目结构

随着项目发展，可以添加：

```
git_test/
├── scripts/                       # 实用脚本
│   ├── download_data.py         # 下载数据脚本
│   ├── preprocess.py            # 预处理脚本
│   └── visualize_results.py     # 可视化结果
├── docs/                          # 详细文档
│   ├── api/                     # API 文档
│   ├── tutorials/               # 教程
│   └── papers/                  # 相关论文
├── experiments/                   # 实验记录
│   └── experiment_notes.md      # 实验笔记
└── deployment/                    # 部署相关
    ├── Dockerfile               # Docker 配置
    └── serve_model.py           # 模型服务脚本
```

## 💡 最佳实践

1. **保持结构清晰**: 新文件应该放在合适的目录
2. **及时更新文档**: 添加新功能时更新相关文档
3. **遵循命名规范**: 保持一致的文件和目录命名
4. **使用 .gitkeep**: 保持空目录在版本控制中
5. **不提交临时文件**: 确保 .gitignore 配置正确

---

**需要添加新目录或文件？** 确保它符合项目的组织原则，并更新本文档。
