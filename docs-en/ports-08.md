# Comfy MTB · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Transform Image (mtb)` · Menu `mtb/transform`

![Transform Image (mtb) · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `x` | `FLOAT` | -4096 to 4096 |
| Required | `y` | `FLOAT` | -4096 to 4096 |
| Required | `zoom` | `FLOAT` | Float |
| Required | `angle` | `FLOAT` | -360 to 360 |
| Required | `shear` | `FLOAT` | -4096 to 4096 |
| Required | `border_handling` | `COMBO` | Dropdown |
| Required | `constant_color` | `COLOR` | — |
| Optional | `filter_type` | `COMBO` | Dropdown |
| Optional | `stretch_x` | `FLOAT` | 0.001 to 10.0 |
| Optional | `stretch_y` | `FLOAT` | 0.001 to 10.0 |
| Optional | `use_normalized` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-72"></a>

### Apply Text Template (mtb)

Workflow ID `Apply Text Template (mtb)` · Menu `mtb/utils`

![Apply Text Template (mtb) · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `template` | `STRING` | Text |
| Output 1 | `string` | `STRING` | Text |

<a name="node-73"></a>

### Apply Vit Matte (mtb)

Workflow ID `Apply Vit Matte (mtb)` · Menu `mtb/utils`

![Apply Vit Matte (mtb) · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `VITMATTE_MODEL` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `trimap` | `IMAGE` | Image batch |
| Required | `returns` | `COMBO` | Dropdown |
| Output 1 | `image (rgba)` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-74"></a>

### Auto Pan Equilateral (mtb)

Workflow ID `Auto Pan Equilateral (mtb)` · Menu `mtb/utils`

![Auto Pan Equilateral (mtb) · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `equilateral_image` | `IMAGE` | Image batch |
| Required | `fovX` | `FLOAT` | Float |
| Required | `fovY` | `FLOAT` | Float |
| Required | `elevation` | `FLOAT` | Float |
| Required | `frame_count` | `INT` | Integer |
| Required | `width` | `INT` | Integer |
| Required | `height` | `INT` | Integer |
| Optional | `floats_fovX` | `FLOATS` | — |
| Optional | `floats_fovY` | `FLOATS` | — |
| Optional | `floats_elevation` | `FLOATS` | — |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-75"></a>

### Batch Float Math (mtb)

Workflow ID `Batch Float Math (mtb)` · Menu `mtb/utils`

![Batch Float Math (mtb) · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `reverse` | `BOOLEAN` | Boolean |
| Required | `operation` | `COMBO` | `add` / `sub` / `mul` / `div` / `pow` / `abs` |
| Output 1 | `FLOATS` | `FLOATS` | — |

<a name="node-76"></a>

### Boolean Not (mtb)

Workflow ID `Boolean Not (mtb)` · Menu `mtb/utils`

![Boolean Not (mtb) · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bool_in` | `BOOLEAN` | Boolean |
| Output 1 | `inverted_bool` | `BOOLEAN` | Boolean |

<a name="node-77"></a>

### End Clock (mtb)

Workflow ID `End Clock (mtb)` · Menu `mtb/utils`

![End Clock (mtb) · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clock_id` | `STRING` | Connected input |
| Optional | `passthrough` | `*` | Wildcard |
| Output 1 | `passthrough` | `*` | Wildcard |
| Output 2 | `name` | `STRING` | Text |
| Output 3 | `seconds` | `FLOAT` | Float |
| Output 4 | `milliseconds` | `INT` | Integer |

<a name="node-78"></a>

### Float To Floats (mtb)

Workflow ID `Float To Floats (mtb)` · Menu `mtb/utils`

![Float To Floats (mtb) · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `float` | `FLOAT` | Connected input |
| Output 1 | `floats` | `FLOATS` | — |

<a name="node-79"></a>

### Floats To Float (mtb)

Workflow ID `Floats To Float (mtb)` · Menu `mtb/utils`

![Floats To Float (mtb) · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `floats` | `FLOATS` | — |
| Output 1 | `float` | `FLOAT` | Float |

<a name="node-80"></a>

### Floats To Ints (mtb)

Workflow ID `Floats To Ints (mtb)` · Menu `mtb/utils`

![Floats To Ints (mtb) · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `floats` | `FLOATS` | Connected input |
| Output 1 | `INTS` | `INTS` | — |
| Output 2 | `INT` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
