# comfy\_mtb · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Styles Loader (mtb)](#node-31) | `Styles Loader (mtb)` | 1 / 0 | `STRING` |
| [Any To String (mtb)](#node-32) | `Any To String (mtb)` | 1 / 0 | `STRING` |
| [Bbox (mtb)](#node-33) | `Bbox (mtb)` | 4 / 0 | `BBOX` |
| [BBox Force Dimensions (mtb)](#node-34) | `BBox Force Dimensions (mtb)` | 4 / 1 | `BBOX` |
| [Bbox From Mask (mtb)](#node-35) | `Bbox From Mask (mtb)` | 2 / 1 | `BBOX` · `IMAGE` |
| [Crop (mtb)](#node-36) | `Crop (mtb)` | 1 / 6 | `IMAGE` · `MASK` · `BBOX` |
| [Split Bbox (mtb)](#node-37) | `Split Bbox (mtb)` | 1 / 0 | `INT` |
| [Uncrop (mtb)](#node-38) | `Uncrop (mtb)` | 4 / 0 | `IMAGE` |
| [Upscale Bbox By (mtb)](#node-39) | `Upscale Bbox By (mtb)` | 2 / 0 | `BBOX` |
| [Curve (mtb)](#node-40) | `Curve (mtb)` | 1 / 0 | `FLOAT_CURVE` |

<a name="node-31"></a>

### Styles Loader (mtb)

工作流标识 `Styles Loader (mtb)`　·　菜单 `mtb/conditioning`

```mermaid
flowchart LR
    N["Styles Loader (mtb)"]
    A["style_name · COMBO"] -->|必填| N
    N -->|输出| Z["positive · STRING<br/>negative · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `style_name` | `COMBO` | 下拉选项 |
| 输出 1 | `positive` | `STRING` | 文本 |
| 输出 2 | `negative` | `STRING` | 文本 |

<a name="node-32"></a>

### Any To String (mtb)

工作流标识 `Any To String (mtb)`　·　菜单 `mtb/converters`

```mermaid
flowchart LR
    N["Any To String (mtb)"]
    A["input · *"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `*` | 通配类型 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-33"></a>

### Bbox (mtb)

工作流标识 `Bbox (mtb)`　·　菜单 `mtb/crop`

```mermaid
flowchart LR
    N["Bbox (mtb)"]
    A["x · INT<br/>y · INT<br/>width · INT<br/>height · INT"] -->|必填| N
    N -->|输出| Z["BBOX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `x` | `INT` | 0 ～ 10000000 |
| 必填 | `y` | `INT` | 0 ～ 10000000 |
| 必填 | `width` | `INT` | 0 ～ 10000000 |
| 必填 | `height` | `INT` | 0 ～ 10000000 |
| 输出 1 | `BBOX` | `BBOX` | — |

<a name="node-34"></a>

### BBox Force Dimensions (mtb)

工作流标识 `BBox Force Dimensions (mtb)`　·　菜单 `mtb/crop`

```mermaid
flowchart LR
    N["BBox Force Dimensions (mtb)"]
    A["bbox · BBOX<br/>width · INT<br/>height · INT<br/>constrain_to_image · BOOLEAN"] -->|必填| N
    B["image · IMAGE"] -->|可选| N
    N -->|输出| Z["BBOX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bbox` | `BBOX` | — |
| 必填 | `width` | `INT` | 1 ～ 8192 |
| 必填 | `height` | `INT` | 1 ～ 8192 |
| 必填 | `constrain_to_image` | `BOOLEAN` | 布尔值 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `BBOX` | `BBOX` | — |

<a name="node-35"></a>

### Bbox From Mask (mtb)

工作流标识 `Bbox From Mask (mtb)`　·　菜单 `mtb/crop`

```mermaid
flowchart LR
    N["Bbox From Mask (mtb)"]
    A["mask · MASK<br/>invert · BOOLEAN"] -->|必填| N
    B["image · IMAGE"] -->|可选| N
    N -->|输出| Z["bbox · BBOX<br/>image (optional) · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `bbox` | `BBOX` | — |
| 输出 2 | `image (optional)` | `IMAGE` | 图像批次 |

<a name="node-36"></a>

### Crop (mtb)

工作流标识 `Crop (mtb)`　·　菜单 `mtb/crop`

```mermaid
flowchart LR
    N["Crop (mtb)"]
    A["image · IMAGE"] -->|必填| N
    B["mask · MASK<br/>x · INT<br/>y · INT<br/>width · INT<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>MASK<br/>BBOX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `x` | `INT` | 0 ～ 10000000 |
| 可选 | `y` | `INT` | 0 ～ 10000000 |
| 可选 | `width` | `INT` | 0 ～ 10000000 |
| 可选 | `height` | `INT` | 0 ～ 10000000 |
| 可选 | `bbox` | `BBOX` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |
| 输出 3 | `BBOX` | `BBOX` | — |

<a name="node-37"></a>

### Split Bbox (mtb)

工作流标识 `Split Bbox (mtb)`　·　菜单 `mtb/crop`

```mermaid
flowchart LR
    N["Split Bbox (mtb)"]
    A["bbox · BBOX"] -->|必填| N
    N -->|输出| Z["x · INT<br/>y · INT<br/>width · INT<br/>height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bbox` | `BBOX` | — |
| 输出 1 | `x` | `INT` | 整数 |
| 输出 2 | `y` | `INT` | 整数 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |

<a name="node-38"></a>

### Uncrop (mtb)

工作流标识 `Uncrop (mtb)`　·　菜单 `mtb/crop`

```mermaid
flowchart LR
    N["Uncrop (mtb)"]
    A["image · IMAGE<br/>crop_image · IMAGE<br/>bbox · BBOX<br/>border_blending · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `crop_image` | `IMAGE` | 图像批次 |
| 必填 | `bbox` | `BBOX` | — |
| 必填 | `border_blending` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-39"></a>

### Upscale Bbox By (mtb)

工作流标识 `Upscale Bbox By (mtb)`　·　菜单 `mtb/crop`

```mermaid
flowchart LR
    N["Upscale Bbox By (mtb)"]
    A["bbox · BBOX<br/>scale · FLOAT"] -->|必填| N
    N -->|输出| Z["BBOX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bbox` | `BBOX` | — |
| 必填 | `scale` | `FLOAT` | 浮点数 |
| 输出 1 | `BBOX` | `BBOX` | — |

<a name="node-40"></a>

### Curve (mtb)

工作流标识 `Curve (mtb)`　·　菜单 `mtb/curve`

```mermaid
flowchart LR
    N["Curve (mtb)"]
    A["curve · FLOAT_CURVE"] -->|必填| N
    N -->|输出| Z["FLOAT_CURVE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `curve` | `FLOAT_CURVE` | — |
| 输出 1 | `FLOAT_CURVE` | `FLOAT_CURVE` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
