# Comfy MTB · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Curve To Float (mtb)](#node-41) | `Curve To Float (mtb)` | 2 / 0 | `FLOATS` · `FLOAT` |
| [Debug (mtb)](#node-42) | `Debug (mtb)` | 1 / 1 | 执行终点 |
| [Save Tensors (mtb)](#node-43) | `Save Tensors (mtb)` | 1 / 3 | 执行终点 |
| [Vae Decode (mtb)](#node-44) | `Vae Decode (mtb)` | 5 / 0 | `IMAGE` |
| [Face Swap (mtb)](#node-45) | `Face Swap (mtb)` | 5 / 1 | `IMAGE` |
| [Load Face Analysis Model (mtb)](#node-46) | `Load Face Analysis Model (mtb)` | 1 / 0 | `FACE_ANALYSIS_MODEL` |
| [Load Face Enhance Model (mtb)](#node-47) | `Load Face Enhance Model (mtb)` | 2 / 1 | `FACEENHANCE_MODEL` |
| [Load Face Swap Model (mtb)](#node-48) | `Load Face Swap Model (mtb)` | 1 / 0 | `FACESWAP_MODEL` |
| [Restore Face (mtb)](#node-49) | `Restore Face (mtb)` | 6 / 1 | `IMAGE` |
| [Filter Z (mtb)](#node-50) | `Filter Z (mtb)` | 5 / 0 | `IMAGE` |

<a name="node-41"></a>

### Curve To Float (mtb)

工作流标识 `Curve To Float (mtb)`　·　菜单 `mtb/curve`

![Curve To Float (mtb) · 接线图](art/node-041.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `curve` | `FLOAT_CURVE` | 接线输入 |
| 必填 | `steps` | `INT` | 整数 |
| 输出 1 | `FLOATS` | `FLOATS` | — |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-42"></a>

### Debug (mtb)

工作流标识 `Debug (mtb)`　·　菜单 `mtb/debug`

![Debug (mtb) · 接线图](art/node-042.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `output_to_console` | `BOOLEAN` | 布尔值 |
| 可选 | `as_detailed_types` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-43"></a>

### Save Tensors (mtb)

工作流标识 `Save Tensors (mtb)`　·　菜单 `mtb/debug`

![Save Tensors (mtb) · 接线图](art/node-043.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |

可作为工作流执行终点。

<a name="node-44"></a>

### Vae Decode (mtb)

工作流标识 `Vae Decode (mtb)`　·　菜单 `mtb/decode`

![Vae Decode (mtb) · 接线图](art/node-044.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `seamless_model` | `BOOLEAN` | 布尔值 |
| 必填 | `use_tiling_decoder` | `BOOLEAN` | 布尔值 |
| 必填 | `tile_size` | `INT` | 320 ～ 4096 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-45"></a>

### Face Swap (mtb)

工作流标识 `Face Swap (mtb)`　·　菜单 `mtb/facetools`

![Face Swap (mtb) · 接线图](art/node-045.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `reference` | `IMAGE` | 图像批次 |
| 必填 | `faces_index` | `STRING` | 文本 |
| 必填 | `faceanalysis_model` | `FACE_ANALYSIS_MODEL` | — |
| 必填 | `faceswap_model` | `FACESWAP_MODEL` | — |
| 可选 | `preserve_alpha` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-46"></a>

### Load Face Analysis Model (mtb)

工作流标识 `Load Face Analysis Model (mtb)`　·　菜单 `mtb/facetools`

![Load Face Analysis Model (mtb) · 接线图](art/node-046.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `faceswap_model` | `COMBO` | 下拉选项 |
| 输出 1 | `FACE_ANALYSIS_MODEL` | `FACE_ANALYSIS_MODEL` | — |

<a name="node-47"></a>

### Load Face Enhance Model (mtb)

工作流标识 `Load Face Enhance Model (mtb)`　·　菜单 `mtb/facetools`

![Load Face Enhance Model (mtb) · 接线图](art/node-047.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `upscale` | `INT` | 整数 |
| 可选 | `bg_upsampler` | `UPSCALE_MODEL` | — |
| 输出 1 | `model` | `FACEENHANCE_MODEL` | — |

<a name="node-48"></a>

### Load Face Swap Model (mtb)

工作流标识 `Load Face Swap Model (mtb)`　·　菜单 `mtb/facetools`

![Load Face Swap Model (mtb) · 接线图](art/node-048.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `faceswap_model` | `COMBO` | 下拉选项 |
| 输出 1 | `FACESWAP_MODEL` | `FACESWAP_MODEL` | — |

<a name="node-49"></a>

### Restore Face (mtb)

工作流标识 `Restore Face (mtb)`　·　菜单 `mtb/facetools`

![Restore Face (mtb) · 接线图](art/node-049.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `model` | `FACEENHANCE_MODEL` | — |
| 必填 | `aligned` | `BOOLEAN` | 布尔值 |
| 必填 | `only_center_face` | `BOOLEAN` | 布尔值 |
| 必填 | `weight` | `FLOAT` | 浮点数 |
| 必填 | `save_tmp_steps` | `BOOLEAN` | 布尔值 |
| 可选 | `preserve_alpha` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-50"></a>

### Filter Z (mtb)

工作流标识 `Filter Z (mtb)`　·　菜单 `mtb/filters`

![Filter Z (mtb) · 接线图](art/node-050.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `depth` | `IMAGE` | 图像批次 |
| 必填 | `to_black` | `BOOLEAN` | 布尔值 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
