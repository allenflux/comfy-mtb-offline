# Comfy MTB · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Get Batch From History (mtb)` · Menu `mtb/animation`

![Get Batch From History (mtb) · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enable` | `BOOLEAN` | Boolean |
| Required | `count` | `INT` | Integer |
| Required | `offset` | `INT` | Integer |
| Required | `internal_count` | `INT` | Integer |
| Optional | `passthrough_image` | `IMAGE` | Image batch |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-12"></a>

### Batch Float (mtb)

Workflow ID `Batch Float (mtb)` · Menu `mtb/batch`

![Batch Float (mtb) · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | `Single` / `Steps` |
| Required | `count` | `INT` | Integer |
| Required | `min` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `max` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `easing` | `COMBO` | Dropdown |
| Output 1 | `FLOATS` | `FLOATS` | — |

<a name="node-13"></a>

### Batch Float Assemble (mtb)

Workflow ID `Batch Float Assemble (mtb)` · Menu `mtb/batch`

![Batch Float Assemble (mtb) · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `reverse` | `BOOLEAN` | Boolean |
| Output 1 | `FLOATS` | `FLOATS` | — |

<a name="node-14"></a>

### Batch Float Fill (mtb)

Workflow ID `Batch Float Fill (mtb)` · Menu `mtb/batch`

![Batch Float Fill (mtb) · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `floats` | `FLOATS` | — |
| Required | `direction` | `COMBO` | `head` / `tail` |
| Required | `value` | `FLOAT` | Float |
| Required | `count` | `INT` | Integer |
| Output 1 | `FLOATS` | `FLOATS` | — |

<a name="node-15"></a>

### Batch Float Fit (mtb)

Workflow ID `Batch Float Fit (mtb)` · Menu `mtb/batch`

![Batch Float Fit (mtb) · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `values` | `FLOATS` | Connected input |
| Required | `clamp` | `BOOLEAN` | Boolean |
| Required | `auto_compute_source` | `BOOLEAN` | Boolean |
| Required | `source_min` | `FLOAT` | Float |
| Required | `source_max` | `FLOAT` | Float |
| Required | `target_min` | `FLOAT` | Float |
| Required | `target_max` | `FLOAT` | Float |
| Required | `easing` | `COMBO` | Dropdown |
| Output 1 | `FLOATS` | `FLOATS` | — |

<a name="node-16"></a>

### Batch Float Normalize (mtb)

Workflow ID `Batch Float Normalize (mtb)` · Menu `mtb/batch`

![Batch Float Normalize (mtb) · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `floats` | `FLOATS` | — |
| Output 1 | `normalized_floats` | `FLOATS` | — |

<a name="node-17"></a>

### Batch From Folder (mtb)

Workflow ID `Batch From Folder (mtb)` · Menu `mtb/batch`

![Batch From Folder (mtb) · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enable` | `BOOLEAN` | Boolean |
| Required | `folder_path` | `STRING` | Text |
| Required | `mode` | `COMBO` | `latest` / `oldest` / `random` |
| Required | `count` | `INT` | 1 to 1000 |
| Required | `filter` | `STRING` | Text |
| Optional | `passthrough_image` | `IMAGE` | Image batch |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-18"></a>

### Batch Make (mtb)

Workflow ID `Batch Make (mtb)` · Menu `mtb/batch`

![Batch Make (mtb) · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `count` | `INT` | Integer |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-19"></a>

### Batch Merge (mtb)

Workflow ID `Batch Merge (mtb)` · Menu `mtb/batch`

![Batch Merge (mtb) · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `fusion_mode` | `COMBO` | Dropdown |
| Required | `fill` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-20"></a>

### Batch Sequence (mtb)

Workflow ID `Batch Sequence (mtb)` · Menu `mtb/batch`

![Batch Sequence (mtb) · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `reverse` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
