<div align="center">

# 🚦 Micro-V2X: Auction-Based Traffic Coordination System

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-ff4b4b)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active_Research-success)]()

<!-- Language Switcher -->
[![English](https://img.shields.io/badge/Language-English-gray)](README_EN.md)
[![Chinese](https://img.shields.io/badge/Language-中文-blue)](README.md)

---

> **A Human-in-the-loop simulation framework exploring Mechanism Design in multi-agent traffic systems. It visualizes the negotiation and coordination of autonomous vehicles at unsignalized intersections via Digital Twin technology.**

</div>

---

## 🌟 Key Features

*   **🧠 Multi-Agent Decision Making**: Models vehicles as independent rational agents aiming to minimize travel time under physical constraints, rather than relying on centralized heuristics.
*   **🏛️ Mechanism Design**: 
    *   **Baseline**: First-Come-First-Serve (FIFO) / Traffic Lights.
    *   **Proposed**: **Vickrey–Clarke–Groves (VCG) Auction**. Vehicles submit bids based on their "Value of Time" (VoT), and the intersection manager clears the market to maximize **Social Welfare**.
*   **📊 Real-time Digital Twin**: 
    *   High-fidelity visualization dashboard built with **Streamlit**.
    *   Real-time monitoring of key metrics: Average Network Velocity, Collision Rates, and Social Welfare accumulation.
    *   Optimized for **macOS Headless** execution with background physics solving.

---

## 🛠️ Visualization & Architecture

### Interactive Dashboard
The system allows real-time configuration of traffic density and simulation duration, providing immediate visual feedback on mechanism efficiency.

<div align="center">
  <!-- Replace with your GIF filename after generation -->
  <img src="micro_v2x_demo2.gif" width="100%" alt="Micro-V2X Simulation Demo">
</div>

---

## 🚀 Quick Start

### 1. Installation
```bash
git clone https://github.com/AdorableLake/Micro-V2X-Intersection.git
cd Micro-V2X-Intersection
pip install -r requirements.txt
```

### 2. Run Simulation
```bash
streamlit run app.py
```
*Note: The system automatically detects the OS. macOS users will run in 'Headless Mode' with dummy drivers, visualizing outputs strictly via the Web interface.*

---

## 👨‍💻 Author

- **Lake (AdorableLake)**
- 🎓 Dual-Master Candidate in Environmental Engineering @ **Georgia Tech & Tianjin University**
- 🎓 B.Eng in Industrial Design @ **Zhejiang Sci-Tech University**
- 🔬 **Research Interests**:
    - AI for Science (AI4S) & Embodied AI
    - Mechanism Design in Multi-Agent Systems
    - Human-Cyber-Physical Systems (HCPS)

> *I built this project to bridge the gap between Physical Systems (Traffic/Env) and Computational Economics, applying AI methodologies to solve complex resource allocation problems.*

---

## 📄 License
MIT License © 2025 AdorableLake
