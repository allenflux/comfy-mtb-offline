# comfy\_mtb · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Batch To Sublist (mtb)](#node-1) | `Image Batch To Sublist (mtb)` | 1 / 2 | `IMAGE` · `MASK` · `INT` |
| [Sublist To Image Batch (mtb)](#node-2) | `Sublist To Image Batch (mtb)` | 1 / 0 | `IMAGE` |
| [Image H264 Compression (mtb)](#node-3) | `Image H264 Compression (mtb)` | 2 / 0 | `IMAGE` |
| [Add To Playlist (mtb)](#node-4) | `Add To Playlist (mtb)` | 4 / 0 | 执行终点 |
| [Export With Ffmpeg (mtb)](#node-5) | `Export With Ffmpeg (mtb)` | 4 / 2 | `VIDEO` |
| [Load Image Sequence (mtb)](#node-6) | `Load Image Sequence (mtb)` | 2 / 1 | `IMAGE` · `MASK` · `INT` |
| [Read Playlist (mtb)](#node-7) | `Read Playlist (mtb)` | 4 / 0 | `PLAYLIST` |
| [Save Gif (mtb)](#node-8) | `Save Gif (mtb)` | 7 / 0 | 执行终点 |
| [Save Image Sequence (mtb)](#node-9) | `Save Image Sequence (mtb)` | 3 / 0 | 执行终点 |
| [Animation Builder (mtb)](#node-10) | `Animation Builder (mtb)` | 5 / 0 | `INT` · `FLOAT` · `BOOLEAN` |

<a name="node-1"></a>

### Image Batch To Sublist (mtb)

工作流标识 `Image Batch To Sublist (mtb)`　·　菜单 `batch_processing`

```mermaid
flowchart LR
    N["Image Batch To Sublist (mtb)"]
    A["sub_batch_size · INT"] -->|必填| N
    B["image · IMAGE<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["image_list · IMAGE<br/>mask_list · MASK<br/>item_count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sub_batch_size` | `INT` | 1 ～ 1000 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image_list` | `IMAGE` | 列表 |
| 输出 2 | `mask_list` | `MASK` | 列表 |
| 输出 3 | `item_count` | `INT` | 整数 |

<a name="node-2"></a>

### Sublist To Image Batch (mtb)

工作流标识 `Sublist To Image Batch (mtb)`　·　菜单 `batch_processing`

```mermaid
flowchart LR
    N["Sublist To Image Batch (mtb)"]
    A["tensors · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tensors` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-3"></a>

### Image H264 Compression (mtb)

工作流标识 `Image H264 Compression (mtb)`　·　菜单 `image`

```mermaid
flowchart LR
    N["Image H264 Compression (mtb)"]
    A["image · IMAGE<br/>crf · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-4"></a>

### Add To Playlist (mtb)

工作流标识 `Add To Playlist (mtb)`　·　菜单 `mtb/IO`

```mermaid
flowchart LR
    N["Add To Playlist (mtb)"]
    A["relative_paths · BOOLEAN<br/>persistant_playlist · BOOLEAN<br/>playlist_name · STRING<br/>index · INT"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `relative_paths` | `BOOLEAN` | 布尔值 |
| 必填 | `persistant_playlist` | `BOOLEAN` | 布尔值 |
| 必填 | `playlist_name` | `STRING` | 文本 |
| 必填 | `index` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-5"></a>

### Export With Ffmpeg (mtb)

工作流标识 `Export With Ffmpeg (mtb)`　·　菜单 `mtb/IO`

```mermaid
flowchart LR
    N["Export With Ffmpeg (mtb)"]
    A["fps · FLOAT<br/>prefix · STRING<br/>format · COMBO<br/>codec · COMBO"] -->|必填| N
    B["images · IMAGE<br/>playlist · PLAYLIST"] -->|可选| N
    N -->|输出| Z["VIDEO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `fps` | `FLOAT` | 浮点数 |
| 必填 | `prefix` | `STRING` | 文本 |
| 必填 | `format` | `COMBO` | `mov` / `mp4` / `mkv` / `gif` / `avi` |
| 必填 | `codec` | `COMBO` | 下拉选项 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `playlist` | `PLAYLIST` | — |
| 输出 1 | `VIDEO` | `VIDEO` | 视频 |

可作为工作流执行终点。

<a name="node-6"></a>

### Load Image Sequence (mtb)

工作流标识 `Load Image Sequence (mtb)`　·　菜单 `mtb/IO`

```mermaid
flowchart LR
    N["Load Image Sequence (mtb)"]
    A["path · STRING<br/>current_frame · INT"] -->|必填| N
    B["range · STRING"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>current_frame · INT<br/>total_frames · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `path` | `STRING` | 文本 |
| 必填 | `current_frame` | `INT` | -1 ～ 9999999 |
| 可选 | `range` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `current_frame` | `INT` | 整数 |
| 输出 4 | `total_frames` | `INT` | 整数 |

<a name="node-7"></a>

### Read Playlist (mtb)

工作流标识 `Read Playlist (mtb)`　·　菜单 `mtb/IO`

```mermaid
flowchart LR
    N["Read Playlist (mtb)"]
    A["enable · BOOLEAN<br/>persistant_playlist · BOOLEAN<br/>playlist_name · STRING<br/>index · INT"] -->|必填| N
    N -->|输出| Z["PLAYLIST"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 必填 | `persistant_playlist` | `BOOLEAN` | 布尔值 |
| 必填 | `playlist_name` | `STRING` | 文本 |
| 必填 | `index` | `INT` | 整数 |
| 输出 1 | `PLAYLIST` | `PLAYLIST` | — |

<a name="node-8"></a>

### Save Gif (mtb)

工作流标识 `Save Gif (mtb)`　·　菜单 `mtb/IO`

```mermaid
flowchart LR
    N["Save Gif (mtb)"]
    A["image · IMAGE<br/>fps · INT<br/>resize_by · FLOAT<br/>optimize · BOOLEAN<br/>另有 3 项"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `fps` | `INT` | 1 ～ 120 |
| 必填 | `resize_by` | `FLOAT` | 浮点数 |
| 必填 | `optimize` | `BOOLEAN` | 布尔值 |
| 必填 | `pingpong` | `BOOLEAN` | 布尔值 |
| 必填 | `resample_filter` | `COMBO` | 下拉选项 |
| 必填 | `use_ffmpeg` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-9"></a>

### Save Image Sequence (mtb)

工作流标识 `Save Image Sequence (mtb)`　·　菜单 `mtb/IO`

```mermaid
flowchart LR
    N["Save Image Sequence (mtb)"]
    A["images · IMAGE<br/>filename_prefix · STRING<br/>current_frame · INT"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `current_frame` | `INT` | 0 ～ 9999999 |

可作为工作流执行终点。

<a name="node-10"></a>

### Animation Builder (mtb)

工作流标识 `Animation Builder (mtb)`　·　菜单 `mtb/animation`

```mermaid
flowchart LR
    N["Animation Builder (mtb)"]
    A["total_frames · INT<br/>scale_float · FLOAT<br/>loop_count · INT<br/>raw_iteration · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["frame · INT<br/>0-1 (scaled) · FLOAT<br/>count · INT<br/>loop_ended · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `total_frames` | `INT` | 整数 |
| 必填 | `scale_float` | `FLOAT` | 浮点数 |
| 必填 | `loop_count` | `INT` | 整数 |
| 必填 | `raw_iteration` | `INT` | 整数 |
| 必填 | `raw_loop` | `INT` | 整数 |
| 输出 1 | `frame` | `INT` | 整数 |
| 输出 2 | `0-1 (scaled)` | `FLOAT` | 浮点数 |
| 输出 3 | `count` | `INT` | 整数 |
| 输出 4 | `loop_ended` | `BOOLEAN` | 布尔值 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
