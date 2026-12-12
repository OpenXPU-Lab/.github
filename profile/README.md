# OpenXPU-Lab

**Open accelerator infrastructure, starting with Kunlun KL1.**
**开放加速器基础设施，从昆仑 KL1 开始。**

K2RT is the flagship general-purpose compute platform. It brings a resource-owning runtime, a compiler and native math kernels together behind explicit memory, numerical and execution contracts. The first hardware target is the KL1 K200, with two separately addressed physical domains on one card.

K2RT 是旗舰通用计算平台。它连接资源所有权、图编译、原生数学、多级存储和框架接入。首个验证目标是同卡双物理域、各自独立寻址的 K200 KL1。

## Projects / 项目

| Project | Role and maintenance / 职责和维护状态 |
| --- | --- |
| [**K2RT**](https://github.com/OpenXPU-Lab/K2RT) | Public source for the flagship runtime, compiler and native math stack. Active development. / 旗舰运行时、编译器和原生数学栈已开源，持续研发。 [v0.4.0-rc.2](https://github.com/OpenXPU-Lab/K2RT/releases/tag/v0.4.0-rc.2) · [Architecture and evidence / 架构与研究证据](https://github.com/OpenXPU-Lab/.github/blob/main/research/k2rt-status.md) |
| [**kunlun-kl1-driver**](https://github.com/OpenXPU-Lab/kunlun-kl1-driver) | Standalone patch and compatibility line. Owns Linux module integration and the opt-in same-card SSE-DMA path. / 独立维护的驱动补丁，提供模块接入与可选板内直连。 |
| [**llama.cpp-k200**](https://github.com/OpenXPU-Lab/llama.cpp-k200) | Alpha GGML backend and device-routing regression line. / 独立构建的 GGML 实验后端和路由回归入口。 |
| [**vllm-k200**](https://github.com/OpenXPU-Lab/vllm-k200) | Independently deployable KL1 hybrid vLLM adapter and serving baseline. / 独立部署的混合推理适配和服务基线。 |

## Evidence and direction / 证据与方向

- [KL1 hardware and K2RT status / 硬件研究与 K2RT 状态](https://github.com/OpenXPU-Lab/.github/blob/main/research/k2rt-status.md) records released paths, device experiments and development targets.
- [K2RT hardware evidence / K2RT 硬件证据](https://github.com/OpenXPU-Lab/K2RT/blob/v0.4.0-rc.2/docs/research/hardware.md) documents measured routes, failed probes and open hardware questions.
- [Community engineering review / 社区技术对比](https://github.com/OpenXPU-Lab/.github/blob/main/research/kl1-community.md) traces source, driver decisions, native kernels and comparable benchmark boundaries.
- [Historical evidence and replay / 历史证据与复算](https://github.com/OpenXPU-Lab/.github/blob/main/research/historical-evidence.md) preserves selected results with their conditions and corrections.

The migration path is incremental. The driver retains a separate Linux interface. The framework repositories remain independently installable and provide reference workloads. K2RT can take over operator, memory and transport implementations after compatibility and same-contract measurement.

迁移按已验证的算子和接口逐项推进。驱动保持独立 Linux 边界，两个框架仓库继续提供可安装的参考实现。K2RT 在数值、实际路由和维护可行性通过后承接公共部分。

OpenXPU-Lab is an independent engineering project. Hardware and software names identify compatibility and attribution. / OpenXPU-Lab 是独立工程项目，厂商和框架名称用来说明兼容性与来源。
