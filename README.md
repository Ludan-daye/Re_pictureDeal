# Re_pictureDeal

> FLUX.1-dev 模型空间位置理解能力综合测试项目

## 📋 目录

- [项目简介](#项目简介)
- [测试分析报告](#测试分析报告)
- [快速开始](#快速开始)
- [测试设计](#测试设计)
- [项目结构](#项目结构)
- [使用说明](#使用说明)

## 📖 项目简介

本项目旨在系统性地测试 **FLUX.1-dev** 模型对图像中物体**空间位置关系**的理解和生成能力。通过 100 条精心设计的位置描述提示词，评估模型在处理复杂空间关系时的表现。

### 核心特性

- 🎯 **100 条测试用例**：覆盖多种空间位置关系场景
- 🎨 **批量自动化生成**：高效的图像生成流程
- 📊 **可视化报告**：HTML 图文对照分析报告
- 📝 **双语支持**：中英文提示词对照

## 📊 测试分析报告

**完整的 100 张图像测试分析与问题归纳：**

🔗 **[查看详细分析报告 (Notion)](https://www.notion.so/Picture-produce-2ba61f5aed5d80b6b2d2d80372f9f4f1)**

报告包含：
- ✅ 各类位置关系的生成效果评估
- ⚠️ 模型在空间理解上的常见问题
- 📈 不同场景类别的成功率统计
- 💡 改进建议与最佳实践

## 🚀 快速开始

### 环境要求

- Python 3.8+
- CUDA 支持的 NVIDIA GPU（推荐 16GB+ 显存）
- 约 20GB 磁盘空间（用于模型和输出）

### 安装

```bash
# 克隆仓库
git clone https://github.com/Ludan-daye/Re_pictureDeal.git
cd Re_pictureDeal

# 安装依赖
pip install -r requirements.txt

# 下载 FLUX.1-dev 模型
python download_flux.py
```

### 运行测试

```bash
# 1. 批量生成 100 张测试图像
python batch_generate.py

# 2. 生成可视化报告
python create_report.py

# 3. 查看报告
open outputs/position_test/report.html  # macOS/Linux
# 或
start outputs/position_test/report.html  # Windows
```

## 🔬 测试设计

### 模型配置

| 参数 | 值 |
|------|-----|
| 模型 | FLUX.1-dev (Black Forest Labs) |
| 推理步数 | 28 steps |
| Guidance Scale | 3.5 |
| 分辨率 | 1024×1024 |
| 随机种子 | 42 + prompt_id |

### 测试句子设计 (100条)

**句子来源**：高质量英文位置描述句子

**句子特点**：
- 每条包含 2-5 个物体的精确空间关系
- 使用方位词：left/right, front/behind, above/below, near/far
- 明确相对位置：slightly, directly, closer to, diagonally
- 覆盖多种场景：桌面、室内、户外、家具布置等

**分类覆盖**：
- 🔄 左右位置关系（left/right）
- ⬆️ 上下位置关系（above/below）
- 🎯 前后深度关系（front/behind）
- 📏 距离与角度（near/far, diagonal）
- 🌐 复杂多物体定位

### 数据格式

```json
{
  "id": 1,
  "category": "left_right",
  "prompt_en": "English description...",
  "prompt_zh": "中文描述..."
}
```

## 📁 项目结构

```
Re_pictureDeal/
├── README.md                      # 项目文档
├── requirements.txt               # Python 依赖
├── prompts_100_provided.json      # 100 条测试提示词
├── batch_generate.py              # 批量图像生成
├── create_report.py               # HTML 报告生成
├── generate_image.py              # 单图生成测试
├── generate_prompts.py            # 提示词生成工具
├── generate_complex_prompts.py    # 复杂提示词生成
├── text2image.py                  # 文生图核心模块
├── download_flux.py               # FLUX 模型下载
├── download_model.py              # 通用模型下载
├── test_flux.py                   # FLUX 测试脚本
├── check_progress.sh              # 进度检查
├── models/                        # 模型文件目录
│   └── flux-dev/                  # FLUX.1-dev 模型
└── outputs/                       # 输出目录
    └── position_test/             # 测试结果
        ├── 001_left_right.png     # 生成图片
        ├── 002_left_right.png
        ├── ...
        ├── 100_complex.png
        ├── results.json           # 生成结果数据
        └── report.html            # 可视化报告
```

## 📚 使用说明

### 批量生成图像

```bash
python batch_generate.py
```

- 读取 `prompts_100_provided.json`
- 逐条生成 1024×1024 图像
- 保存到 `outputs/position_test/`
- 预计耗时：~1.5 小时（单张约 55 秒）

### 生成分析报告

```bash
python create_report.py
```

生成包含以下内容的 HTML 报告：
- 📸 所有生成图像展示
- 📝 中英文提示词对照
- 🏷️ 场景分类标签
- 📊 测试概览信息

### 单张测试

```bash
python generate_image.py
```

用于快速测试单个提示词的生成效果。

### 检查生成进度

```bash
bash check_progress.sh
```

实时查看批量生成的进度和状态。

## 🛠️ 技术栈

- **深度学习框架**: PyTorch 2.0+
- **图像生成库**: Diffusers 0.30+
- **模型加载**: Transformers 4.40+
- **加速库**: Accelerate 0.25+
- **模型格式**: SafeTensors

## ⏱️ 性能指标

| 指标 | 数值 |
|------|------|
| 单张生成时间 | ~55 秒 |
| 100 张总时间 | ~1.5 小时 |
| 显存占用 | ~16 GB |
| 输出大小 | ~5 MB/张 |

## 📅 更新日志

- **2024-11-29**: 项目初始化，完成 100 条测试用例设计
- **2024-11-30**: 添加测试分析报告链接

## 📄 许可证

MIT License

## 👤 作者

Ludan-daye

## 🔗 相关链接

- [FLUX.1-dev 模型](https://huggingface.co/black-forest-labs/FLUX.1-dev)
- [测试分析报告](https://www.notion.so/Picture-produce-2ba61f5aed5d80b6b2d2d80372f9f4f1)
- [项目仓库](https://github.com/Ludan-daye/Re_pictureDeal)
