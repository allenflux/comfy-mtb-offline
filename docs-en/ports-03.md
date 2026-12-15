# Comfy MTB · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Batch Sequence Plus (mtb)` · Menu `mtb/batch`

![Batch Sequence Plus (mtb) · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `transition` | `COMBO` | Dropdown |
| Required | `overlap_frames` | `INT` | 0 to 120 |
| Required | `reverse` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-22"></a>

### Batch Shake (mtb)

Workflow ID `Batch Shake (mtb)` · Menu `mtb/batch`

![Batch Shake (mtb) · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `position_amount_x` | `FLOAT` | Float |
| Required | `position_amount_y` | `FLOAT` | Float |
| Required | `rotation_amount` | `FLOAT` | Float |
| Required | `frequency` | `FLOAT` | Float |
| Required | `frequency_divider` | `FLOAT` | Float |
| Required | `octaves` | `INT` | Integer |
| Required | `seed` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `pos_x` | `FLOATS` | — |
| Output 3 | `pos_y` | `FLOATS` | — |
| Output 4 | `rot` | `FLOATS` | — |

<a name="node-23"></a>

### Batch Shape (mtb)

Workflow ID `Batch Shape (mtb)` · Menu `mtb/batch`

![Batch Shape (mtb) · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `count` | `INT` | Integer |
| Required | `shape` | `COMBO` | Dropdown |
| Required | `image_width` | `INT` | Integer |
| Required | `image_height` | `INT` | Integer |
| Required | `shape_size` | `INT` | Integer |
| Required | `color` | `COLOR` | — |
| Required | `bg_color` | `COLOR` | — |
| Required | `shade_color` | `COLOR` | — |
| Required | `thickness` | `INT` | Integer |
| Required | `shadex` | `FLOAT` | Float |
| Required | `shadey` | `FLOAT` | Float |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-24"></a>

### Batch Time Wrap (mtb)

Workflow ID `Batch Time Wrap (mtb)` · Menu `mtb/batch`

![Batch Time Wrap (mtb) · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `target_count` | `INT` | Integer |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `curve` | `FLOATS` | — |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `interpolated_floats` | `FLOATS` | — |

<a name="node-25"></a>

### Batch2d Transform (mtb)

Workflow ID `Batch2d Transform (mtb)` · Menu `mtb/batch`

![Batch2d Transform (mtb) · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `border_handling` | `COMBO` | Dropdown |
| Required | `constant_color` | `COLOR` | — |
| Optional | `x` | `FLOATS` | — |
| Optional | `y` | `FLOATS` | — |
| Optional | `zoom` | `FLOATS` | — |
| Optional | `angle` | `FLOATS` | — |
| Optional | `shear` | `FLOATS` | — |
| Optional | `use_normalized` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-26"></a>

### Plot Batch Float (mtb)

Workflow ID `Plot Batch Float (mtb)` · Menu `mtb/batch`

![Plot Batch Float (mtb) · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | Integer |
| Required | `height` | `INT` | Integer |
| Required | `point_size` | `INT` | Integer |
| Required | `seed` | `INT` | Integer |
| Required | `start_at_zero` | `BOOLEAN` | Boolean |
| Output 1 | `plot` | `IMAGE` | Image batch |

<a name="node-27"></a>

### Color Input (mtb)

Workflow ID `Color Input (mtb)` · Menu `mtb/color`

![Color Input (mtb) · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `color` | `MTB_COLOR` | — |
| Output 1 | `COLOR` | `COLOR` | — |

<a name="node-28"></a>

### Interpolate Clip Sequential (mtb)

Workflow ID `Interpolate Clip Sequential (mtb)` · Menu `mtb/conditioning`

![Interpolate Clip Sequential (mtb) · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_text` | `STRING` | Text |
| Required | `text_to_replace` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `interpolation_strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-29"></a>

### Interpolate Condition (mtb)

Workflow ID `Interpolate Condition (mtb)` · Menu `mtb/conditioning`

![Interpolate Condition (mtb) · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `blend` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-30"></a>

### Smart Step (mtb)

Workflow ID `Smart Step (mtb)` · Menu `mtb/conditioning`

![Smart Step (mtb) · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `step` | `INT` | 1 to 10000 |
| Required | `start_percent` | `INT` | 0 to 100 |
| Required | `end_percent` | `INT` | 0 to 100 |
| Output 1 | `step` | `INT` | Integer |
| Output 2 | `start` | `INT` | Integer |
| Output 3 | `end` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
