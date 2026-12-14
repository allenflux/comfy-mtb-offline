<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="Comfy MTB · 为连续画面添加可调的镜头抖动"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/003-boolean-not.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

把文件夹中的图片整理成帧序列，用数值序列驱动动画参数。也可以在合成前用 ViTMatte 细化前景边缘，或给整批画面添加镜头抖动。

## 使用示例

![载入连续帧 → 设置水平和垂直位移 → 调整抖动频率 → 预览镜头晃动效果](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **0.5.14**　·　**86** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfy-mtb-offline@0.5.14 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Image Batch To Sublist (mtb)**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Batch To Sublist (mtb)](docs-cn/ports-01.md#node-1) | `Image Batch To Sublist (mtb)` | 1 / 2 | `IMAGE` · `MASK` · `INT` |
| [Sublist To Image Batch (mtb)](docs-cn/ports-01.md#node-2) | `Sublist To Image Batch (mtb)` | 1 / 0 | `IMAGE` |
| [Image H264 Compression (mtb)](docs-cn/ports-01.md#node-3) | `Image H264 Compression (mtb)` | 2 / 0 | `IMAGE` |
| [Add To Playlist (mtb)](docs-cn/ports-01.md#node-4) | `Add To Playlist (mtb)` | 4 / 0 | 执行终点 |
| [Export With Ffmpeg (mtb)](docs-cn/ports-01.md#node-5) | `Export With Ffmpeg (mtb)` | 4 / 2 | `VIDEO` |
| [Load Image Sequence (mtb)](docs-cn/ports-01.md#node-6) | `Load Image Sequence (mtb)` | 2 / 1 | `IMAGE` · `MASK` · `INT` |
| [Read Playlist (mtb)](docs-cn/ports-01.md#node-7) | `Read Playlist (mtb)` | 4 / 0 | `PLAYLIST` |
| [Save Gif (mtb)](docs-cn/ports-01.md#node-8) | `Save Gif (mtb)` | 7 / 0 | 执行终点 |
| [Save Image Sequence (mtb)](docs-cn/ports-01.md#node-9) | `Save Image Sequence (mtb)` | 3 / 0 | 执行终点 |
| [Animation Builder (mtb)](docs-cn/ports-01.md#node-10) | `Animation Builder (mtb)` | 5 / 0 | `INT` · `FLOAT` · `BOOLEAN` |
| [Get Batch From History (mtb)](docs-cn/ports-02.md#node-11) | `Get Batch From History (mtb)` | 4 / 1 | `IMAGE` |
| [Batch Float (mtb)](docs-cn/ports-02.md#node-12) | `Batch Float (mtb)` | 5 / 0 | `FLOATS` |
| [Batch Float Assemble (mtb)](docs-cn/ports-02.md#node-13) | `Batch Float Assemble (mtb)` | 1 / 0 | `FLOATS` |
| [Batch Float Fill (mtb)](docs-cn/ports-02.md#node-14) | `Batch Float Fill (mtb)` | 4 / 0 | `FLOATS` |
| [Batch Float Fit (mtb)](docs-cn/ports-02.md#node-15) | `Batch Float Fit (mtb)` | 8 / 0 | `FLOATS` |
| [Batch Float Normalize (mtb)](docs-cn/ports-02.md#node-16) | `Batch Float Normalize (mtb)` | 1 / 0 | `FLOATS` |
| [Batch From Folder (mtb)](docs-cn/ports-02.md#node-17) | `Batch From Folder (mtb)` | 5 / 1 | `IMAGE` |
| [Batch Make (mtb)](docs-cn/ports-02.md#node-18) | `Batch Make (mtb)` | 2 / 1 | `IMAGE` |
| [Batch Merge (mtb)](docs-cn/ports-02.md#node-19) | `Batch Merge (mtb)` | 2 / 0 | `IMAGE` |
| [Batch Sequence (mtb)](docs-cn/ports-02.md#node-20) | `Batch Sequence (mtb)` | 1 / 0 | `IMAGE` |
| [Batch Sequence Plus (mtb)](docs-cn/ports-03.md#node-21) | `Batch Sequence Plus (mtb)` | 3 / 0 | `IMAGE` |
| [Batch Shake (mtb)](docs-cn/ports-03.md#node-22) | `Batch Shake (mtb)` | 8 / 0 | `IMAGE` · `FLOATS` |
| [Batch Shape (mtb)](docs-cn/ports-03.md#node-23) | `Batch Shape (mtb)` | 11 / 0 | `IMAGE` |
| [Batch Time Wrap (mtb)](docs-cn/ports-03.md#node-24) | `Batch Time Wrap (mtb)` | 3 / 0 | `IMAGE` · `FLOATS` |
| [Batch2d Transform (mtb)](docs-cn/ports-03.md#node-25) | `Batch2d Transform (mtb)` | 3 / 6 | `IMAGE` |
| [Plot Batch Float (mtb)](docs-cn/ports-03.md#node-26) | `Plot Batch Float (mtb)` | 5 / 0 | `IMAGE` |
| [Color Input (mtb)](docs-cn/ports-03.md#node-27) | `Color Input (mtb)` | 1 / 0 | `COLOR` |
| [Interpolate Clip Sequential (mtb)](docs-cn/ports-03.md#node-28) | `Interpolate Clip Sequential (mtb)` | 4 / 0 | `CONDITIONING` |
| [Interpolate Condition (mtb)](docs-cn/ports-03.md#node-29) | `Interpolate Condition (mtb)` | 1 / 0 | `CONDITIONING` |
| [Smart Step (mtb)](docs-cn/ports-03.md#node-30) | `Smart Step (mtb)` | 3 / 0 | `INT` |
| [Styles Loader (mtb)](docs-cn/ports-04.md#node-31) | `Styles Loader (mtb)` | 1 / 0 | `STRING` |
| [Any To String (mtb)](docs-cn/ports-04.md#node-32) | `Any To String (mtb)` | 1 / 0 | `STRING` |
| [Bbox (mtb)](docs-cn/ports-04.md#node-33) | `Bbox (mtb)` | 4 / 0 | `BBOX` |
| [BBox Force Dimensions (mtb)](docs-cn/ports-04.md#node-34) | `BBox Force Dimensions (mtb)` | 4 / 1 | `BBOX` |
| [Bbox From Mask (mtb)](docs-cn/ports-04.md#node-35) | `Bbox From Mask (mtb)` | 2 / 1 | `BBOX` · `IMAGE` |
| [Crop (mtb)](docs-cn/ports-04.md#node-36) | `Crop (mtb)` | 1 / 6 | `IMAGE` · `MASK` · `BBOX` |
| [Split Bbox (mtb)](docs-cn/ports-04.md#node-37) | `Split Bbox (mtb)` | 1 / 0 | `INT` |
| [Uncrop (mtb)](docs-cn/ports-04.md#node-38) | `Uncrop (mtb)` | 4 / 0 | `IMAGE` |
| [Upscale Bbox By (mtb)](docs-cn/ports-04.md#node-39) | `Upscale Bbox By (mtb)` | 2 / 0 | `BBOX` |
| [Curve (mtb)](docs-cn/ports-04.md#node-40) | `Curve (mtb)` | 1 / 0 | `FLOAT_CURVE` |
| [Curve To Float (mtb)](docs-cn/ports-05.md#node-41) | `Curve To Float (mtb)` | 2 / 0 | `FLOATS` · `FLOAT` |
| [Debug (mtb)](docs-cn/ports-05.md#node-42) | `Debug (mtb)` | 1 / 1 | 执行终点 |
| [Save Tensors (mtb)](docs-cn/ports-05.md#node-43) | `Save Tensors (mtb)` | 1 / 3 | 执行终点 |
| [Vae Decode (mtb)](docs-cn/ports-05.md#node-44) | `Vae Decode (mtb)` | 5 / 0 | `IMAGE` |
| [Face Swap (mtb)](docs-cn/ports-05.md#node-45) | `Face Swap (mtb)` | 5 / 1 | `IMAGE` |
| [Load Face Analysis Model (mtb)](docs-cn/ports-05.md#node-46) | `Load Face Analysis Model (mtb)` | 1 / 0 | `FACE_ANALYSIS_MODEL` |
| [Load Face Enhance Model (mtb)](docs-cn/ports-05.md#node-47) | `Load Face Enhance Model (mtb)` | 2 / 1 | `FACEENHANCE_MODEL` |
| [Load Face Swap Model (mtb)](docs-cn/ports-05.md#node-48) | `Load Face Swap Model (mtb)` | 1 / 0 | `FACESWAP_MODEL` |
| [Restore Face (mtb)](docs-cn/ports-05.md#node-49) | `Restore Face (mtb)` | 6 / 1 | `IMAGE` |
| [Filter Z (mtb)](docs-cn/ports-05.md#node-50) | `Filter Z (mtb)` | 5 / 0 | `IMAGE` |
| [Text To Image (mtb)](docs-cn/ports-06.md#node-51) | `Text To Image (mtb)` | 15 / 3 | `IMAGE` |
| [Unsplash Image (mtb)](docs-cn/ports-06.md#node-52) | `Unsplash Image (mtb)` | 3 / 1 | `IMAGE` |
| [Concat Images (mtb)](docs-cn/ports-06.md#node-53) | `Concat Images (mtb)` | 1 / 1 | `IMAGE` |
| [Image Remove Background Rembg (mtb)](docs-cn/ports-06.md#node-54) | `Image Remove Background Rembg (mtb)` | 7 / 0 | `IMAGE` · `MASK` |
| [Pick From Batch (mtb)](docs-cn/ports-06.md#node-55) | `Pick From Batch (mtb)` | 3 / 1 | `IMAGE` · `MASK` |
| [Save Image (mtb)](docs-cn/ports-06.md#node-56) | `Save Image (mtb)` | 2 / 0 | `IMAGE` |
| [Stack Images (mtb)](docs-cn/ports-06.md#node-57) | `Stack Images (mtb)` | 1 / 2 | `IMAGE` |
| [Latent Lerp (mtb)](docs-cn/ports-06.md#node-58) | `Latent Lerp (mtb)` | 3 / 0 | `LATENT` |
| [Fit Number (mtb)](docs-cn/ports-06.md#node-59) | `Fit Number (mtb)` | 7 / 0 | `FLOAT` |
| [Math Expression (mtb)](docs-cn/ports-06.md#node-60) | `Math Expression (mtb)` | 1 / 0 | `FLOAT` · `INT` |
| [Float To Number (mtb)](docs-cn/ports-07.md#node-61) | `Float To Number (mtb)` | 1 / 0 | `NUMBER` |
| [Int To Bool (mtb)](docs-cn/ports-07.md#node-62) | `Int To Bool (mtb)` | 1 / 0 | `BOOLEAN` |
| [Int To Number (mtb)](docs-cn/ports-07.md#node-63) | `Int To Number (mtb)` | 1 / 0 | `NUMBER` |
| [Postshot Export (mtb)](docs-cn/ports-07.md#node-64) | `Postshot Export (mtb)` | 3 / 0 | `STRING` |
| [Postshot Train (mtb)](docs-cn/ports-07.md#node-65) | `Postshot Train (mtb)` | 6 / 7 | `STRING` |
| [Model Pruner (mtb)](docs-cn/ports-07.md#node-66) | `Model Pruner (mtb)` | 11 / 3 | 执行终点 |
| [String Replace (mtb)](docs-cn/ports-07.md#node-67) | `String Replace (mtb)` | 4 / 0 | `STRING` |
| [Tensor Ops (mtb)](docs-cn/ports-07.md#node-68) | `Tensor Ops (mtb)` | 9 / 1 | `IMAGE` |
| [Deep Bump (mtb)](docs-cn/ports-07.md#node-69) | `Deep Bump (mtb)` | 5 / 1 | `IMAGE` |
| [Model Patch Seamless (mtb)](docs-cn/ports-07.md#node-70) | `Model Patch Seamless (mtb)` | 5 / 0 | `MODEL` |
| [Transform Image (mtb)](docs-cn/ports-08.md#node-71) | `Transform Image (mtb)` | 8 / 4 | `IMAGE` |
| [Apply Text Template (mtb)](docs-cn/ports-08.md#node-72) | `Apply Text Template (mtb)` | 1 / 0 | `STRING` |
| [Apply Vit Matte (mtb)](docs-cn/ports-08.md#node-73) | `Apply Vit Matte (mtb)` | 4 / 0 | `IMAGE` · `MASK` |
| [Auto Pan Equilateral (mtb)](docs-cn/ports-08.md#node-74) | `Auto Pan Equilateral (mtb)` | 7 / 3 | `IMAGE` |
| [Batch Float Math (mtb)](docs-cn/ports-08.md#node-75) | `Batch Float Math (mtb)` | 2 / 0 | `FLOATS` |
| [Boolean Not (mtb)](docs-cn/ports-08.md#node-76) | `Boolean Not (mtb)` | 1 / 0 | `BOOLEAN` |
| [End Clock (mtb)](docs-cn/ports-08.md#node-77) | `End Clock (mtb)` | 1 / 1 | `*` · `STRING` · `FLOAT` … |
| [Float To Floats (mtb)](docs-cn/ports-08.md#node-78) | `Float To Floats (mtb)` | 1 / 0 | `FLOATS` |
| [Floats To Float (mtb)](docs-cn/ports-08.md#node-79) | `Floats To Float (mtb)` | 1 / 0 | `FLOAT` |
| [Floats To Ints (mtb)](docs-cn/ports-08.md#node-80) | `Floats To Ints (mtb)` | 1 / 0 | `INTS` · `INT` |
| [Get Item (mtb)](docs-cn/ports-09.md#node-81) | `Get Item (mtb)` | 2 / 0 | `*` |
| [Match Dimensions (mtb)](docs-cn/ports-09.md#node-82) | `Match Dimensions (mtb)` | 3 / 0 | `IMAGE` · `INT` |
| [Start Clock (mtb)](docs-cn/ports-09.md#node-83) | `Start Clock (mtb)` | 2 / 1 | `*` · `STRING` |
| [To Device (mtb)](docs-cn/ports-09.md#node-84) | `To Device (mtb)` | 2 / 2 | `IMAGE` · `MASK` |
| [Generate Trimap (mtb)](docs-cn/ports-09.md#node-85) | `Generate Trimap (mtb)` | 3 / 0 | `IMAGE` |
| [Load Vit Matte Model (mtb)](docs-cn/ports-09.md#node-86) | `Load Vit Matte Model (mtb)` | 2 / 0 | `VITMATTE_MODEL` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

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
