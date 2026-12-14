# comfy\_mtb · 接线图册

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

```mermaid
flowchart LR
    N["Transform Image (mtb)"]
    A["image · IMAGE<br/>x · FLOAT<br/>y · FLOAT<br/>zoom · FLOAT<br/>另有 4 项"] -->|必填| N
    B["filter_type · COMBO<br/>stretch_x · FLOAT<br/>stretch_y · FLOAT<br/>use_normalized · BOOLEAN"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Apply Text Template (mtb)"]
    A["template · STRING"] -->|必填| N
    N -->|输出| Z["string · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `template` | `STRING` | 文本 |
| 输出 1 | `string` | `STRING` | 文本 |

<a name="node-73"></a>

### Apply Vit Matte (mtb)

工作流标识 `Apply Vit Matte (mtb)`　·　菜单 `mtb/utils`

```mermaid
flowchart LR
    N["Apply Vit Matte (mtb)"]
    A["model · VITMATTE_MODEL<br/>image · IMAGE<br/>trimap · IMAGE<br/>returns · COMBO"] -->|必填| N
    N -->|输出| Z["image (rgba) · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Auto Pan Equilateral (mtb)"]
    A["equilateral_image · IMAGE<br/>fovX · FLOAT<br/>fovY · FLOAT<br/>elevation · FLOAT<br/>另有 3 项"] -->|必填| N
    B["floats_fovX · FLOATS<br/>floats_fovY · FLOATS<br/>floats_elevation · FLOATS"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Batch Float Math (mtb)"]
    A["reverse · BOOLEAN<br/>operation · COMBO"] -->|必填| N
    N -->|输出| Z["FLOATS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `reverse` | `BOOLEAN` | 布尔值 |
| 必填 | `operation` | `COMBO` | `add` / `sub` / `mul` / `div` / `pow` / `abs` |
| 输出 1 | `FLOATS` | `FLOATS` | — |

<a name="node-76"></a>

### Boolean Not (mtb)

工作流标识 `Boolean Not (mtb)`　·　菜单 `mtb/utils`

```mermaid
flowchart LR
    N["Boolean Not (mtb)"]
    A["bool_in · BOOLEAN"] -->|必填| N
    N -->|输出| Z["inverted_bool · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bool_in` | `BOOLEAN` | 布尔值 |
| 输出 1 | `inverted_bool` | `BOOLEAN` | 布尔值 |

<a name="node-77"></a>

### End Clock (mtb)

工作流标识 `End Clock (mtb)`　·　菜单 `mtb/utils`

```mermaid
flowchart LR
    N["End Clock (mtb)"]
    A["clock_id · STRING"] -->|必填| N
    B["passthrough · *"] -->|可选| N
    N -->|输出| Z["passthrough · *<br/>name · STRING<br/>seconds · FLOAT<br/>milliseconds · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Float To Floats (mtb)"]
    A["float · FLOAT"] -->|必填| N
    N -->|输出| Z["floats · FLOATS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `float` | `FLOAT` | 接线输入 |
| 输出 1 | `floats` | `FLOATS` | — |

<a name="node-79"></a>

### Floats To Float (mtb)

工作流标识 `Floats To Float (mtb)`　·　菜单 `mtb/utils`

```mermaid
flowchart LR
    N["Floats To Float (mtb)"]
    A["floats · FLOATS"] -->|必填| N
    N -->|输出| Z["float · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `floats` | `FLOATS` | — |
| 输出 1 | `float` | `FLOAT` | 浮点数 |

<a name="node-80"></a>

### Floats To Ints (mtb)

工作流标识 `Floats To Ints (mtb)`　·　菜单 `mtb/utils`

```mermaid
flowchart LR
    N["Floats To Ints (mtb)"]
    A["floats · FLOATS"] -->|必填| N
    N -->|输出| Z["INTS<br/>INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `floats` | `FLOATS` | 接线输入 |
| 输出 1 | `INTS` | `INTS` | — |
| 输出 2 | `INT` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
