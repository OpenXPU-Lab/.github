# K2RT architecture and KL1 evidence

Status dated 2026-12-12. [K2RT](https://github.com/OpenXPU-Lab/K2RT) has its own source and release cycle. This page summarizes verified research and the boundaries of the three standalone releases.

## Architecture

The K2RT stack joins five responsibilities:

1. **Device execution and ownership.** A Rust runtime owns buffers, stream and failure state. A versioned C ABI passes bounded views and explicit receipts. The KL1 provider binds a physical domain and validates executable images, shapes and address ranges.
2. **Compilation and scheduling.** Typed plans lower tensor operations to validated provider commands. A logical card can place work across two independent PDs. Planning covers memory pressure, transfers, cost and a defined reduction order. The experimental IREE route shares the resource owner.
3. **Native math.** CL and SDNN kernels cover exact ordered Q8_0 projections, selected quantized matrix paths and low-bit integer MAC. Vendor operators and native types enter through separate numerical contracts.
4. **Placement and interconnect.** HBM allocation, explicit L3 allocation, private LM/shared SM and SDNN SRAM belong to different address and lifetime domains. Cross-domain copies retain tier and route identity. Ordinary graph execution and experimental direct-copy paths have separate completion contracts.
5. **Frameworks.** Focused GGML, PyTorch, IREE and ONNX examples cover selected routes. Upstream vLLM scheduler replay is an integration study. The standalone framework repositories supply independent workloads and compatibility baselines.

## Released and research boundaries

| Evidence | Scope | Interpretation |
| --- | --- | --- |
| Standalone [driver](https://github.com/OpenXPU-Lab/kunlun-kl1-driver) | Opt-in S10 SSE-DMA for eligible same-board HBM copies. Default host staging. | Released path. Validated topology is one card containing two PDs. Independent kernel and XRE integration remains external. |
| Standalone [GGML](https://github.com/OpenXPU-Lab/llama.cpp-k200) and [vLLM](https://github.com/OpenXPU-Lab/vllm-k200) | GGML alpha routes selected device operations. vLLM 0.25.1 serves the documented hybrid W8A16 configuration. | Released integrations with different graph, dtype and denominator. |
| K2RT fixed graph and multi-domain placement | MiniCPM5-2B Q8_0, complete 42 layers, controlled 28-token prompts and short greedy continuation. Single-domain, layer capacity split and independent multi-domain execution have device evidence. | Research candidates. Build identity, precision, placement and timing remain bound to each case. General model lowering and serving are still in development. |
| Native raw MAC and explicit L3 | Both PDs passed signed A8W8, A8W4 and A4W4 in admitted SDNN kernels. D4W8 passed a single-device comparison to a mathematically equivalent expanded A8 input. HBM/L3 explicit allocation, guarded copy and device consumption have independent evidence. | Research components. Raw selector support establishes the tested contract, including layout and scales. |
| HBM path and matrix throughput | One DMAIN findmax test with 512 MiB per PD reached 288.02 GB/s aggregate unique payload. A separate two-domain XDNN INT8 4096³ test reached 196.09 TOPS under a resident launch-and-wait interval. | Research microbenchmarks. Logical MACs count twice per multiply-add. Byte rates are useful payload. These samples do not measure the physical HBM counter or model throughput. |
| Follow-up residency and logical read | Four clusters per PD, M32/K1024, two PDs, repeated on-chip raw MAC: A8W8 160.76 TOPS and A4W4 175.21 TOPS. A separate dual-PD logical read study measured 288.52 and 282.94 GB/s in its two execution orders. | Research measurements under particular residency and timing. Operand traffic and throughput cannot be transferred directly to a model graph. See the [K2RT performance documentation](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/performance.md) when the K2RT source is published. |

## December 12 interconnect observations

The released driver and the newer fabric experiment share the same-board SSE concept. The fabric study used separate host `CLOCK_MONOTONIC` intervals from first API call to last return, plus source/destination guards. The table records three rounds per mode at **128 MiB per direction**. Duplex counts both directions in the common interval.

| HBM copy | Median GB/s | Observed range GB/s |
| --- | ---: | ---: |
| PD0→PD1 | 62.85 | 56.67–73.30 |
| PD1→PD0 | 80.69 | 74.81–89.36 |
| Concurrent duplex | 107.53 | 84.24–114.01 |

Independent windows also tested HBM→L3, L3→HBM and L3→L3 across PDs, at 4 KiB, 256 KiB and 512 KiB, including two directions and duplex. These are allocation-tier and data-integrity observations in a separate probe. They do not establish production use, a general transfer threshold, or the same bandwidth as HBM↔HBM. At 512 KiB per direction the direct-selected L3→L3 duplex interval had a 1.97 GB/s median across three observations. Same-domain L3 placement and consumption use their own contracts.

The [portable data](fabric128.csv) contains payload sizes and durations for the 128 MiB HBM rows. Each tested direct copy had a matching driver completion record with two-sided data and guard checks. The small-message study reported roughly 463–602 µs at 4 KiB direct versus about 17 µs staging in its measured conditions. The original experiment summary SHA-256 is `100c4a39b436f91d1ce0dce76425c7af181282b0efe92086e48d7dff8e0b4b1c`. Machine logs and vendor materials stay with the original archive. The measurements establish particular routes on one physical card. Cross-card communication, the on-board fabric's internal routing and sustained throughput remain open questions.

## 中文

K2RT 的职责从运行时、编译器和原生数学一直到多级显存与框架接入。默认逻辑卡将两个 PD 看作一个部署对象，物理地址、容量、时序和执行归属仍各自有合同。三个独立仓库继续提供驱动和框架入口，公共计算能力按验证结果逐步迁移。

驱动 Release 提供默认关闭的同卡直连。独立的 128 MiB/方向研究中，PD0→PD1、PD1→PD0 和双向合计中位分别为 **62.85、80.69 和 107.53 GB/s**，每项三轮。L3 互传已有小尺寸与护栏验证，不能沿用 HBM 带宽。256–512 KiB 的 L3 试验、DMAIN 读带宽以及矩阵 TOPS 属不同工况。

当前通用平台工作包括收窄并验证不同精度档、设备端权重复用和派发、分层内存放置、源/目标分配租约和完成协议、长期代码退役以及标准框架演进。双卡直接访存、通用异步事件、完整任意图和产品级服务暂不列入已验证能力。
