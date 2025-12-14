<div align="center">

# 🚦 Micro-V2X: 基于竞价机制的多智能体交通协同系统

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-ff4b4b)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active_Research-success)]()

<!-- 语言切换按钮 -->
[![English](https://img.shields.io/badge/Language-English-blue)](README_EN.md)
[![中文](https://img.shields.io/badge/Language-中文-gray)](README.md)

---

> **这是一个融合多智能体强化学习 (MARL) 与微观经济学机制设计的交通仿真框架。旨在通过“人机回环 (Human-in-the-loop)”的数字孪生界面，探索自动驾驶车辆在无信号路口的博弈与协作机制。**

</div>

---

## 🌟 核心亮点 (Core Features)

*   **🧠 多智能体决策 (Multi-Agent Decision)**: 摒弃传统的中央控制，模拟每辆车作为独立的理性智能体，在能量约束下最小化自身通行时间。
*   **🏛️ 机制设计 (Mechanism Design)**: 
    *   **基准**: 先到先得 (FIFO) / 传统红绿灯。
    *   **创新**: 引入 **VCG 拍卖机制 (Vickrey–Clarke–Groves)**。车辆基于“时间价值 (VoT)”进行虚拟出价，路口管理者通过市场出清算法最大化**社会总福利 (Social Welfare)**。
*   **📊 实时数字孪生 (Digital Twin)**: 
    *   基于 **Streamlit** 构建的高保真可视化仪表盘。
    *   实时监控关键指标：平均车速、碰撞率、社会福利累计曲线。
    *   支持 **macOS Headless** 模式下的后台物理引擎解算。

---

## 🛠️ 系统架构与可视化

### 交互式控制面板
系统支持实时调整车流密度 (Traffic Density) 与仿真步长，直观展示不同策略下的路口通行效率。

<div align="center">
  <!-- 请在生成GIF后替换此处的文件名 -->
  <img src="micro_v2x_demo2.gif" width="100%" alt="Micro-V2X Simulation Demo">
</div>

---

## 🚀 快速开始 (Quick Start)

### 1. 安装依赖
```bash
git clone https://github.com/AdorableLake/Micro-V2X-Intersection.git
cd Micro-V2X-Intersection
pip install -r requirements.txt
```

### 2. 启动仿真系统
```bash
streamlit run app.py
```
*注：系统会自动检测操作系统。macOS 用户将自动运行在 Headless 模式下（无弹窗），通过 Web 界面进行监控。*

---

## 👨‍💻 作者

- **Lake (AdorableLake)**
- 🎓 天津大学 & 佐治亚理工学院环境工程双硕士 (Dual-Master)
- 🎓 浙江理工大学工业设计学士
- 🔬 **研究兴趣**：
    - AI for Science (AI4S) & Embodied AI (具身智能)
    - Mechanism Design in Multi-Agent Systems (多智能体机制设计)
    - Human-Cyber-Physical Systems (HCPS)

> *本项目旨在搭建物理世界（交通/环境）与计算经济学之间的桥梁，探索解决大规模资源分配问题的 AI 范式。*

---

## 📄 版权说明
MIT License © 2025 AdorableLake


