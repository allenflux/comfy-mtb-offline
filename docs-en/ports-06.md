# Comfy MTB · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Text To Image (mtb)](#node-51) | `Text To Image (mtb)` | 15 / 3 | `IMAGE` |
| [Unsplash Image (mtb)](#node-52) | `Unsplash Image (mtb)` | 3 / 1 | `IMAGE` |
| [Concat Images (mtb)](#node-53) | `Concat Images (mtb)` | 1 / 1 | `IMAGE` |
| [Image Remove Background Rembg (mtb)](#node-54) | `Image Remove Background Rembg (mtb)` | 7 / 0 | `IMAGE` · `MASK` |
| [Pick From Batch (mtb)](#node-55) | `Pick From Batch (mtb)` | 3 / 1 | `IMAGE` · `MASK` |
| [Save Image (mtb)](#node-56) | `Save Image (mtb)` | 2 / 0 | `IMAGE` |
| [Stack Images (mtb)](#node-57) | `Stack Images (mtb)` | 1 / 2 | `IMAGE` |
| [Latent Lerp (mtb)](#node-58) | `Latent Lerp (mtb)` | 3 / 0 | `LATENT` |
| [Fit Number (mtb)](#node-59) | `Fit Number (mtb)` | 7 / 0 | `FLOAT` |
| [Math Expression (mtb)](#node-60) | `Math Expression (mtb)` | 1 / 0 | `FLOAT` · `INT` |

<a name="node-51"></a>

### Text To Image (mtb)

Workflow ID `Text To Image (mtb)` · Menu `mtb/generate`

![Text To Image (mtb) · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `font` | `COMBO` | Dropdown |
| Required | `wrap` | `BOOLEAN` | Boolean |
| Required | `trim` | `BOOLEAN` | Boolean |
| Required | `line_height` | `FLOAT` | Float |
| Required | `font_size` | `INT` | 1 to 2500 |
| Required | `width` | `INT` | 1 to 8096 |
| Required | `height` | `INT` | 1 to 8096 |
| Required | `color` | `COLOR` | — |
| Required | `background` | `COLOR` | — |
| Required | `h_align` | `COMBO` | Dropdown |
| Required | `v_align` | `COMBO` | Dropdown |
| Required | `h_offset` | `INT` | 0 to 8096 |
| Required | `v_offset` | `INT` | 0 to 8096 |
| Required | `h_coverage` | `INT` | 1 to 100 |
| Optional | `whisper_chunks` | `WHISPER_CHUNKS` | — |
| Optional | `fps` | `INT` | 1 to 60 |
| Optional | `fade_duration` | `FLOAT` | 0.0 to 5.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-52"></a>

### Unsplash Image (mtb)

Workflow ID `Unsplash Image (mtb)` · Menu `mtb/generate`

![Unsplash Image (mtb) · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 0 to 8096 |
| Required | `height` | `INT` | 0 to 8096 |
| Required | `random_seed` | `INT` | 0 to 100000.0 |
| Optional | `keyword` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-53"></a>

### Concat Images (mtb)

Workflow ID `Concat Images (mtb)` · Menu `mtb/image`

![Concat Images (mtb) · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `reverse` | `BOOLEAN` | Boolean |
| Optional | `on_mismatch` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-54"></a>

### Image Remove Background Rembg (mtb)

Workflow ID `Image Remove Background Rembg (mtb)` · Menu `mtb/image`

![Image Remove Background Rembg (mtb) · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `alpha_matting` | `BOOLEAN` | Boolean |
| Required | `alpha_matting_foreground_threshold` | `INT` | 0 to 255 |
| Required | `alpha_matting_background_threshold` | `INT` | 0 to 255 |
| Required | `alpha_matting_erode_size` | `INT` | 0 to 255 |
| Required | `post_process_mask` | `BOOLEAN` | Boolean |
| Required | `bgcolor` | `COLOR` | — |
| Output 1 | `Image (rgba)` | `IMAGE` | Image batch |
| Output 2 | `Mask` | `MASK` | Mask |
| Output 3 | `Image` | `IMAGE` | Image batch |

<a name="node-55"></a>

### Pick From Batch (mtb)

Workflow ID `Pick From Batch (mtb)` · Menu `mtb/image utils`

![Pick From Batch (mtb) · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `from_direction` | `COMBO` | Dropdown |
| Required | `count` | `INT` | Integer |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-56"></a>

### Save Image (mtb)

Workflow ID `Save Image (mtb)` · Menu `mtb/image utils`

![Save Image (mtb) · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-57"></a>

### Stack Images (mtb)

Workflow ID `Stack Images (mtb)` · Menu `mtb/image utils`

![Stack Images (mtb) · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vertical` | `BOOLEAN` | Boolean |
| Optional | `match_method` | `COMBO` | Dropdown |
| Optional | `output_rgb` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-58"></a>

### Latent Lerp (mtb)

Workflow ID `Latent Lerp (mtb)` · Menu `mtb/latent`

![Latent Lerp (mtb) · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `A` | `LATENT` | Latent samples |
| Required | `B` | `LATENT` | Latent samples |
| Required | `t` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-59"></a>

### Fit Number (mtb)

Workflow ID `Fit Number (mtb)` · Menu `mtb/math`

![Fit Number (mtb) · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | Connected input |
| Required | `clamp` | `BOOLEAN` | Boolean |
| Required | `source_min` | `FLOAT` | Float |
| Required | `source_max` | `FLOAT` | Float |
| Required | `target_min` | `FLOAT` | Float |
| Required | `target_max` | `FLOAT` | Float |
| Required | `easing` | `COMBO` | Dropdown |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-60"></a>

### Math Expression (mtb)

Workflow ID `Math Expression (mtb)` · Menu `mtb/math`

![Math Expression (mtb) · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `expression` | `STRING` | Text |
| Output 1 | `result (float)` | `FLOAT` | Float |
| Output 2 | `result (int)` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
