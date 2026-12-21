# Comfy MTB

简体中文 · [English](README.en.md)

## 简介

把文件夹中的图片整理成帧序列，用数值序列驱动动画参数。

**主要功能**

- 分别控制水平位移、垂直位移和旋转幅度
- 输出每帧的位移与旋转数据
- 用 ViTMatte 细化前景边缘

<a name="catalog"></a>

**Registry 离线 ZIP · 0.5.16 · 共 111 个节点**

[原有 86 个节点及接线图](docs-cn/nodes.md) · [本版新增 25 个节点](#registry-nodes)

<a name="registry-nodes"></a>

## 用 Whisper 转写音频

| 画布名称和工作流 `class_type` | 输入 | 输出 |
| --- | --- | --- |
| `Load Whisper (mtb)` | `model_size`，可选 `download_missing` | `pipeline` · `WHISPER_PIPELINE` |
| `Audio To Text (mtb)` | `pipeline`、`audio`（`AUDIO`）、`language`、`return_timestamps` | 转写文本 `STRING`、结构化结果 `WHISPER_OUTPUT` |

1. 将完整的模型、处理器和分词器放在 `ComfyUI/models/whisper/whisper-<model_size>/` 下。例如，默认的 `tiny` 目录为 `ComfyUI/models/whisper/whisper-tiny/`，其中应包含 `config.json`、模型权重和处理器配置。
2. 把 Load Whisper 的 `pipeline` 接到 Audio To Text 的同名输入，再把音频加载节点的 `AUDIO` 接到 `audio`。
3. `language` 默认为 `auto`。转写普通话时也可以指定 `zh`。需要时间戳时保留 `return_timestamps=true`。把第一个输出接到文本预览节点。

离线 ZIP 不含权重。`download_missing` 默认为关闭。即使旧工作流启用了该选项，节点也只会额外查找本地 Hugging Face 缓存。

### 区分说话人

将 `WHISPER_OUTPUT` 接到 `Process Whisper Output (mtb)`。把它输出的 `WHISPER_CHUNKS` 和原音频送入 `Process Whisper Diarization (mtb)`。普通转写不需要说话人分离后端。需要分离时，任选一种后端并另行准备本地文件。

- Pyannote 需要 `pyannote.audio` 和 `ComfyUI/models/whisper/speaker-diarization-3.1/config.yaml`。将配置中的分割和嵌入模型指向本机绝对路径。
- NVIDIA NeMo ASR 从 `ComfyUI/models/whisper/nemo/` 读取 `diar_infer.yaml`、`vad.nemo` 和 `speaker.nemo`。

### 音频和图像工具

用 `Audio Cut (mtb)` 选取片段，用 `Audio Sequence (mtb)` 顺序拼接或用 `Audio Stack (mtb)` 叠加。图像工具支持缩放、对比、调色及二维码生成。`Load Image From Url (mtb)` 执行时需要网络，仅使用可信 HTTP(S) 图片直链，响应上限为 64 MiB，不跟随重定向。

<details>
<summary>展开 25 个节点的画布名称、输入和输出</summary>

| 工作流 `class_type` | 画布搜索词 | 必填输入（前 3 项） | 输出类型（按顺序） |
| --- | --- | --- | --- |
| `Audio Cut (mtb)` | `Audio Cut (mtb)` | `audio`, `length`, `offset` | `AUDIO` |
| `Audio Duration (mtb)` | `Audio Duration (mtb)` | `audio` | `INT` |
| `Audio Isolate Speaker (mtb)` | `Audio Isolate Speaker (mtb)` | `audio`, `whisper_data`, `target_speaker` … | `AUDIO` |
| `Audio Resample (mtb)` | `Audio Resample (mtb)` | `audio`, `sample_rate` | `AUDIO` |
| `Audio Sequence (mtb)` | `Audio Sequence (mtb)` | `silence_duration` | `AUDIO` |
| `Audio Stack (mtb)` | `Audio Stack (mtb)` | — | `AUDIO` |
| `Audio To Text (mtb)` | `Audio To Text (mtb)` | `pipeline`, `audio`, `language` … | `STRING`, `WHISPER_OUTPUT` |
| `Blur (mtb)` | `Blur (mtb)` | `image`, `sigmaX`, `sigmaY` | `IMAGE` |
| `Color Correct (mtb)` | `Color Correct (mtb)` | `image`, `clamp`, `gamma` … | `IMAGE` |
| `Color Correct GPU (mtb)` | `Color Correct GPU (mtb)` | `image`, `force_gpu`, `clamp` … | `IMAGE` |
| `Colored Image (mtb)` | `Colored Image (mtb)` | `color`, `width`, `height` | `IMAGE` |
| `Coordinates To String (mtb)` | `Coordinates To String (mtb)` | `coordinates`, `frame` | `STRING` |
| `Extract Coordinates From Image (mtb)` | `Extract Coordinates From Image (mtb)` | `threshold`, `max_points` | `BATCH_COORDINATES`, `IMAGE` |
| `Image Compare (mtb)` | `Image Compare (mtb)` | `imageA`, `imageB`, `mode` | `IMAGE` |
| `Image Premultiply (mtb)` | `Image Premultiply (mtb)` | `image`, `mask`, `invert` | `IMAGE` |
| `Image Resize Factor (mtb)` | `Image Resize Factor (mtb)` | `image`, `factor`, `supersample` … | `IMAGE`, `MASK` |
| `Image Tile Offset (mtb)` | `Image Tile Offset (mtb)` | `image`, `tilesX`, `tilesY` | `IMAGE` |
| `Load Image From Url (mtb)` | `Load Image From Url (mtb)` | `url`, `retry_count`, `retry_interval` | `IMAGE` |
| `Load Whisper (mtb)` | `Load Whisper (mtb)` | `model_size` | `WHISPER_PIPELINE` |
| `Mask To Image (mtb)` | `Mask To Image (mtb)` | `mask`, `color`, `background` | `IMAGE` |
| `Process Whisper Diarization (mtb)` | `Process Whisper Diarization (mtb)` | `whisper_chunks`, `audio`, `backend` … | `WHISPER_CHUNKS` |
| `Process Whisper Output (mtb)` | `Process Whisper Output (mtb)` | `whisper_output`, `min_chunk_length` | `STRING`, `WHISPER_CHUNKS` |
| `Qr Code (mtb)` | `Qr Code (mtb)` | `url`, `width`, `height` … | `IMAGE` |
| `Save Image Grid (mtb)` | `Save Image Grid (mtb)` | `images`, `filename_prefix`, `save_intermediate` | — |
| `Sharpen (mtb)` | `Sharpen (mtb)` | `image`, `sharpen_radius`, `sigma_x` … | `IMAGE` |

</details>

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

## 离线包的模型管理 · 0.5.16

Whisper 在 CPU 缓存，各音频片段与语言检测共用一次模型装载。转录完成或中断后仅卸载该模型。解码长度由生成配置和目标位置上限决定，音频掩码单独计算。

请将 `large-v3-turbo` 的完整本地模型目录放在 `models/whisper/whisper-large-v3-turbo/`。清单保留 111 个节点。

[PR #1](https://github.com/allenflux/comfy-mtb-offline/pull/1)

<a name="install"></a>

## 安装

本页适用于 Registry 离线 ZIP。先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`。如果所用 Registry 可提供此版本，将 CLI 指向该 Registry 后执行以下命令。

```bash
comfy node install comfy-mtb-offline@0.5.16 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Batch Shake (mtb)`。

目标环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.49.0。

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
