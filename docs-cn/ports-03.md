# comfy\_mtb · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Batch Sequence Plus (mtb)](#node-21) | `Batch Sequence Plus (mtb)` | 3 / 0 | `IMAGE` |
| [Batch Shake (mtb)](#node-22) | `Batch Shake (mtb)` | 8 / 0 | `IMAGE` · `FLOATS` |
| [Batch Shape (mtb)](#node-23) | `Batch Shape (mtb)` | 11 / 0 | `IMAGE` |
| [Batch Time Wrap (mtb)](#node-24) | `Batch Time Wrap (mtb)` | 3 / 0 | `IMAGE` · `FLOATS` |
| [Batch2d Transform (mtb)](#node-25) | `Batch2d Transform (mtb)` | 3 / 6 | `IMAGE` |
| [Plot Batch Float (mtb)](#node-26) | `Plot Batch Float (mtb)` | 5 / 0 | `IMAGE` |
| [Color Input (mtb)](#node-27) | `Color Input (mtb)` | 1 / 0 | `COLOR` |
| [Interpolate Clip Sequential (mtb)](#node-28) | `Interpolate Clip Sequential (mtb)` | 4 / 0 | `CONDITIONING` |
| [Interpolate Condition (mtb)](#node-29) | `Interpolate Condition (mtb)` | 1 / 0 | `CONDITIONING` |
| [Smart Step (mtb)](#node-30) | `Smart Step (mtb)` | 3 / 0 | `INT` |

<a name="node-21"></a>

### Batch Sequence Plus (mtb)

工作流标识 `Batch Sequence Plus (mtb)`　·　菜单 `mtb/batch`

```mermaid
flowchart LR
    N["Batch Sequence Plus (mtb)"]
    A["transition · COMBO<br/>overlap_frames · INT<br/>reverse · BOOLEAN"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `transition` | `COMBO` | 下拉选项 |
| 必填 | `overlap_frames` | `INT` | 0 ～ 120 |
| 必填 | `reverse` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-22"></a>

### Batch Shake (mtb)

工作流标识 `Batch Shake (mtb)`　·　菜单 `mtb/batch`

```mermaid
flowchart LR
    N["Batch Shake (mtb)"]
    A["images · IMAGE<br/>position_amount_x · FLOAT<br/>position_amount_y · FLOAT<br/>rotation_amount · FLOAT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>pos_x · FLOATS<br/>pos_y · FLOATS<br/>rot · FLOATS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `position_amount_x` | `FLOAT` | 浮点数 |
| 必填 | `position_amount_y` | `FLOAT` | 浮点数 |
| 必填 | `rotation_amount` | `FLOAT` | 浮点数 |
| 必填 | `frequency` | `FLOAT` | 浮点数 |
| 必填 | `frequency_divider` | `FLOAT` | 浮点数 |
| 必填 | `octaves` | `INT` | 整数 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `pos_x` | `FLOATS` | — |
| 输出 3 | `pos_y` | `FLOATS` | — |
| 输出 4 | `rot` | `FLOATS` | — |

<a name="node-23"></a>

### Batch Shape (mtb)

工作流标识 `Batch Shape (mtb)`　·　菜单 `mtb/batch`

```mermaid
flowchart LR
    N["Batch Shape (mtb)"]
    A["count · INT<br/>shape · COMBO<br/>image_width · INT<br/>image_height · INT<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `count` | `INT` | 整数 |
| 必填 | `shape` | `COMBO` | 下拉选项 |
| 必填 | `image_width` | `INT` | 整数 |
| 必填 | `image_height` | `INT` | 整数 |
| 必填 | `shape_size` | `INT` | 整数 |
| 必填 | `color` | `COLOR` | — |
| 必填 | `bg_color` | `COLOR` | — |
| 必填 | `shade_color` | `COLOR` | — |
| 必填 | `thickness` | `INT` | 整数 |
| 必填 | `shadex` | `FLOAT` | 浮点数 |
| 必填 | `shadey` | `FLOAT` | 浮点数 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-24"></a>

### Batch Time Wrap (mtb)

工作流标识 `Batch Time Wrap (mtb)`　·　菜单 `mtb/batch`

```mermaid
flowchart LR
    N["Batch Time Wrap (mtb)"]
    A["target_count · INT<br/>frames · IMAGE<br/>curve · FLOATS"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>interpolated_floats · FLOATS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `target_count` | `INT` | 整数 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `curve` | `FLOATS` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `interpolated_floats` | `FLOATS` | — |

<a name="node-25"></a>

### Batch2d Transform (mtb)

工作流标识 `Batch2d Transform (mtb)`　·　菜单 `mtb/batch`

```mermaid
flowchart LR
    N["Batch2d Transform (mtb)"]
    A["image · IMAGE<br/>border_handling · COMBO<br/>constant_color · COLOR"] -->|必填| N
    B["x · FLOATS<br/>y · FLOATS<br/>zoom · FLOATS<br/>angle · FLOATS<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `border_handling` | `COMBO` | 下拉选项 |
| 必填 | `constant_color` | `COLOR` | — |
| 可选 | `x` | `FLOATS` | — |
| 可选 | `y` | `FLOATS` | — |
| 可选 | `zoom` | `FLOATS` | — |
| 可选 | `angle` | `FLOATS` | — |
| 可选 | `shear` | `FLOATS` | — |
| 可选 | `use_normalized` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-26"></a>

### Plot Batch Float (mtb)

工作流标识 `Plot Batch Float (mtb)`　·　菜单 `mtb/batch`

```mermaid
flowchart LR
    N["Plot Batch Float (mtb)"]
    A["width · INT<br/>height · INT<br/>point_size · INT<br/>seed · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["plot · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 整数 |
| 必填 | `height` | `INT` | 整数 |
| 必填 | `point_size` | `INT` | 整数 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `start_at_zero` | `BOOLEAN` | 布尔值 |
| 输出 1 | `plot` | `IMAGE` | 图像批次 |

<a name="node-27"></a>

### Color Input (mtb)

工作流标识 `Color Input (mtb)`　·　菜单 `mtb/color`

```mermaid
flowchart LR
    N["Color Input (mtb)"]
    A["color · MTB_COLOR"] -->|必填| N
    N -->|输出| Z["COLOR"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `color` | `MTB_COLOR` | — |
| 输出 1 | `COLOR` | `COLOR` | — |

<a name="node-28"></a>

### Interpolate Clip Sequential (mtb)

工作流标识 `Interpolate Clip Sequential (mtb)`　·　菜单 `mtb/conditioning`

```mermaid
flowchart LR
    N["Interpolate Clip Sequential (mtb)"]
    A["base_text · STRING<br/>text_to_replace · STRING<br/>clip · CLIP<br/>interpolation_strength · FLOAT"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_text` | `STRING` | 文本 |
| 必填 | `text_to_replace` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `interpolation_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-29"></a>

### Interpolate Condition (mtb)

工作流标识 `Interpolate Condition (mtb)`　·　菜单 `mtb/conditioning`

```mermaid
flowchart LR
    N["Interpolate Condition (mtb)"]
    A["blend · FLOAT"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `blend` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-30"></a>

### Smart Step (mtb)

工作流标识 `Smart Step (mtb)`　·　菜单 `mtb/conditioning`

```mermaid
flowchart LR
    N["Smart Step (mtb)"]
    A["step · INT<br/>start_percent · INT<br/>end_percent · INT"] -->|必填| N
    N -->|输出| Z["step · INT<br/>start · INT<br/>end · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `step` | `INT` | 1 ～ 10000 |
| 必填 | `start_percent` | `INT` | 0 ～ 100 |
| 必填 | `end_percent` | `INT` | 0 ～ 100 |
| 输出 1 | `step` | `INT` | 整数 |
| 输出 2 | `start` | `INT` | 整数 |
| 输出 3 | `end` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
