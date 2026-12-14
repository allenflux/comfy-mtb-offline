# Comfy MTB · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Transform Image (mtb)](#node-71) | `Transform Image (mtb)` | 8 / 4 | `IMAGE` |
| [Apply Text Template (mtb)](#node-72) | `Apply Text Template (mtb)` | 1 / 0 | `STRING` |
| [Apply Vit Matte (mtb)](#node-73) | `Apply Vit Matte (mtb)` | 4 / 0 | `IMAGE` · `MASK` |
| [Auto Pan Equilateral (mtb)](#node-74) | `Auto Pan Equilateral (mtb)` | 7 / 3 | `IMAGE` |
| [Batch Float Math (mtb)](#node-75) | `Batch Float Math (mtb)` | 2 / 0 | `FLOATS` |
| [Boolean Not (mtb)](#node-76) | `Boolean Not (mtb)` | 1 / 0 | `BOOLEAN` |
| [End Clock (mtb)](#node-77) | `End Clock (mtb)` | 1 / 1 | `*` · `STRING` · `FLOAT` … |
| [Float To Floats (mtb)](#node-78) | `Float To Floats (mtb)` | 1 / 0 | `FLOATS` |
| [Floats To Float (mtb)](#node-79) | `Floats To Float (mtb)` | 1 / 0 | `FLOAT` |
| [Floats To Ints (mtb)](#node-80) | `Floats To Ints (mtb)` | 1 / 0 | `INTS` · `INT` |

<a name="node-71"></a>

### Transform Image (mtb)

工作流标识 `Transform Image (mtb)`　·　菜单 `mtb/transform`

![Transform Image (mtb) · 接线图](art/node-071.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `x` | `FLOAT` | -4096 ～ 4096 |
| 必填 | `y` | `FLOAT` | -4096 ～ 4096 |
| 必填 | `zoom` | `FLOAT` | 浮点数 |
| 必填 | `angle` | `FLOAT` | -360 ～ 360 |
| 必填 | `shear` | `FLOAT` | -4096 ～ 4096 |
| 必填 | `border_handling` | `COMBO` | 下拉选项 |
| 必填 | `constant_color` | `COLOR` | — |
| 可选 | `filter_type` | `COMBO` | 下拉选项 |
| 可选 | `stretch_x` | `FLOAT` | 0.001 ～ 10.0 |
| 可选 | `stretch_y` | `FLOAT` | 0.001 ～ 10.0 |
| 可选 | `use_normalized` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-72"></a>

### Apply Text Template (mtb)

工作流标识 `Apply Text Template (mtb)`　·　菜单 `mtb/utils`

![Apply Text Template (mtb) · 接线图](art/node-072.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `template` | `STRING` | 文本 |
| 输出 1 | `string` | `STRING` | 文本 |

<a name="node-73"></a>

### Apply Vit Matte (mtb)

工作流标识 `Apply Vit Matte (mtb)`　·　菜单 `mtb/utils`

![Apply Vit Matte (mtb) · 接线图](art/node-073.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `VITMATTE_MODEL` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `trimap` | `IMAGE` | 图像批次 |
| 必填 | `returns` | `COMBO` | 下拉选项 |
| 输出 1 | `image (rgba)` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-74"></a>

### Auto Pan Equilateral (mtb)

工作流标识 `Auto Pan Equilateral (mtb)`　·　菜单 `mtb/utils`

![Auto Pan Equilateral (mtb) · 接线图](art/node-074.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `equilateral_image` | `IMAGE` | 图像批次 |
| 必填 | `fovX` | `FLOAT` | 浮点数 |
| 必填 | `fovY` | `FLOAT` | 浮点数 |
| 必填 | `elevation` | `FLOAT` | 浮点数 |
| 必填 | `frame_count` | `INT` | 整数 |
| 必填 | `width` | `INT` | 整数 |
| 必填 | `height` | `INT` | 整数 |
| 可选 | `floats_fovX` | `FLOATS` | — |
| 可选 | `floats_fovY` | `FLOATS` | — |
| 可选 | `floats_elevation` | `FLOATS` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-75"></a>

### Batch Float Math (mtb)

工作流标识 `Batch Float Math (mtb)`　·　菜单 `mtb/utils`

![Batch Float Math (mtb) · 接线图](art/node-075.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `reverse` | `BOOLEAN` | 布尔值 |
| 必填 | `operation` | `COMBO` | `add` / `sub` / `mul` / `div` / `pow` / `abs` |
| 输出 1 | `FLOATS` | `FLOATS` | — |

<a name="node-76"></a>

### Boolean Not (mtb)

工作流标识 `Boolean Not (mtb)`　·　菜单 `mtb/utils`

![Boolean Not (mtb) · 接线图](art/node-076.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bool_in` | `BOOLEAN` | 布尔值 |
| 输出 1 | `inverted_bool` | `BOOLEAN` | 布尔值 |

<a name="node-77"></a>

### End Clock (mtb)

工作流标识 `End Clock (mtb)`　·　菜单 `mtb/utils`

![End Clock (mtb) · 接线图](art/node-077.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clock_id` | `STRING` | 接线输入 |
| 可选 | `passthrough` | `*` | 通配类型 |
| 输出 1 | `passthrough` | `*` | 通配类型 |
| 输出 2 | `name` | `STRING` | 文本 |
| 输出 3 | `seconds` | `FLOAT` | 浮点数 |
| 输出 4 | `milliseconds` | `INT` | 整数 |

<a name="node-78"></a>

### Float To Floats (mtb)

工作流标识 `Float To Floats (mtb)`　·　菜单 `mtb/utils`

![Float To Floats (mtb) · 接线图](art/node-078.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `float` | `FLOAT` | 接线输入 |
| 输出 1 | `floats` | `FLOATS` | — |

<a name="node-79"></a>

### Floats To Float (mtb)

工作流标识 `Floats To Float (mtb)`　·　菜单 `mtb/utils`

![Floats To Float (mtb) · 接线图](art/node-079.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `floats` | `FLOATS` | — |
| 输出 1 | `float` | `FLOAT` | 浮点数 |

<a name="node-80"></a>

### Floats To Ints (mtb)

工作流标识 `Floats To Ints (mtb)`　·　菜单 `mtb/utils`

![Floats To Ints (mtb) · 接线图](art/node-080.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `floats` | `FLOATS` | 接线输入 |
| 输出 1 | `INTS` | `INTS` | — |
| 输出 2 | `INT` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
