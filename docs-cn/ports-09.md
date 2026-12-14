# comfy\_mtb · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Get Item (mtb)](#node-81) | `Get Item (mtb)` | 2 / 0 | `*` |
| [Match Dimensions (mtb)](#node-82) | `Match Dimensions (mtb)` | 3 / 0 | `IMAGE` · `INT` |
| [Start Clock (mtb)](#node-83) | `Start Clock (mtb)` | 2 / 1 | `*` · `STRING` |
| [To Device (mtb)](#node-84) | `To Device (mtb)` | 2 / 2 | `IMAGE` · `MASK` |
| [Generate Trimap (mtb)](#node-85) | `Generate Trimap (mtb)` | 3 / 0 | `IMAGE` |
| [Load Vit Matte Model (mtb)](#node-86) | `Load Vit Matte Model (mtb)` | 2 / 0 | `VITMATTE_MODEL` |

<a name="node-81"></a>

### Get Item (mtb)

工作流标识 `Get Item (mtb)`　·　菜单 `mtb/utils`

```mermaid
flowchart LR
    N["Get Item (mtb)"]
    A["container · *<br/>index · INT"] -->|必填| N
    N -->|输出| Z["item · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `container` | `*` | 通配类型 |
| 必填 | `index` | `INT` | 整数 |
| 输出 1 | `item` | `*` | 通配类型 |

<a name="node-82"></a>

### Match Dimensions (mtb)

工作流标识 `Match Dimensions (mtb)`　·　菜单 `mtb/utils`

```mermaid
flowchart LR
    N["Match Dimensions (mtb)"]
    A["source · IMAGE<br/>reference · IMAGE<br/>match · COMBO"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>new_width · INT<br/>new_height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `source` | `IMAGE` | 图像批次 |
| 必填 | `reference` | `IMAGE` | 图像批次 |
| 必填 | `match` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `new_width` | `INT` | 整数 |
| 输出 3 | `new_height` | `INT` | 整数 |

<a name="node-83"></a>

### Start Clock (mtb)

工作流标识 `Start Clock (mtb)`　·　菜单 `mtb/utils`

```mermaid
flowchart LR
    N["Start Clock (mtb)"]
    A["name · STRING<br/>cache · BOOLEAN"] -->|必填| N
    B["passthrough · *"] -->|可选| N
    N -->|输出| Z["passthrough · *<br/>clock_id · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `name` | `STRING` | 文本 |
| 必填 | `cache` | `BOOLEAN` | 布尔值 |
| 可选 | `passthrough` | `*` | 通配类型 |
| 输出 1 | `passthrough` | `*` | 通配类型 |
| 输出 2 | `clock_id` | `STRING` | 文本 |

<a name="node-84"></a>

### To Device (mtb)

工作流标识 `To Device (mtb)`　·　菜单 `mtb/utils`

```mermaid
flowchart LR
    N["To Device (mtb)"]
    A["ignore_errors · BOOLEAN<br/>device · COMBO"] -->|必填| N
    B["image · IMAGE<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>masks · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ignore_errors` | `BOOLEAN` | 布尔值 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `masks` | `MASK` | 遮罩 |

<a name="node-85"></a>

### Generate Trimap (mtb)

工作流标识 `Generate Trimap (mtb)`　·　菜单 `mtb/vitmatte`

```mermaid
flowchart LR
    N["Generate Trimap (mtb)"]
    A["mask · MASK<br/>erode · INT<br/>dilate · INT"] -->|必填| N
    N -->|输出| Z["trimap · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `erode` | `INT` | 整数 |
| 必填 | `dilate` | `INT` | 整数 |
| 输出 1 | `trimap` | `IMAGE` | 图像批次 |

<a name="node-86"></a>

### Load Vit Matte Model (mtb)

工作流标识 `Load Vit Matte Model (mtb)`　·　菜单 `mtb/vitmatte`

```mermaid
flowchart LR
    N["Load Vit Matte Model (mtb)"]
    A["kind · COMBO<br/>autodownload · BOOLEAN"] -->|必填| N
    N -->|输出| Z["torch_script · VITMATTE_MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `kind` | `COMBO` | 下拉选项 |
| 必填 | `autodownload` | `BOOLEAN` | 布尔值 |
| 输出 1 | `torch_script` | `VITMATTE_MODEL` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)
