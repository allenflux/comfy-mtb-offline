# Comfy MTB · Node reference

[Node index](nodes.md) · [Previous](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Get Item (mtb)](#node-81) | `Get Item (mtb)` | 2 / 0 | `*` |
| [Match Dimensions (mtb)](#node-82) | `Match Dimensions (mtb)` | 3 / 0 | `IMAGE` · `INT` |
| [Start Clock (mtb)](#node-83) | `Start Clock (mtb)` | 2 / 1 | `*` · `STRING` |
| [To Device (mtb)](#node-84) | `To Device (mtb)` | 2 / 2 | `IMAGE` · `MASK` |
| [Generate Trimap (mtb)](#node-85) | `Generate Trimap (mtb)` | 3 / 0 | `IMAGE` |
| [Load Vit Matte Model (mtb)](#node-86) | `Load Vit Matte Model (mtb)` | 2 / 0 | `VITMATTE_MODEL` |

<a name="node-81"></a>

### Get Item (mtb)

Workflow ID `Get Item (mtb)` · Menu `mtb/utils`

![Get Item (mtb) · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `container` | `*` | Wildcard |
| Required | `index` | `INT` | Integer |
| Output 1 | `item` | `*` | Wildcard |

<a name="node-82"></a>

### Match Dimensions (mtb)

Workflow ID `Match Dimensions (mtb)` · Menu `mtb/utils`

![Match Dimensions (mtb) · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `source` | `IMAGE` | Image batch |
| Required | `reference` | `IMAGE` | Image batch |
| Required | `match` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `new_width` | `INT` | Integer |
| Output 3 | `new_height` | `INT` | Integer |

<a name="node-83"></a>

### Start Clock (mtb)

Workflow ID `Start Clock (mtb)` · Menu `mtb/utils`

![Start Clock (mtb) · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `name` | `STRING` | Text |
| Required | `cache` | `BOOLEAN` | Boolean |
| Optional | `passthrough` | `*` | Wildcard |
| Output 1 | `passthrough` | `*` | Wildcard |
| Output 2 | `clock_id` | `STRING` | Text |

<a name="node-84"></a>

### To Device (mtb)

Workflow ID `To Device (mtb)` · Menu `mtb/utils`

![To Device (mtb) · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ignore_errors` | `BOOLEAN` | Boolean |
| Required | `device` | `COMBO` | Dropdown |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `masks` | `MASK` | Mask |

<a name="node-85"></a>

### Generate Trimap (mtb)

Workflow ID `Generate Trimap (mtb)` · Menu `mtb/vitmatte`

![Generate Trimap (mtb) · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `erode` | `INT` | Integer |
| Required | `dilate` | `INT` | Integer |
| Output 1 | `trimap` | `IMAGE` | Image batch |

<a name="node-86"></a>

### Load Vit Matte Model (mtb)

Workflow ID `Load Vit Matte Model (mtb)` · Menu `mtb/vitmatte`

![Load Vit Matte Model (mtb) · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `kind` | `COMBO` | Dropdown |
| Required | `autodownload` | `BOOLEAN` | Boolean |
| Output 1 | `torch_script` | `VITMATTE_MODEL` | — |

[Node index](nodes.md) · [Previous](ports-08.md)
