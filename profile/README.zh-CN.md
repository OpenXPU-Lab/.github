# OpenXPU-Lab · Open Accelerator Infrastructure

[English](README.md)

OpenXPU-Lab 开发开放的加速器运行时、编译器和设备软件。我们从昆仑 KL1 和 K200 起步，希望把适配一款加速器所需的基础工作做成多个应用可以复用的软件，从描述张量布局到核对设备命令的执行结果。

## 为什么从一张卡开始

一张 K200 有两个物理域，各自管理存储和执行资源。同一次矩阵计算可以在一个域内完成，也可以拆给两个域并行执行。拆分带来的收益取决于额外搬运输入的成本。对另一类应用，把两个独立请求分别交给两个域，可能更有利于吞吐。

这些选择经常散落在模型代码里。我们把它们放到编译器与运行时中，让开发者能替换内核、对照调度方案，追踪计算、搬移和等待各自的成本。工作负载从语言模型换成图像流水线时，这套方法仍然适用。

## 软件体系

旗舰项目 [K2RT](https://github.com/OpenXPU-Lab/K2RT) 是通用计算平台。编译器和调度器把计算图映射到各个 Provider 提供的实现，Rust 运行时通过版本化 C 接口管理缓冲区、队列和完成状态。

```mermaid
flowchart TD
  A[应用与框架适配层] --> B[K2RT 编译器与调度器]
  B --> C[K2RT 运行时与 Provider]
  C -->|原生 KL1 程序| X[原厂 XRE 运行时]
  C -->|原厂算子| M[XDNN 算子库]
  M --> X
  X --> D[兼容的原厂 Linux 驱动]
  P[kunlun-kl1-driver] -. 可选的板内 SSE-DMA 扩展 .-> D
  D --> K[K200 · 双物理域 PD0 与 PD1]
```

KL1 实机路径使用兼容的原厂 Linux 驱动和 XRE。调用原厂算子的 Provider 还会用到 XDNN。我们独立维护 [kunlun-kl1-driver](https://github.com/OpenXPU-Lab/kunlun-kl1-driver)，供开发者研究板内 SSE-DMA 与传输完成机制。K2RT 可在未安装这套补丁的环境中运行。

## 研究方向

- **如何为请求选择实现？** 在相同布局和精度要求下比较[原生矩阵内核与已有算子库](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/math-reuse13.md)。
- **哪些数据值得驻留？** 研究[权重共享](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/shared17.md)、激活复用，以及 HBM 与显式管理的 L3 之间的数据放置。
- **跨域通信何时有收益？** 从两个缓冲区的复制追踪到[整图执行](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/flow16.md)，把同步和结果核验纳入比较。
- **调度怎样影响应用？** 对照[两个独立图像生成请求](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/sd15-full13.md)在同一张卡上的两种调度方案。

[平台技术状态](https://github.com/OpenXPU-Lab/.github/blob/main/research/k2rt-status.md)串联当前主线、[社区研究](https://github.com/OpenXPU-Lab/.github/blob/main/research/kl1-community.md)与 [GGML、vLLM 历史实验](https://github.com/OpenXPU-Lab/.github/blob/main/research/historical-evidence.md)。

## 参与开发

可以先在 CPU 上[构建 K2RT](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/install.md)，或在专用环境中按[驱动复现流程](https://github.com/OpenXPU-Lab/kunlun-kl1-driver/blob/main/REPRODUCE.md)验证传输。第一次参与可以从增加一个算子形状测试、补充一条框架接入路径或换一组输入复现实测开始。[提交贡献](https://github.com/OpenXPU-Lab/.github/blob/main/CONTRIBUTING.md)时请附版本、输入和预期输出。

[K2RT v0.8.0-rc.1](https://github.com/OpenXPU-Lab/K2RT/releases/tag/v0.8.0-rc.1) · [kunlun-kl1-driver v0.1.1](https://github.com/OpenXPU-Lab/kunlun-kl1-driver/releases/tag/v0.1.1)
