# Comfy MTB

简体中文 · [English](README.en.md)

## 简介

把文件夹中的图片整理成帧序列，用数值序列驱动动画参数。

**主要功能**

- 分别控制水平位移、垂直位移和旋转幅度
- 输出每帧的位移与旋转数据
- 用 ViTMatte 细化前景边缘

<a name="catalog"></a>

[查看全部 86 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>为连续画面添加镜头抖动</summary>

将连续画面作为一批图像送入抖动节点，分别设置水平位移、垂直位移和频率。固定种子后可以反复比较同一段镜头。

相关节点　[Load Image Sequence (mtb)](docs-cn/ports-01.md#node-6) · [Batch Shake (mtb)](docs-cn/ports-03.md#node-22)

![为连续画面添加镜头抖动](docs-cn/art/workflow.svg)

![Load Image Sequence (mtb) 接线图](docs-cn/art/node-006.svg)

</details>

<details>
<summary>布尔取反</summary>

对输入值 `False` 执行逻辑取反，再预览布尔结果。

示例节点　[Boolean Not (mtb)](docs-cn/ports-08.md#node-76)

![布尔取反](docs-cn/art/node-076.svg)

</details>

## ComfyUI 工作流

[布尔取反 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/003-boolean-not.json)

预览文本应包含 `True`。

[制作可平铺纹理 · JSON](examples/05-seamless_texture.json) · [用条件插值生成动画 · JSON](examples/03-animation_builder-condition-lerp.json)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfy-mtb-offline@0.5.14 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Batch Shake (mtb)`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfy-mtb-offline

Offline-ready, memory-guarded repackaging of [comfy_mtb](https://github.com/melMass/comfy_mtb) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`62` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `3` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `5` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `1` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `1` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
