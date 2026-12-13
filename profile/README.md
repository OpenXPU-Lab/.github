# OpenXPU-Lab · Open Accelerator Infrastructure

[简体中文](README.zh-CN.md)

We build open software for accelerators, starting with Kunlun KL1 and the K200 card. Our flagship project, **[K2RT](https://github.com/OpenXPU-Lab/K2RT)**, gives applications a common way to plan computation, place tensors and coordinate two physical domains on one card.

## Choose a starting point

| Goal | Project | Starting point |
|---|---|---|
| Build a program or integrate an operator | [K2RT](https://github.com/OpenXPU-Lab/K2RT) | [Host setup](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/install.md) · [v0.8.0-rc.1](https://github.com/OpenXPU-Lab/K2RT/releases/tag/v0.8.0-rc.1) |
| Build Linux support or study same-card transfers | [kunlun-kl1-driver](https://github.com/OpenXPU-Lab/kunlun-kl1-driver) | [Build and reproduce](https://github.com/OpenXPU-Lab/kunlun-kl1-driver/blob/main/REPRODUCE.md) · [v0.1.1](https://github.com/OpenXPU-Lab/kunlun-kl1-driver/releases/tag/v0.1.1) |
| Compare hardware and framework results | [Research index](https://github.com/OpenXPU-Lab/.github/blob/main/research/k2rt-status.md) | [Community work](https://github.com/OpenXPU-Lab/.github/blob/main/research/kl1-community.md) · [GGML and vLLM history](https://github.com/OpenXPU-Lab/.github/blob/main/research/historical-evidence.md) |

## How the projects fit together

```mermaid
flowchart TD
  A[Applications and framework adapters] --> B[K2RT compiler and planner]
  B --> C[Runtime and compute providers]
  C --> D[KL1 Linux driver]
  D --> E[K200 · PD0 and PD1]
```

K2RT selects kernels and schedules memory movement. The independently maintained driver handles device access and transfer completion. Our KL1 work connects native matrix kernels, explicit HBM and L3 placement, and on-card SSE-DMA.

## Reproduce a result

On one K200, simultaneous transfers of 128 MiB each way reached **107.53 GB/s** combined, the median of three trials. Run `python3 research/verify-fabric.py` from a checkout of this repository to recompute the [published samples](https://github.com/OpenXPU-Lab/.github/blob/main/research/fabric128.csv). For an application example, see [two SD1.5 requests on one card](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/sd15-full13.md).

## Contribute

Start with a [K2RT example](https://github.com/OpenXPU-Lab/K2RT/tree/main/examples), a small reproducer or a correction to a measurement. Include the revision, shape and expected result in your [K2RT contribution](https://github.com/OpenXPU-Lab/K2RT/blob/main/CONTRIBUTING.md).
