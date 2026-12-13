# OpenXPU-Lab · Open Accelerator Infrastructure

[简体中文](README.zh-CN.md)

OpenXPU-Lab develops open runtimes, compilers and device software for accelerators. We started with Kunlun KL1 and the K200 card. Our long-term goal is to make the work of bringing up a new accelerator reusable across applications, from describing a tensor to checking the result of a device command.

## Why start with a single card?

A K200 has two physical domains, each with its own memory and execution resources. A matrix product may fit in one domain, benefit from a split, or spend more time moving its inputs than it saves in compute. A second application might get better throughput by running two independent requests, one per domain.

These choices often end up buried in model code. We make them explicit in the compiler and runtime so developers can change a kernel, compare schedules and see which costs moved. The same questions apply when the workload changes from a language model to an image pipeline.

## The software stack

[K2RT](https://github.com/OpenXPU-Lab/K2RT) is our flagship project, a general-purpose compute platform. Its compiler and scheduler map graphs to implementations supplied by providers. The Rust runtime owns the buffers, queues and completion state behind a versioned C interface.

```mermaid
flowchart TD
  A[Applications and framework adapters] --> B[K2RT compiler and scheduler]
  B --> C[K2RT runtime and providers]
  C -->|Native KL1 programs| X[Vendor XRE runtime]
  C -->|Vendor operators| M[XDNN]
  M --> X
  X --> D[Compatible vendor Linux driver]
  P[kunlun-kl1-driver] -. Optional SSE-DMA extension .-> D
  D --> K[K200 · PD0 and PD1]
```

The KL1 device path uses a compatible vendor Linux driver and XRE. Providers that call vendor operators also use XDNN. We maintain [kunlun-kl1-driver](https://github.com/OpenXPU-Lab/kunlun-kl1-driver) separately for developers exploring on-card SSE-DMA and transfer completion. The patch is optional for K2RT.

## Research questions

- **Which implementation fits the request?** Compare [native matrix kernels and existing operator libraries](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/math-reuse13.md) under the same layout and precision requirements.
- **Which data should stay on the card?** Study [weight sharing](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/shared17.md), activation reuse and placement in HBM and software-managed L3.
- **When does communication pay off?** Follow a transfer from a pair of buffers to a [complete graph](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/flow16.md), including synchronization and result checks.
- **How does placement change an application?** Compare two ways of scheduling [independent image generation requests](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/research/sd15-full13.md).

The [platform overview](https://github.com/OpenXPU-Lab/.github/blob/main/research/k2rt-status.md) connects current work to the [community review](https://github.com/OpenXPU-Lab/.github/blob/main/research/kl1-community.md) and [historical GGML and vLLM experiments](https://github.com/OpenXPU-Lab/.github/blob/main/research/historical-evidence.md).

## Work with us

Start on a CPU with the [K2RT host build](https://github.com/OpenXPU-Lab/K2RT/blob/main/docs/install.md) or try the [driver reproduction protocol](https://github.com/OpenXPU-Lab/kunlun-kl1-driver/blob/main/REPRODUCE.md) on a dedicated system. For a small first contribution, add an operator shape to a test, document a framework integration or reproduce a measurement with a different input. Include the revision, input and expected output in your [contribution](https://github.com/OpenXPU-Lab/.github/blob/main/CONTRIBUTING.md).

[K2RT v0.8.0-rc.1](https://github.com/OpenXPU-Lab/K2RT/releases/tag/v0.8.0-rc.1) · [kunlun-kl1-driver v0.1.1](https://github.com/OpenXPU-Lab/kunlun-kl1-driver/releases/tag/v0.1.1)
