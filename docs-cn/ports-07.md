# comfy\_mtb · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Float To Number (mtb)](#node-61) | `Float To Number (mtb)` | 1 / 0 | `NUMBER` |
| [Int To Bool (mtb)](#node-62) | `Int To Bool (mtb)` | 1 / 0 | `BOOLEAN` |
| [Int To Number (mtb)](#node-63) | `Int To Number (mtb)` | 1 / 0 | `NUMBER` |
| [Postshot Export (mtb)](#node-64) | `Postshot Export (mtb)` | 3 / 0 | `STRING` |
| [Postshot Train (mtb)](#node-65) | `Postshot Train (mtb)` | 6 / 7 | `STRING` |
| [Model Pruner (mtb)](#node-66) | `Model Pruner (mtb)` | 11 / 3 | 执行终点 |
| [String Replace (mtb)](#node-67) | `String Replace (mtb)` | 4 / 0 | `STRING` |
| [Tensor Ops (mtb)](#node-68) | `Tensor Ops (mtb)` | 9 / 1 | `IMAGE` |
| [Deep Bump (mtb)](#node-69) | `Deep Bump (mtb)` | 5 / 1 | `IMAGE` |
| [Model Patch Seamless (mtb)](#node-70) | `Model Patch Seamless (mtb)` | 5 / 0 | `MODEL` |

<a name="node-61"></a>

### Float To Number (mtb)

工作流标识 `Float To Number (mtb)`　·　菜单 `mtb/number`

```mermaid
flowchart LR
    N["Float To Number (mtb)"]
    A["float · FLOAT"] -->|必填| N
    N -->|输出| Z["NUMBER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `float` | `FLOAT` | 接线输入 |
| 输出 1 | `NUMBER` | `NUMBER` | — |

<a name="node-62"></a>

### Int To Bool (mtb)

工作流标识 `Int To Bool (mtb)`　·　菜单 `mtb/number`

```mermaid
flowchart LR
    N["Int To Bool (mtb)"]
    A["int · INT"] -->|必填| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `int` | `INT` | 整数 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-63"></a>

### Int To Number (mtb)

工作流标识 `Int To Number (mtb)`　·　菜单 `mtb/number`

```mermaid
flowchart LR
    N["Int To Number (mtb)"]
    A["int · INT"] -->|必填| N
    N -->|输出| Z["NUMBER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `int` | `INT` | 接线输入 |
| 输出 1 | `NUMBER` | `NUMBER` | — |

<a name="node-64"></a>

### Postshot Export (mtb)

工作流标识 `Postshot Export (mtb)`　·　菜单 `mtb/postshot`

```mermaid
flowchart LR
    N["Postshot Export (mtb)"]
    A["project_file · STRING<br/>export_splat_ply · STRING<br/>postshot_cli · STRING"] -->|必填| N
    N -->|输出| Z["exported_ply_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `project_file` | `STRING` | 接线输入 |
| 必填 | `export_splat_ply` | `STRING` | 文本 |
| 必填 | `postshot_cli` | `STRING` | 文本 |
| 输出 1 | `exported_ply_path` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-65"></a>

### Postshot Train (mtb)

工作流标识 `Postshot Train (mtb)`　·　菜单 `mtb/postshot`

```mermaid
flowchart LR
    N["Postshot Train (mtb)"]
    A["images · IMAGE<br/>profile · COMBO<br/>image_select · COMBO<br/>train_steps_limit · INT<br/>另有 2 项"] -->|必填| N
    B["gpu · INT<br/>num_train_images · INT<br/>max_image_size · INT<br/>max_num_features · INT<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["project_file_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `profile` | `COMBO` | 下拉选项 |
| 必填 | `image_select` | `COMBO` | 下拉选项 |
| 必填 | `train_steps_limit` | `INT` | 1 ～ 1000 |
| 必填 | `output_path` | `STRING` | 文本 |
| 必填 | `postshot_cli` | `STRING` | 文本 |
| 可选 | `gpu` | `INT` | 0 ～ 255 |
| 可选 | `num_train_images` | `INT` | 整数 |
| 可选 | `max_image_size` | `INT` | 整数 |
| 可选 | `max_num_features` | `INT` | 整数 |
| 可选 | `splat_density` | `FLOAT` | 0.125 ～ 8.0 |
| 可选 | `max_num_splats` | `INT` | 整数 |
| 可选 | `export_splat_ply` | `STRING` | 文本 |
| 输出 1 | `project_file_path` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-66"></a>

### Model Pruner (mtb)

工作流标识 `Model Pruner (mtb)`　·　菜单 `mtb/prune`

```mermaid
flowchart LR
    N["Model Pruner (mtb)"]
    A["save_separately · BOOLEAN<br/>save_folder · STRING<br/>fix_clip · BOOLEAN<br/>remove_junk · BOOLEAN<br/>另有 7 项"] -->|必填| N
    B["unet · MODEL<br/>clip · CLIP<br/>vae · VAE"] -->|可选| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `save_separately` | `BOOLEAN` | 布尔值 |
| 必填 | `save_folder` | `STRING` | 文本 |
| 必填 | `fix_clip` | `BOOLEAN` | 布尔值 |
| 必填 | `remove_junk` | `BOOLEAN` | 布尔值 |
| 必填 | `ema_mode` | `COMBO` | 下拉选项 |
| 必填 | `precision_unet` | `COMBO` | 下拉选项 |
| 必填 | `operation_unet` | `COMBO` | 下拉选项 |
| 必填 | `precision_clip` | `COMBO` | 下拉选项 |
| 必填 | `operation_clip` | `COMBO` | 下拉选项 |
| 必填 | `precision_vae` | `COMBO` | 下拉选项 |
| 必填 | `operation_vae` | `COMBO` | 下拉选项 |
| 可选 | `unet` | `MODEL` | 扩散模型 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `vae` | `VAE` | 图像编解码器 |

可作为工作流执行终点。

<a name="node-67"></a>

### String Replace (mtb)

工作流标识 `String Replace (mtb)`　·　菜单 `mtb/string`

```mermaid
flowchart LR
    N["String Replace (mtb)"]
    A["string · STRING<br/>old · STRING<br/>new · STRING<br/>use_regex · BOOLEAN"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 接线输入 |
| 必填 | `old` | `STRING` | 文本 |
| 必填 | `new` | `STRING` | 文本 |
| 必填 | `use_regex` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-68"></a>

### Tensor Ops (mtb)

工作流标识 `Tensor Ops (mtb)`　·　菜单 `mtb/tensor_ops`

```mermaid
flowchart LR
    N["Tensor Ops (mtb)"]
    A["tensor · IMAGE<br/>operation · COMBO<br/>value · FLOAT<br/>source_min · FLOAT<br/>另有 5 项"] -->|必填| N
    B["target_tensor · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tensor` | `IMAGE` | 图像批次 |
| 必填 | `operation` | `COMBO` | 下拉选项 |
| 必填 | `value` | `FLOAT` | -1000000.0 ～ 1000000.0 |
| 必填 | `source_min` | `FLOAT` | -1000000.0 ～ 1000000.0 |
| 必填 | `source_max` | `FLOAT` | -1000000.0 ～ 1000000.0 |
| 必填 | `target_min` | `FLOAT` | -1000000.0 ～ 1000000.0 |
| 必填 | `target_max` | `FLOAT` | -1000000.0 ～ 1000000.0 |
| 必填 | `dtype` | `COMBO` | `uint8` / `float32` / `float16` / `bfloat16` |
| 必填 | `use_mean` | `BOOLEAN` | 布尔值 |
| 可选 | `target_tensor` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-69"></a>

### Deep Bump (mtb)

工作流标识 `Deep Bump (mtb)`　·　菜单 `mtb/textures`

```mermaid
flowchart LR
    N["Deep Bump (mtb)"]
    A["image · IMAGE<br/>mode · COMBO<br/>color_to_normals_overlap · COMBO<br/>normals_to_curvature_blur_radius · COMBO<br/>另有 1 项"] -->|必填| N
    B["auto_download · BOOLEAN"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `Color to Normals` / `Normals to Curvature` / `Normals to Height` |
| 必填 | `color_to_normals_overlap` | `COMBO` | 下拉选项 |
| 必填 | `normals_to_curvature_blur_radius` | `COMBO` | 下拉选项 |
| 必填 | `normals_to_height_seamless` | `BOOLEAN` | 布尔值 |
| 可选 | `auto_download` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-70"></a>

### Model Patch Seamless (mtb)

工作流标识 `Model Patch Seamless (mtb)`　·　菜单 `mtb/textures`

```mermaid
flowchart LR
    N["Model Patch Seamless (mtb)"]
    A["model · MODEL<br/>startStep · INT<br/>stopStep · INT<br/>tilingX · BOOLEAN<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["Original Model (passthrough) · MODEL<br/>Patched Model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `startStep` | `INT` | 整数 |
| 必填 | `stopStep` | `INT` | 整数 |
| 必填 | `tilingX` | `BOOLEAN` | 布尔值 |
| 必填 | `tilingY` | `BOOLEAN` | 布尔值 |
| 输出 1 | `Original Model (passthrough)` | `MODEL` | 扩散模型 |
| 输出 2 | `Patched Model` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
