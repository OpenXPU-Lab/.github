# Selected KL1 historical results

This is a source-and-evidence index for the older KL1 work. Each entry summarizes what the preserved experiment can establish. The public files carry original project documentation, derived measurement facts and a small offline arithmetic checker. Raw system logs, vendor SDKs, firmware and model payloads remain separate.

| Stage | Result and limit |
| --- | --- |
| 2026-11, device-buffer and GGML integration | Early Q8_0 work staged native buffers and reduced host-device boundaries. Prepared binary studies, the dynamic backend release and ordinary stock server invocations have different device routing. The [alpha's reproduction guide](https://github.com/OpenXPU-Lab/llama.cpp-k200/blob/main/REPRODUCE.md) documents the checked release route. |
| 2026-11, exact multi-row lookup and KV | The original lookup path diverged on a natural Chinese greedy continuation. Device captures isolated effects from row-wise probability scaling, QK reduction order, physical V views and rejection rollback. Exact research variants preserve their tested histories and finite context. High-acceptance repeats benefit from lookup, while low-acceptance requests can be slower than serial. These are research results. |
| 2026-11/12, cross-model hybrid serving | The vLLM baseline keeps CPU attention and routes W8A16 linear/MLP work to KL1. Its December 6 rebuilt 2B run is documented with separate cold, single-warm and concurrency records. The optimized qcache, 4B and device-attention variants each have their own version and numerical boundary. [Reproduction and results](https://github.com/OpenXPU-Lab/vllm-k200/blob/main/REPRODUCE.md) |
| 2026-11/12, driver and hardware | Board identity is based on PCI and enumerated PD, rather than the card exterior. The archived platform moved from early one-domain work to a dual-domain board. CL/SDNN, HBM and L3 are distinct measurement paths. The [driver release](https://github.com/OpenXPU-Lab/kunlun-kl1-driver) and [current research summary](k2rt-status.md) distinguish the direct path and per-window observations. |

## Offline arithmetic check

From this directory, run `python3 verify-fabric.py`. It validates the public 128 MiB input schema and recomputes each size/duration bandwidth and direction median. It requires only the adjacent CSV and the Python standard library. This confirms the derived figure, while the full in-lab route proof remains in the original evidence. Machine testing needs its own driver, SDK and authorization.

## 中文

本索引公开整理后的实验事实和计算分母。原始设备日志、第三方依赖、模型权重及身份配置单独保留。历史 Q8、查表、混合服务和双域互连各用自己的数值合同、执行路线和测试条件。离线脚本只复算这批公开样本。
