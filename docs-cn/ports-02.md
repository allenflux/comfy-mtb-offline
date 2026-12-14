# Comfy MTB · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Get Batch From History (mtb)](#node-11) | `Get Batch From History (mtb)` | 4 / 1 | `IMAGE` |
| [Batch Float (mtb)](#node-12) | `Batch Float (mtb)` | 5 / 0 | `FLOATS` |
| [Batch Float Assemble (mtb)](#node-13) | `Batch Float Assemble (mtb)` | 1 / 0 | `FLOATS` |
| [Batch Float Fill (mtb)](#node-14) | `Batch Float Fill (mtb)` | 4 / 0 | `FLOATS` |
| [Batch Float Fit (mtb)](#node-15) | `Batch Float Fit (mtb)` | 8 / 0 | `FLOATS` |
| [Batch Float Normalize (mtb)](#node-16) | `Batch Float Normalize (mtb)` | 1 / 0 | `FLOATS` |
| [Batch From Folder (mtb)](#node-17) | `Batch From Folder (mtb)` | 5 / 1 | `IMAGE` |
| [Batch Make (mtb)](#node-18) | `Batch Make (mtb)` | 2 / 1 | `IMAGE` |
| [Batch Merge (mtb)](#node-19) | `Batch Merge (mtb)` | 2 / 0 | `IMAGE` |
| [Batch Sequence (mtb)](#node-20) | `Batch Sequence (mtb)` | 1 / 0 | `IMAGE` |

<a name="node-11"></a>

### Get Batch From History (mtb)

工作流标识 `Get Batch From History (mtb)`　·　菜单 `mtb/animation`

![Get Batch From History (mtb) · 接线图](art/node-011.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 必填 | `count` | `INT` | 整数 |
| 必填 | `offset` | `INT` | 整数 |
| 必填 | `internal_count` | `INT` | 整数 |
| 可选 | `passthrough_image` | `IMAGE` | 图像批次 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-12"></a>

### Batch Float (mtb)

工作流标识 `Batch Float (mtb)`　·　菜单 `mtb/batch`

![Batch Float (mtb) · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | `Single` / `Steps` |
| 必填 | `count` | `INT` | 整数 |
| 必填 | `min` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `max` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `easing` | `COMBO` | 下拉选项 |
| 输出 1 | `FLOATS` | `FLOATS` | — |

<a name="node-13"></a>

### Batch Float Assemble (mtb)

工作流标识 `Batch Float Assemble (mtb)`　·　菜单 `mtb/batch`

![Batch Float Assemble (mtb) · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `reverse` | `BOOLEAN` | 布尔值 |
| 输出 1 | `FLOATS` | `FLOATS` | — |

<a name="node-14"></a>

### Batch Float Fill (mtb)

工作流标识 `Batch Float Fill (mtb)`　·　菜单 `mtb/batch`

![Batch Float Fill (mtb) · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `floats` | `FLOATS` | — |
| 必填 | `direction` | `COMBO` | `head` / `tail` |
| 必填 | `value` | `FLOAT` | 浮点数 |
| 必填 | `count` | `INT` | 整数 |
| 输出 1 | `FLOATS` | `FLOATS` | — |

<a name="node-15"></a>

### Batch Float Fit (mtb)

工作流标识 `Batch Float Fit (mtb)`　·　菜单 `mtb/batch`

![Batch Float Fit (mtb) · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `values` | `FLOATS` | 接线输入 |
| 必填 | `clamp` | `BOOLEAN` | 布尔值 |
| 必填 | `auto_compute_source` | `BOOLEAN` | 布尔值 |
| 必填 | `source_min` | `FLOAT` | 浮点数 |
| 必填 | `source_max` | `FLOAT` | 浮点数 |
| 必填 | `target_min` | `FLOAT` | 浮点数 |
| 必填 | `target_max` | `FLOAT` | 浮点数 |
| 必填 | `easing` | `COMBO` | 下拉选项 |
| 输出 1 | `FLOATS` | `FLOATS` | — |

<a name="node-16"></a>

### Batch Float Normalize (mtb)

工作流标识 `Batch Float Normalize (mtb)`　·　菜单 `mtb/batch`

![Batch Float Normalize (mtb) · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `floats` | `FLOATS` | — |
| 输出 1 | `normalized_floats` | `FLOATS` | — |

<a name="node-17"></a>

### Batch From Folder (mtb)

工作流标识 `Batch From Folder (mtb)`　·　菜单 `mtb/batch`

![Batch From Folder (mtb) · 接线图](art/node-017.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 必填 | `folder_path` | `STRING` | 文本 |
| 必填 | `mode` | `COMBO` | `latest` / `oldest` / `random` |
| 必填 | `count` | `INT` | 1 ～ 1000 |
| 必填 | `filter` | `STRING` | 文本 |
| 可选 | `passthrough_image` | `IMAGE` | 图像批次 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-18"></a>

### Batch Make (mtb)

工作流标识 `Batch Make (mtb)`　·　菜单 `mtb/batch`

![Batch Make (mtb) · 接线图](art/node-018.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `count` | `INT` | 整数 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-19"></a>

### Batch Merge (mtb)

工作流标识 `Batch Merge (mtb)`　·　菜单 `mtb/batch`

![Batch Merge (mtb) · 接线图](art/node-019.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `fusion_mode` | `COMBO` | 下拉选项 |
| 必填 | `fill` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-20"></a>

### Batch Sequence (mtb)

工作流标识 `Batch Sequence (mtb)`　·　菜单 `mtb/batch`

![Batch Sequence (mtb) · 接线图](art/node-020.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `reverse` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
