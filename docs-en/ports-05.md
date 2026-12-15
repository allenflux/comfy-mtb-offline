# Comfy MTB · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Curve To Float (mtb)](#node-41) | `Curve To Float (mtb)` | 2 / 0 | `FLOATS` · `FLOAT` |
| [Debug (mtb)](#node-42) | `Debug (mtb)` | 1 / 1 | Output node |
| [Save Tensors (mtb)](#node-43) | `Save Tensors (mtb)` | 1 / 3 | Output node |
| [Vae Decode (mtb)](#node-44) | `Vae Decode (mtb)` | 5 / 0 | `IMAGE` |
| [Face Swap (mtb)](#node-45) | `Face Swap (mtb)` | 5 / 1 | `IMAGE` |
| [Load Face Analysis Model (mtb)](#node-46) | `Load Face Analysis Model (mtb)` | 1 / 0 | `FACE_ANALYSIS_MODEL` |
| [Load Face Enhance Model (mtb)](#node-47) | `Load Face Enhance Model (mtb)` | 2 / 1 | `FACEENHANCE_MODEL` |
| [Load Face Swap Model (mtb)](#node-48) | `Load Face Swap Model (mtb)` | 1 / 0 | `FACESWAP_MODEL` |
| [Restore Face (mtb)](#node-49) | `Restore Face (mtb)` | 6 / 1 | `IMAGE` |
| [Filter Z (mtb)](#node-50) | `Filter Z (mtb)` | 5 / 0 | `IMAGE` |

<a name="node-41"></a>

### Curve To Float (mtb)

Workflow ID `Curve To Float (mtb)` · Menu `mtb/curve`

![Curve To Float (mtb) · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `curve` | `FLOAT_CURVE` | Connected input |
| Required | `steps` | `INT` | Integer |
| Output 1 | `FLOATS` | `FLOATS` | — |
| Output 2 | `FLOAT` | `FLOAT` | Float |

<a name="node-42"></a>

### Debug (mtb)

Workflow ID `Debug (mtb)` · Menu `mtb/debug`

![Debug (mtb) · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `output_to_console` | `BOOLEAN` | Boolean |
| Optional | `as_detailed_types` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-43"></a>

### Save Tensors (mtb)

Workflow ID `Save Tensors (mtb)` · Menu `mtb/debug`

![Save Tensors (mtb) · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `filename_prefix` | `STRING` | Text |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Optional | `latent` | `LATENT` | Latent samples |

This node can serve as a workflow output.

<a name="node-44"></a>

### Vae Decode (mtb)

Workflow ID `Vae Decode (mtb)` · Menu `mtb/decode`

![Vae Decode (mtb) · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `vae` | `VAE` | VAE |
| Required | `seamless_model` | `BOOLEAN` | Boolean |
| Required | `use_tiling_decoder` | `BOOLEAN` | Boolean |
| Required | `tile_size` | `INT` | 320 to 4096 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-45"></a>

### Face Swap (mtb)

Workflow ID `Face Swap (mtb)` · Menu `mtb/facetools`

![Face Swap (mtb) · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `reference` | `IMAGE` | Image batch |
| Required | `faces_index` | `STRING` | Text |
| Required | `faceanalysis_model` | `FACE_ANALYSIS_MODEL` | — |
| Required | `faceswap_model` | `FACESWAP_MODEL` | — |
| Optional | `preserve_alpha` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-46"></a>

### Load Face Analysis Model (mtb)

Workflow ID `Load Face Analysis Model (mtb)` · Menu `mtb/facetools`

![Load Face Analysis Model (mtb) · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `faceswap_model` | `COMBO` | Dropdown |
| Output 1 | `FACE_ANALYSIS_MODEL` | `FACE_ANALYSIS_MODEL` | — |

<a name="node-47"></a>

### Load Face Enhance Model (mtb)

Workflow ID `Load Face Enhance Model (mtb)` · Menu `mtb/facetools`

![Load Face Enhance Model (mtb) · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `upscale` | `INT` | Integer |
| Optional | `bg_upsampler` | `UPSCALE_MODEL` | — |
| Output 1 | `model` | `FACEENHANCE_MODEL` | — |

<a name="node-48"></a>

### Load Face Swap Model (mtb)

Workflow ID `Load Face Swap Model (mtb)` · Menu `mtb/facetools`

![Load Face Swap Model (mtb) · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `faceswap_model` | `COMBO` | Dropdown |
| Output 1 | `FACESWAP_MODEL` | `FACESWAP_MODEL` | — |

<a name="node-49"></a>

### Restore Face (mtb)

Workflow ID `Restore Face (mtb)` · Menu `mtb/facetools`

![Restore Face (mtb) · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `model` | `FACEENHANCE_MODEL` | — |
| Required | `aligned` | `BOOLEAN` | Boolean |
| Required | `only_center_face` | `BOOLEAN` | Boolean |
| Required | `weight` | `FLOAT` | Float |
| Required | `save_tmp_steps` | `BOOLEAN` | Boolean |
| Optional | `preserve_alpha` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-50"></a>

### Filter Z (mtb)

Workflow ID `Filter Z (mtb)` · Menu `mtb/filters`

![Filter Z (mtb) · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `depth` | `IMAGE` | Image batch |
| Required | `to_black` | `BOOLEAN` | Boolean |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `invert` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
