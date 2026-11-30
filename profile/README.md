# OpenXPU-Lab

**开放 XPU 计算研究 / 社区驱动软件** —— 让老一代与新型 XPU 加速卡在主流推理/训练栈上跑起来、跑得快，并公开可复现的工程结论。

当前聚焦 **昆仑芯 KL1 / K200（第一代 XPU-K，2020）** 的 LLM 推理适配与优化；工程方法不绑定单一 SKU，未来可扩展 K300 及其它 XPU 平台。我们不修改、不重分发厂商闭源 SDK；每个仓库只包含**我们自己的软件本体（源码/补丁/构建脚本）+ 简明 README**，并明确标注上游来源与许可证。

## 项目

| 仓库 | 定位 | 说明 |
|---|---|---|
| [**vllm-k200**](https://github.com/OpenXPU-Lab/vllm-k200)（主力） | vLLM CPU 后端 + K200 offload | W8A16 量化矩阵乘/链融合、opt-in 设备 prefill attention、KV int8（q8kv）。2B：单请求 ~29.6 tok/s、8 并发 ~142-144、32 并发 ~262-271；4B opt-in：17.99 tok/s、长 prefill −19% |
| [**llama.cpp-k200**](https://github.com/OpenXPU-Lab/llama.cpp-k200)（研究） | llama.cpp GGML 设备后端 | KL1 设备内核 + 上游补丁；保留 llama.cpp 上游 MIT 许可 |
| [**kunlun-kl1-driver**](https://github.com/OpenXPU-Lab/kunlun-kl1-driver)（基础设施） | KL1 驱动 P2P 直连补丁 | 仅补丁 + 安装脚本；P2P 84.18 GB/s vs staging 3.18 GB/s；不重分发厂商源码 |

## 做 / 不做

**做**：真实硬件端到端适配与性能/数值工程（vLLM、llama.cpp 等）；公开可复现的基准、负结论与硬件约束；以"软件本体 + 简明 README"的轻量仓库提供可直接构建/启用的代码。

**不做**：不重分发厂商闭源 SDK/驱动完整源码；不提供模型权重或厂商内部数据；不把未验证的性能/精度结论写成已证事实。

## 许可证

- `vllm-k200`：**Apache-2.0**（与 vLLM 上游一致），保留 vLLM/SGLang 版权声明（NOTICE）；
- `llama.cpp-k200`：**MIT**（与 llama.cpp 上游一致）；
- `kunlun-kl1-driver`：补丁/脚本/文档 **MIT**；厂商驱动源码版权归原厂，仓库不重分发完整源码。

## 贡献

欢迎 issue / PR：新 XPU 平台适配、设备内核、性能与数值门改进、驱动兼容性。提交前请附：环境（驱动 SHA-256、SDK 版本）、硬件/拓扑、模型与形状、复现命令、原始证据与计时口径。详见各仓库 README。

## 链接

- GitHub 组织：https://github.com/OpenXPU-Lab
- 仓库：`vllm-k200` · `llama.cpp-k200` · `kunlun-kl1-driver`

> OpenXPU-Lab 是独立社区组织，与昆仑芯/厂商无隶属关系；厂商名称与商标归其各自所有者。
