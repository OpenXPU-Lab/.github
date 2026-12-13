# OpenXPU-Lab · Open Accelerator Infrastructure

[English](README.md)

我们从昆仑 KL1 和 K200 出发，开发开放的加速器软件基础设施。旗舰项目 **[K2RT](https://github.com/OpenXPU-Lab/K2RT)** 为应用提供统一的计算规划、张量放置与同卡双物理域调度接口。

## 项目导航

| 目标 | 项目 | 入口 |
|---|---|---|
| 开发应用或接入算子 | [K2RT](https://github.com/OpenXPU-Lab/K2RT) | [主机环境](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/install.md) · [v0.8.0-rc.1](https://github.com/OpenXPU-Lab/K2RT/releases/tag/v0.8.0-rc.1) |
| 构建 Linux 驱动或研究同卡互连 | [kunlun-kl1-driver](https://github.com/OpenXPU-Lab/kunlun-kl1-driver) | [构建与复现](https://github.com/OpenXPU-Lab/kunlun-kl1-driver/blob/main/REPRODUCE.md) · [v0.1.1](https://github.com/OpenXPU-Lab/kunlun-kl1-driver/releases/tag/v0.1.1) |
| 对比硬件与框架实测 | [研究索引](https://github.com/OpenXPU-Lab/.github/blob/main/research/k2rt-status.md) | [社区研究](https://github.com/OpenXPU-Lab/.github/blob/main/research/kl1-community.md) · [GGML 与 vLLM 历史](https://github.com/OpenXPU-Lab/.github/blob/main/research/historical-evidence.md) |

## 技术分工

```mermaid
flowchart TD
  A[Applications and framework adapters] --> B[K2RT compiler and planner]
  B --> C[Runtime and compute providers]
  C --> D[KL1 Linux driver]
  D --> E[K200 · PD0 and PD1]
```

K2RT 选择计算内核并调度数据搬移。独立维护的驱动负责设备访问与传输完成。KL1 研究覆盖原生矩阵内核、HBM 与 L3 显式放置和同卡 SSE-DMA。

## 复现实测

在一张 K200 上，双向同时各传输 128 MiB，三轮合计带宽中位数为 **107.53 GB/s**。在本仓库根目录运行 `python3 research/verify-fabric.py` 即可复算[公开样本](https://github.com/OpenXPU-Lab/.github/blob/main/research/fabric128.csv)。应用实例见[单卡双请求 SD1.5](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/sd15-full13.md)。

## 参与开发

可以从 [K2RT 示例](https://github.com/OpenXPU-Lab/K2RT/tree/main/examples)、最小复现或测量勘误入手。[向 K2RT 提交贡献](https://github.com/OpenXPU-Lab/K2RT/blob/main/CONTRIBUTING.md)时写明版本、形状和预期结果。
