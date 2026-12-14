# Comfy MTB · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Text To Image (mtb)](#node-51) | `Text To Image (mtb)` | 15 / 3 | `IMAGE` |
| [Unsplash Image (mtb)](#node-52) | `Unsplash Image (mtb)` | 3 / 1 | `IMAGE` |
| [Concat Images (mtb)](#node-53) | `Concat Images (mtb)` | 1 / 1 | `IMAGE` |
| [Image Remove Background Rembg (mtb)](#node-54) | `Image Remove Background Rembg (mtb)` | 7 / 0 | `IMAGE` · `MASK` |
| [Pick From Batch (mtb)](#node-55) | `Pick From Batch (mtb)` | 3 / 1 | `IMAGE` · `MASK` |
| [Save Image (mtb)](#node-56) | `Save Image (mtb)` | 2 / 0 | `IMAGE` |
| [Stack Images (mtb)](#node-57) | `Stack Images (mtb)` | 1 / 2 | `IMAGE` |
| [Latent Lerp (mtb)](#node-58) | `Latent Lerp (mtb)` | 3 / 0 | `LATENT` |
| [Fit Number (mtb)](#node-59) | `Fit Number (mtb)` | 7 / 0 | `FLOAT` |
| [Math Expression (mtb)](#node-60) | `Math Expression (mtb)` | 1 / 0 | `FLOAT` · `INT` |

<a name="node-51"></a>

### Text To Image (mtb)

工作流标识 `Text To Image (mtb)`　·　菜单 `mtb/generate`

![Text To Image (mtb) · 接线图](art/node-051.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `font` | `COMBO` | 下拉选项 |
| 必填 | `wrap` | `BOOLEAN` | 布尔值 |
| 必填 | `trim` | `BOOLEAN` | 布尔值 |
| 必填 | `line_height` | `FLOAT` | 浮点数 |
| 必填 | `font_size` | `INT` | 1 ～ 2500 |
| 必填 | `width` | `INT` | 1 ～ 8096 |
| 必填 | `height` | `INT` | 1 ～ 8096 |
| 必填 | `color` | `COLOR` | — |
| 必填 | `background` | `COLOR` | — |
| 必填 | `h_align` | `COMBO` | 下拉选项 |
| 必填 | `v_align` | `COMBO` | 下拉选项 |
| 必填 | `h_offset` | `INT` | 0 ～ 8096 |
| 必填 | `v_offset` | `INT` | 0 ～ 8096 |
| 必填 | `h_coverage` | `INT` | 1 ～ 100 |
| 可选 | `whisper_chunks` | `WHISPER_CHUNKS` | — |
| 可选 | `fps` | `INT` | 1 ～ 60 |
| 可选 | `fade_duration` | `FLOAT` | 0.0 ～ 5.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-52"></a>

### Unsplash Image (mtb)

工作流标识 `Unsplash Image (mtb)`　·　菜单 `mtb/generate`

![Unsplash Image (mtb) · 接线图](art/node-052.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 0 ～ 8096 |
| 必填 | `height` | `INT` | 0 ～ 8096 |
| 必填 | `random_seed` | `INT` | 0 ～ 100000.0 |
| 可选 | `keyword` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-53"></a>

### Concat Images (mtb)

工作流标识 `Concat Images (mtb)`　·　菜单 `mtb/image`

![Concat Images (mtb) · 接线图](art/node-053.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `reverse` | `BOOLEAN` | 布尔值 |
| 可选 | `on_mismatch` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-54"></a>

### Image Remove Background Rembg (mtb)

工作流标识 `Image Remove Background Rembg (mtb)`　·　菜单 `mtb/image`

![Image Remove Background Rembg (mtb) · 接线图](art/node-054.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `alpha_matting` | `BOOLEAN` | 布尔值 |
| 必填 | `alpha_matting_foreground_threshold` | `INT` | 0 ～ 255 |
| 必填 | `alpha_matting_background_threshold` | `INT` | 0 ～ 255 |
| 必填 | `alpha_matting_erode_size` | `INT` | 0 ～ 255 |
| 必填 | `post_process_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `bgcolor` | `COLOR` | — |
| 输出 1 | `Image (rgba)` | `IMAGE` | 图像批次 |
| 输出 2 | `Mask` | `MASK` | 遮罩 |
| 输出 3 | `Image` | `IMAGE` | 图像批次 |

<a name="node-55"></a>

### Pick From Batch (mtb)

工作流标识 `Pick From Batch (mtb)`　·　菜单 `mtb/image utils`

![Pick From Batch (mtb) · 接线图](art/node-055.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `from_direction` | `COMBO` | 下拉选项 |
| 必填 | `count` | `INT` | 整数 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-56"></a>

### Save Image (mtb)

工作流标识 `Save Image (mtb)`　·　菜单 `mtb/image utils`

![Save Image (mtb) · 接线图](art/node-056.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-57"></a>

### Stack Images (mtb)

工作流标识 `Stack Images (mtb)`　·　菜单 `mtb/image utils`

![Stack Images (mtb) · 接线图](art/node-057.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vertical` | `BOOLEAN` | 布尔值 |
| 可选 | `match_method` | `COMBO` | 下拉选项 |
| 可选 | `output_rgb` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-58"></a>

### Latent Lerp (mtb)

工作流标识 `Latent Lerp (mtb)`　·　菜单 `mtb/latent`

![Latent Lerp (mtb) · 接线图](art/node-058.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `A` | `LATENT` | 潜空间样本 |
| 必填 | `B` | `LATENT` | 潜空间样本 |
| 必填 | `t` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-59"></a>

### Fit Number (mtb)

工作流标识 `Fit Number (mtb)`　·　菜单 `mtb/math`

![Fit Number (mtb) · 接线图](art/node-059.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 接线输入 |
| 必填 | `clamp` | `BOOLEAN` | 布尔值 |
| 必填 | `source_min` | `FLOAT` | 浮点数 |
| 必填 | `source_max` | `FLOAT` | 浮点数 |
| 必填 | `target_min` | `FLOAT` | 浮点数 |
| 必填 | `target_max` | `FLOAT` | 浮点数 |
| 必填 | `easing` | `COMBO` | 下拉选项 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-60"></a>

### Math Expression (mtb)

工作流标识 `Math Expression (mtb)`　·　菜单 `mtb/math`

![Math Expression (mtb) · 接线图](art/node-060.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `expression` | `STRING` | 文本 |
| 输出 1 | `result (float)` | `FLOAT` | 浮点数 |
| 输出 2 | `result (int)` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
