<div align="center">

<img src="assets/research-banner.svg" width="100%" alt="DeZhi Research — Learning across graphs, domains and time"/>

<br/>

**Graduate Student · AI & Graph Learning · Open-source Research**

[![Graph Learning](https://img.shields.io/badge/Graph%20Learning-0F766E?style=flat-square)](#research-interests)
[![Domain Adaptation](https://img.shields.io/badge/Domain%20Adaptation-2563EB?style=flat-square)](#research-interests)
[![Temporal Graphs](https://img.shields.io/badge/Temporal%20Graphs-6366F1?style=flat-square)](#research-interests)
[![GitHub followers](https://img.shields.io/github/followers/dezhi-research?style=flat-square&logo=github&label=GitHub%20followers&color=334155)](https://github.com/dezhi-research?tab=followers)

[Research Interests](#research-interests) · [Selected Projects](#selected-projects) · [Technical Toolkit](#technical-toolkit) · [中文简介](#中文简介)

</div>

## About

I am a graduate student exploring **graph representation learning and transfer across distributions**. I am particularly interested in how graph models can learn useful representations across different domains and evolving graph structures.

I build open-source research tools, reproduce published methods, and work toward experiments that are **transparent, reproducible and scientifically grounded**.

## Research Interests

| Research direction | Questions I explore |
| :--- | :--- |
| **Graph Neural Networks** | How can graph structure and node features inform robust representations? |
| **Graph Domain Adaptation** | How can we transfer knowledge across graphs when their distributions differ? |
| **Cross-Domain Recommendation** | How can we share preferences across domains while limiting negative transfer? |
| **Temporal Graph Learning** | How can we model evolving relationships and evaluate link prediction without temporal leakage? |

## Selected Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/dezhi-research/GraphShift-Lab">GraphShift-Lab</a></h3>
      <p><strong>Interactive graph distribution shift laboratory</strong></p>
      <p>Explore controlled shifts, graph adaptation, and temporal link prediction through reproducible CPU-first experiments.</p>
      <p><a href="https://github.com/dezhi-research/GraphShift-Lab"><img src="https://img.shields.io/github/stars/dezhi-research/GraphShift-Lab?style=flat-square&logo=github&color=0F766E&label=Stars" alt="GraphShift-Lab stars"/></a> <a href="https://github.com/dezhi-research/GraphShift-Lab/releases"><img src="https://img.shields.io/github/v/release/dezhi-research/GraphShift-Lab?style=flat-square&color=0F766E" alt="Latest release"/></a></p>
      <p><a href="https://github.com/dezhi-research/GraphShift-Lab"><strong>Explore the project →</strong></a></p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/dezhi-research/ResearchGraph-AI-Public">ResearchGraph AI</a></h3>
      <p><strong>Explainable research discovery workbench</strong></p>
      <p>Turn arXiv papers into ranked reading lists, understand relevance through transparent scoring, and explore research topic connections.</p>
      <p><a href="https://github.com/dezhi-research/ResearchGraph-AI-Public"><img src="https://img.shields.io/github/stars/dezhi-research/ResearchGraph-AI-Public?style=flat-square&logo=github&color=2563EB&label=Stars" alt="ResearchGraph AI stars"/></a> <img src="https://img.shields.io/badge/Research%20Tools-2563EB?style=flat-square" alt="Research Tools"/></p>
      <p><a href="https://github.com/dezhi-research/ResearchGraph-AI-Public"><strong>Explore the project →</strong></a></p>
    </td>
  </tr>
  <tr>
    <td colspan="2">
      <h3><a href="https://github.com/dezhi-research/pygda">PyGDA · Fork &amp; Model Reproduction</a></h3>
      <p>Research and implementation work with <a href="https://github.com/pygda-team/pygda">PyGDA</a>, an open-source graph domain adaptation library. My focus is model reproduction, integration, benchmarking and reproducibility.</p>
      <a href="https://github.com/dezhi-research/pygda"><strong>View my fork →</strong></a> · <a href="https://github.com/pygda-team/pygda">Upstream project</a>
    </td>
  </tr>
</table>

## Technical Toolkit

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=c%2B%2B&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![PyG](https://img.shields.io/badge/PyTorch%20Geometric-3C2179?style=for-the-badge&logo=pyg&logoColor=white)

![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-334155?style=for-the-badge&logo=linux&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)

</div>

## Research Practice

```mermaid
flowchart LR
    P["Research question"] --> L["Paper & code review"]
    L --> R["Reproducible baseline"]
    R --> D["Diagnosis & ablation"]
    D --> V["Evaluate & document"]
    V --> P
```

- **Read critically:** understand assumptions, methods and evidence.
- **Reproduce faithfully:** align data splits, baselines, seeds and metrics.
- **Investigate failures:** examine distribution shift, negative transfer and leakage.
- **Share transparently:** document limitations alongside results.

## Open-source Activity

[![GraphShift-Lab last commit](https://img.shields.io/github/last-commit/dezhi-research/GraphShift-Lab?style=flat-square&label=GraphShift-Lab%20updated&color=0F766E)](https://github.com/dezhi-research/GraphShift-Lab/commits/main/)
[![ResearchGraph AI last commit](https://img.shields.io/github/last-commit/dezhi-research/ResearchGraph-AI-Public?style=flat-square&label=ResearchGraph%20AI%20updated&color=2563EB)](https://github.com/dezhi-research/ResearchGraph-AI-Public/commits/main/)

[Browse my repositories](https://github.com/dezhi-research?tab=repositories) · [View contribution activity](https://github.com/dezhi-research)

I value experiments that teach us something, including when a proposed method does not outperform a simple baseline.

## 中文简介

我是人工智能方向的研究生，主要关注图神经网络、图域适应、跨域推荐系统和动态图学习。我的研究兴趣是跨域知识迁移、图分布偏移下的鲁棒表示学习，以及时序图上的链接预测。

我希望通过论文复现、开源工程和可重复的实验逐步构建自己的研究能力。

<div align="center">

---

<sub>DeZhi Research · Learning through research, contributing through open source.</sub>

</div>
