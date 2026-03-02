# Basic_Network (Personal Learning & Reproduction)

> **⚠️ Disclaimer / 声明**
>
> This repository is a fork of [colorfulandcjy0806/Basic_Network](https://github.com/colorfulandcjy0806/Basic_Network).
>
> 本项目 Fork 自原作者 **colorfulandcjy0806** 的 `Basic_Network` 仓库，仅用于个人学习、代码复现与笔记记录。
> 所有的原始代码、架构设计与版权均归原作者所有。
>
> This repo is used for personal learning notes and code reproduction. All original code rights belong to the original authors.

## 📚 学习目标与路线 (Learning Path)

本项目主要用于记录我在计算机视觉领域的学习过程，通过复现经典网络结构来加深对深度学习原理的理解。

### 📝 学习笔记 (My Notes)
我在 `note/` 目录下记录了详细的学习笔记、公式推导以及实验心得：

- **Classification (图像分类)**
  - [x] **Vision Transformer (ViT)**: [`note/classification-models/CV/MyViT.ipynb`](note/classification-models/CV/MyViT.ipynb)
    - 深入剖析 Patch Embedding 与 Multi-Head Self-Attention 机制。
    - 详细注释了 `VisionTransformer.py` 中的维度变换过程。
  - [x] **DenseNet**: [`note/classification-models/CV/MyDenseNet.ipynb`](note/classification-models/CV/MyDenseNet.ipynb)
    - 理解 Dense Block 的特征重用与连接方式。
  - [ ] **ResNet**: [`note/classification-models/CV/MyResNet.ipynb`](note/classification-models/CV/MyResNet.ipynb) (In Progress)

### 🛠️ 修改记录 (Changelog)
在此记录我对源代码所做的修改（如添加注释、修复 Bug 或调整参数）：

- **VisionTransformer.py**: 添加了详细的中文注释，解释了 MSA 模块的 QKV 变换与 Attention Score 计算。
- **README.md**: 更新了项目说明，添加了 Fork 声明与个人学习板块。
- **Environment**: 针对本地环境调整了部分依赖版本。

---

## 🌟 原项目介绍 (Original Project Introduction)

*(Below is the introduction from the original repository)*

**Basic_Network** is a repository for replicating classic deep learning architectures in the computer vision realm. From image classification to object detection and segmentation, we’ve got it all covered. Our mission is to make state-of-the-art deep learning accessible, understandable, and functional for researchers and developers alike.

### 🌈 Features (核心功能)

- **Classic Network Replications**: PyTorch implementations of iconic networks like ResNet and ViT.
- **Multitask Learning**: Includes object detection and image segmentation.
- **Clean Code**: Crafted for clarity and maintainability, complete with detailed annotations.
- **Performance Benchmarks**: Comparative performance metrics across standard datasets.

### 📂 Project Structure (项目结构)

Dive into each domain with comprehensive guides and examples:

- **Classification**: `classification-models/` - Pinpoint accuracy in image classification.
- **Detection**: `detection-models/` - Detect and precisely locate objects.
- **Segmentation**: `segmentation-models/` - Distinguish between different segments of an image.

## 🚀 Getting Started

Ensure you have Python and PyTorch installed before you begin.

```bash
# Clone this repository
git clone <your-repo-url>
cd Basic_Network

# Install dependencies
pip install torch torchvision
```

## 🤝 Acknowledgements

Special thanks to [colorfulandcjy0806](https://github.com/colorfulandcjy0806) for providing such a comprehensive collection of network implementations.

## 📄 License

Distributed under the Apache License 2.0 License. See `LICENSE` for more information.

