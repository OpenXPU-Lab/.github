# K2RT · Platform and research

[Source](https://github.com/OpenXPU-Lab/K2RT) · [Host setup](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/install.md) · [Community implementations](kl1-community.md) · [Historical evidence](historical-evidence.md)

## Current development · 2026-12-14

### Start from a published version

The [v0.8.0-rc.1 source candidate](https://github.com/OpenXPU-Lab/K2RT/releases/tag/v0.8.0-rc.1) includes a [host card planner](https://github.com/OpenXPU-Lab/K2RT/blob/v0.8.0-rc.1/runtime/card_caller.c), native math and application examples. Try [ResNet-50](https://github.com/OpenXPU-Lab/K2RT/blob/v0.8.0-rc.1/examples/vision13/README.md) for the path from JPEG to logits. For placement across domains, the [SD1.5 study](https://github.com/OpenXPU-Lab/K2RT/blob/v0.8.0-rc.1/docs/research/sd15-full13.md) compares two requests in sequence on PD0 with one request on each PD. It includes CPU text conditioning, device denoising and image output.

The KL1 device environment consists of a compatible Linux driver and XRE, plus XDNN for vendor operators. The independently maintained [driver overlay v0.1.1](https://github.com/OpenXPU-Lab/kunlun-kl1-driver/releases/tag/v0.1.1) is optional. It adds a selectable on-card copy path.

### How main chooses work

The [provider registry](https://github.com/OpenXPU-Lab/K2RT/blob/main/compiler/portfolio.py) describes alternative implementations. The [planner](https://github.com/OpenXPU-Lab/K2RT/blob/main/compiler/dispatch.py) has to account for live allocations and conversion costs as well as the kernel time. Two workloads illustrate how to evaluate a choice.

- **Resident graph.** In a [42-layer Q8_0 device comparison](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/graph21.md), compact projections and split encoding reduced the median on input A from 837.66 to 760.80 ms. Each route ran three times with 28 input tokens and five decode steps. The interval excluded startup and weight upload. FP32 logits matched the device control bit for bit.
- **Framework service.** In the [MiniCPM5-2B W8A16 trial](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/w8-portfolio22.md), each live run used a fixed implementation on one PD. KL1 handled dense projections and fused SwiGLU. vLLM CPU 0.25.1 retained attention, KV and sampling. The legacy route was faster on the single-request 128-token test. The registry comparison replayed recorded costs offline. Use the [execution audit](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/w8-audit22.md) to distinguish planned CPU work from fallback.

### Research directions

[Attention experiments](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/attention20.md) explore how to consume paged KV data. [Strict peer copies](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/flow16.md) connect a graph dependency to a matching [driver completion record](https://github.com/OpenXPU-Lab/kunlun-kl1-driver/blob/main/FLOW16.md). These candidates have separate build and validation procedures.

### 当前进展

v0.8.0-rc.1 源码候选版包含整卡规划、原生数学库、ResNet-50 和 SD1.5 示例。常规实机路径使用兼容的 Linux 驱动和 XRE，调用原厂算子时使用 XDNN。板内直传补丁独立维护，按需选用。

主线把实现选择、数据转换和内存预算纳入统一规划。42 层 Q8_0 实机对照中，输入 A 的请求中位耗时从 837.66 降至 760.80 ms，计时不含启动和权重上传。另一次 MiniCPM5-2B 混合服务测试按固定实现逐域执行，128 个标记的单请求下旧路径更快。该测试中，注册表按已记录的成本离线回放。分页注意力与严格直传分别在独立实验中验证。

## Architecture

Five parts of K2RT work together to run a graph.

1. **Device execution and ownership.** A Rust runtime owns buffers, stream and failure state. A versioned C ABI passes bounded views and explicit receipts. The KL1 provider binds a physical domain and validates executable images, shapes and address ranges.
2. **Compilation and scheduling.** Typed plans lower tensor operations to validated provider commands. A logical card can place work across two independent PDs. Planning covers memory pressure, transfers, cost and a defined reduction order. The experimental IREE route shares the resource owner.
3. **Native math.** CL and SDNN kernels cover exact ordered Q8_0 projections, selected quantized matrix paths and low-bit integer MAC. Vendor operators and native types enter through separate numerical contracts.
4. **Placement and interconnect.** HBM allocation, explicit L3 allocation, private LM/shared SM and SDNN SRAM belong to different address and lifetime domains. Cross-domain copies retain tier and route identity. Ordinary graph execution and experimental direct-copy paths have separate completion contracts.
5. **Frameworks.** Focused GGML, PyTorch, IREE and ONNX examples cover selected routes. Upstream vLLM scheduler replay is an integration study. Earlier independent integrations provide historical comparisons.

## Historical evidence

The K2RT hardware results below refer to [v0.4.0-rc.2](https://github.com/OpenXPU-Lab/K2RT/releases/tag/v0.4.0-rc.2). The driver and framework studies used their own builds.

| Evidence | Scope | Interpretation |
| --- | --- | --- |
| Standalone [driver](https://github.com/OpenXPU-Lab/kunlun-kl1-driver) | Opt-in S10 SSE-DMA for eligible same-board HBM copies. Default host staging. | Released path. Validated topology is one card containing two PDs. Independent kernel and XRE integration remains external. |
| [Historical GGML and vLLM studies](historical-evidence.md) | GGML alpha routed selected device operations. vLLM CPU 0.25.1 served the documented hybrid W8A16 configuration. | Historical integrations with different graphs, data types and timing boundaries. |
| K2RT fixed graph and multi-domain placement | MiniCPM5-2B Q8_0, complete 42 layers, controlled 28-token prompts and short greedy continuation. Single-domain, layer capacity split and independent multi-domain execution have device evidence. | Research candidates. Build identity, precision, placement and timing remain bound to each case. General model lowering and serving are still in development. |
| Native raw MAC and explicit L3 | Both PDs passed signed A8W8, A8W4 and A4W4 in admitted SDNN kernels. D4W8 passed a single-device comparison to a mathematically equivalent expanded A8 input. HBM/L3 explicit allocation, guarded copy and device consumption have independent evidence. | Research components. Raw selector support establishes the tested contract, including layout and scales. |
| HBM path and matrix throughput | One DMAIN findmax test with 512 MiB per PD reached 288.02 GB/s aggregate unique payload. A separate two-domain XDNN INT8 4096³ test reached 196.09 TOPS under a resident launch-and-wait interval. | Research microbenchmarks. Logical MACs count twice per multiply-add. Byte rates are useful payload. These samples do not measure the physical HBM counter or model throughput. |
| Follow-up residency and logical read | Four clusters per PD, M32/K1024, two PDs, repeated on-chip raw MAC: A8W8 160.76 TOPS and A4W4 175.21 TOPS. A separate dual-PD logical read study measured 288.52 and 282.94 GB/s in its two execution orders. | Research measurements under particular residency and timing. Model performance requires its own end-to-end measurement. [K2RT performance evidence](https://github.com/OpenXPU-Lab/K2RT/blob/v0.4.0-rc.2/docs/research/performance.md) |
| Same-domain copy and SIMD | The 256 KiB XDNN local-copy study used PD0 with two input seeds and six warm observations per route. The synchronous CL copy and SIMD measurements ran on PD1. | Separate single-domain experiments. The XDNN rates count copied payload. The CL copy reports both logical reads plus writes and equivalent copied payload. [K2RT performance evidence](https://github.com/OpenXPU-Lab/K2RT/blob/v0.4.0-rc.2/docs/research/performance.md) |

## December 12 interconnect observations

The released driver and the newer fabric experiment share the same-board SSE concept. The fabric study used separate host `CLOCK_MONOTONIC` intervals from first API call to last return, plus source/destination guards. The table records three rounds per mode at **128 MiB per direction**. Duplex counts both directions in the common interval.

| HBM copy | Median GB/s | Observed range GB/s |
| --- | ---: | ---: |
| PD0→PD1 | 62.85 | 56.67–73.30 |
| PD1→PD0 | 80.69 | 74.81–89.36 |
| Concurrent duplex | 107.53 | 84.24–114.01 |

Independent windows also tested HBM→L3, L3→HBM and L3→L3 across PDs, at 4 KiB, 256 KiB and 512 KiB, including two directions and duplex. These are allocation-tier and data-integrity observations in a separate probe. They do not establish production use, a general transfer threshold, or the same bandwidth as HBM↔HBM. At 512 KiB per direction the direct-selected L3→L3 duplex interval had a 1.97 GB/s median across three observations. Same-domain L3 placement and consumption use their own contracts.

In the separate CL device-load experiment, PD0 passed 16 KiB reads from its own L3 and HBM. The same image with a PD1 L3 source and a PD0 destination produced RBRESP (exception bit 27, SDK status −714). The device was recovered and K2RT records this as a failed route. The compiler has no remote-pointer lowering on this evidence. Native CL loads from peer HBM remain unverified. [Hardware experiment and controls](https://github.com/OpenXPU-Lab/K2RT/blob/v0.4.0-rc.2/docs/research/hardware.md)

The [portable data](fabric128.csv) contains payload sizes and durations for the 128 MiB HBM rows. Each tested direct copy had a matching driver completion record with two-sided data and guard checks. The small-message study reported roughly 463–602 µs at 4 KiB direct versus about 17 µs staging in its measured conditions. The original experiment summary SHA-256 is `100c4a39b436f91d1ce0dce76425c7af181282b0efe92086e48d7dff8e0b4b1c`. Machine logs and vendor materials stay with the original archive. The measurements establish particular routes on one physical card. Cross-card communication, the on-board fabric's internal routing and sustained throughput remain open questions.

From the public K2RT checkout, run `python3 -IB tools/replay_public.py --self-test` for offline replay. [Measurement JSON](https://github.com/OpenXPU-Lab/K2RT/blob/v0.4.0-rc.2/docs/research/public-measurements.json) · [Path sweeps](https://github.com/OpenXPU-Lab/K2RT/blob/v0.4.0-rc.2/docs/research/path-sweep.json) · [Replay source](https://github.com/OpenXPU-Lab/K2RT/blob/v0.4.0-rc.2/tools/replay_public.py)

## 中文

以下历史测量引用 [v0.4.0-rc.2](https://github.com/OpenXPU-Lab/K2RT/releases/tag/v0.4.0-rc.2)。K2RT 的职责涵盖运行时、编译器、原生数学、多级存储和框架接入。逻辑卡可把两个 PD 作为一个部署对象，各 PD 仍有独立的地址、容量和执行归属。驱动补丁独立维护，早期 GGML 与 vLLM 适配结果作为历史对照保存。

驱动 Release 提供默认关闭的同卡直连。独立的 128 MiB/方向研究中，PD0→PD1、PD1→PD0 和双向合计中位分别为 **62.85、80.69 和 107.53 GB/s**，每项三轮。L3 互传已有小尺寸与护栏验证，不能沿用 HBM 带宽。256–512 KiB 的 L3 试验、DMAIN 读带宽以及矩阵 TOPS 属不同工况。

256 KiB XDNN 本域复制仅在 PD0 运行，使用两种输入种子，每条路径有六次热态观测。同步 CL copy 和 SIMD 的单域性能数据来自 PD1。[性能证据](https://github.com/OpenXPU-Lab/K2RT/blob/v0.4.0-rc.2/docs/research/performance.md)

CL 实机读取实验中，PD0 的本域 L3 和 HBM 各通过 16 KiB 读测试。相同镜像改为读取 PD1 的 L3 后，触发 RBRESP（异常位 27，SDK 状态 −714），随后恢复。该路径记录为失败，原生远程 HBM load 仍未知。SSE 跨域拷贝由单独的传输合同约束。[硬件证据](https://github.com/OpenXPU-Lab/K2RT/blob/v0.4.0-rc.2/docs/research/hardware.md) · [性能证据](https://github.com/OpenXPU-Lab/K2RT/blob/v0.4.0-rc.2/docs/research/performance.md)

该阶段的通用平台工作包括收窄并验证不同精度档、设备端权重复用和派发、分层内存放置、源/目标分配租约和完成协议、长期代码退役以及标准框架演进。双卡直接访存、通用异步事件、完整任意图和产品级服务在当时均未列入已验证能力。
