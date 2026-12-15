# Comfy MTB · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Batch To Sublist (mtb)](#node-1) | `Image Batch To Sublist (mtb)` | 1 / 2 | `IMAGE` · `MASK` · `INT` |
| [Sublist To Image Batch (mtb)](#node-2) | `Sublist To Image Batch (mtb)` | 1 / 0 | `IMAGE` |
| [Image H264 Compression (mtb)](#node-3) | `Image H264 Compression (mtb)` | 2 / 0 | `IMAGE` |
| [Add To Playlist (mtb)](#node-4) | `Add To Playlist (mtb)` | 4 / 0 | Output node |
| [Export With Ffmpeg (mtb)](#node-5) | `Export With Ffmpeg (mtb)` | 4 / 2 | `VIDEO` |
| [Load Image Sequence (mtb)](#node-6) | `Load Image Sequence (mtb)` | 2 / 1 | `IMAGE` · `MASK` · `INT` |
| [Read Playlist (mtb)](#node-7) | `Read Playlist (mtb)` | 4 / 0 | `PLAYLIST` |
| [Save Gif (mtb)](#node-8) | `Save Gif (mtb)` | 7 / 0 | Output node |
| [Save Image Sequence (mtb)](#node-9) | `Save Image Sequence (mtb)` | 3 / 0 | Output node |
| [Animation Builder (mtb)](#node-10) | `Animation Builder (mtb)` | 5 / 0 | `INT` · `FLOAT` · `BOOLEAN` |

<a name="node-1"></a>

### Image Batch To Sublist (mtb)

Workflow ID `Image Batch To Sublist (mtb)` · Menu `batch_processing`

![Image Batch To Sublist (mtb) · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sub_batch_size` | `INT` | 1 to 1000 |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image_list` | `IMAGE` | List |
| Output 2 | `mask_list` | `MASK` | List |
| Output 3 | `item_count` | `INT` | Integer |

<a name="node-2"></a>

### Sublist To Image Batch (mtb)

Workflow ID `Sublist To Image Batch (mtb)` · Menu `batch_processing`

![Sublist To Image Batch (mtb) · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tensors` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-3"></a>

### Image H264 Compression (mtb)

Workflow ID `Image H264 Compression (mtb)` · Menu `image`

![Image H264 Compression (mtb) · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `crf` | `INT` | 0 to 51 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-4"></a>

### Add To Playlist (mtb)

Workflow ID `Add To Playlist (mtb)` · Menu `mtb/IO`

![Add To Playlist (mtb) · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `relative_paths` | `BOOLEAN` | Boolean |
| Required | `persistant_playlist` | `BOOLEAN` | Boolean |
| Required | `playlist_name` | `STRING` | Text |
| Required | `index` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-5"></a>

### Export With Ffmpeg (mtb)

Workflow ID `Export With Ffmpeg (mtb)` · Menu `mtb/IO`

![Export With Ffmpeg (mtb) · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `fps` | `FLOAT` | Float |
| Required | `prefix` | `STRING` | Text |
| Required | `format` | `COMBO` | `mov` / `mp4` / `mkv` / `gif` / `avi` |
| Required | `codec` | `COMBO` | Dropdown |
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `playlist` | `PLAYLIST` | — |
| Output 1 | `VIDEO` | `VIDEO` | Video |

This node can serve as a workflow output.

<a name="node-6"></a>

### Load Image Sequence (mtb)

Workflow ID `Load Image Sequence (mtb)` · Menu `mtb/IO`

![Load Image Sequence (mtb) · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `path` | `STRING` | Text |
| Required | `current_frame` | `INT` | -1 to 9999999 |
| Optional | `range` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `current_frame` | `INT` | Integer |
| Output 4 | `total_frames` | `INT` | Integer |

<a name="node-7"></a>

### Read Playlist (mtb)

Workflow ID `Read Playlist (mtb)` · Menu `mtb/IO`

![Read Playlist (mtb) · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enable` | `BOOLEAN` | Boolean |
| Required | `persistant_playlist` | `BOOLEAN` | Boolean |
| Required | `playlist_name` | `STRING` | Text |
| Required | `index` | `INT` | Integer |
| Output 1 | `PLAYLIST` | `PLAYLIST` | — |

<a name="node-8"></a>

### Save Gif (mtb)

Workflow ID `Save Gif (mtb)` · Menu `mtb/IO`

![Save Gif (mtb) · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `fps` | `INT` | 1 to 120 |
| Required | `resize_by` | `FLOAT` | Float |
| Required | `optimize` | `BOOLEAN` | Boolean |
| Required | `pingpong` | `BOOLEAN` | Boolean |
| Required | `resample_filter` | `COMBO` | Dropdown |
| Required | `use_ffmpeg` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-9"></a>

### Save Image Sequence (mtb)

Workflow ID `Save Image Sequence (mtb)` · Menu `mtb/IO`

![Save Image Sequence (mtb) · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `current_frame` | `INT` | 0 to 9999999 |

This node can serve as a workflow output.

<a name="node-10"></a>

### Animation Builder (mtb)

Workflow ID `Animation Builder (mtb)` · Menu `mtb/animation`

![Animation Builder (mtb) · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `total_frames` | `INT` | Integer |
| Required | `scale_float` | `FLOAT` | Float |
| Required | `loop_count` | `INT` | Integer |
| Required | `raw_iteration` | `INT` | Integer |
| Required | `raw_loop` | `INT` | Integer |
| Output 1 | `frame` | `INT` | Integer |
| Output 2 | `0-1 (scaled)` | `FLOAT` | Float |
| Output 3 | `count` | `INT` | Integer |
| Output 4 | `loop_ended` | `BOOLEAN` | Boolean |

[Node index](nodes.md) · [Next](ports-02.md)
