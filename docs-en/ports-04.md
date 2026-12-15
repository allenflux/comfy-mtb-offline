# Comfy MTB · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Styles Loader (mtb)` · Menu `mtb/conditioning`

![Styles Loader (mtb) · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `style_name` | `COMBO` | Dropdown |
| Output 1 | `positive` | `STRING` | Text |
| Output 2 | `negative` | `STRING` | Text |

<a name="node-32"></a>

### Any To String (mtb)

Workflow ID `Any To String (mtb)` · Menu `mtb/converters`

![Any To String (mtb) · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `*` | Wildcard |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-33"></a>

### Bbox (mtb)

Workflow ID `Bbox (mtb)` · Menu `mtb/crop`

![Bbox (mtb) · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `x` | `INT` | 0 to 10000000 |
| Required | `y` | `INT` | 0 to 10000000 |
| Required | `width` | `INT` | 0 to 10000000 |
| Required | `height` | `INT` | 0 to 10000000 |
| Output 1 | `BBOX` | `BBOX` | — |

<a name="node-34"></a>

### BBox Force Dimensions (mtb)

Workflow ID `BBox Force Dimensions (mtb)` · Menu `mtb/crop`

![BBox Force Dimensions (mtb) · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bbox` | `BBOX` | — |
| Required | `width` | `INT` | 1 to 8192 |
| Required | `height` | `INT` | 1 to 8192 |
| Required | `constrain_to_image` | `BOOLEAN` | Boolean |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `BBOX` | `BBOX` | — |

<a name="node-35"></a>

### Bbox From Mask (mtb)

Workflow ID `Bbox From Mask (mtb)` · Menu `mtb/crop`

![Bbox From Mask (mtb) · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `invert` | `BOOLEAN` | Boolean |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `bbox` | `BBOX` | — |
| Output 2 | `image (optional)` | `IMAGE` | Image batch |

<a name="node-36"></a>

### Crop (mtb)

Workflow ID `Crop (mtb)` · Menu `mtb/crop`

![Crop (mtb) · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Optional | `x` | `INT` | 0 to 10000000 |
| Optional | `y` | `INT` | 0 to 10000000 |
| Optional | `width` | `INT` | 0 to 10000000 |
| Optional | `height` | `INT` | 0 to 10000000 |
| Optional | `bbox` | `BBOX` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |
| Output 3 | `BBOX` | `BBOX` | — |

<a name="node-37"></a>

### Split Bbox (mtb)

Workflow ID `Split Bbox (mtb)` · Menu `mtb/crop`

![Split Bbox (mtb) · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bbox` | `BBOX` | — |
| Output 1 | `x` | `INT` | Integer |
| Output 2 | `y` | `INT` | Integer |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `height` | `INT` | Integer |

<a name="node-38"></a>

### Uncrop (mtb)

Workflow ID `Uncrop (mtb)` · Menu `mtb/crop`

![Uncrop (mtb) · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `crop_image` | `IMAGE` | Image batch |
| Required | `bbox` | `BBOX` | — |
| Required | `border_blending` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-39"></a>

### Upscale Bbox By (mtb)

Workflow ID `Upscale Bbox By (mtb)` · Menu `mtb/crop`

![Upscale Bbox By (mtb) · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bbox` | `BBOX` | — |
| Required | `scale` | `FLOAT` | Float |
| Output 1 | `BBOX` | `BBOX` | — |

<a name="node-40"></a>

### Curve (mtb)

Workflow ID `Curve (mtb)` · Menu `mtb/curve`

![Curve (mtb) · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `curve` | `FLOAT_CURVE` | — |
| Output 1 | `FLOAT_CURVE` | `FLOAT_CURVE` | — |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
