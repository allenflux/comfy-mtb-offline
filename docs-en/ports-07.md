# Comfy MTB · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Float To Number (mtb)](#node-61) | `Float To Number (mtb)` | 1 / 0 | `NUMBER` |
| [Int To Bool (mtb)](#node-62) | `Int To Bool (mtb)` | 1 / 0 | `BOOLEAN` |
| [Int To Number (mtb)](#node-63) | `Int To Number (mtb)` | 1 / 0 | `NUMBER` |
| [Postshot Export (mtb)](#node-64) | `Postshot Export (mtb)` | 3 / 0 | `STRING` |
| [Postshot Train (mtb)](#node-65) | `Postshot Train (mtb)` | 6 / 7 | `STRING` |
| [Model Pruner (mtb)](#node-66) | `Model Pruner (mtb)` | 11 / 3 | Output node |
| [String Replace (mtb)](#node-67) | `String Replace (mtb)` | 4 / 0 | `STRING` |
| [Tensor Ops (mtb)](#node-68) | `Tensor Ops (mtb)` | 9 / 1 | `IMAGE` |
| [Deep Bump (mtb)](#node-69) | `Deep Bump (mtb)` | 5 / 1 | `IMAGE` |
| [Model Patch Seamless (mtb)](#node-70) | `Model Patch Seamless (mtb)` | 5 / 0 | `MODEL` |

<a name="node-61"></a>

### Float To Number (mtb)

Workflow ID `Float To Number (mtb)` · Menu `mtb/number`

![Float To Number (mtb) · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `float` | `FLOAT` | Connected input |
| Output 1 | `NUMBER` | `NUMBER` | — |

<a name="node-62"></a>

### Int To Bool (mtb)

Workflow ID `Int To Bool (mtb)` · Menu `mtb/number`

![Int To Bool (mtb) · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `int` | `INT` | Integer |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-63"></a>

### Int To Number (mtb)

Workflow ID `Int To Number (mtb)` · Menu `mtb/number`

![Int To Number (mtb) · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `int` | `INT` | Connected input |
| Output 1 | `NUMBER` | `NUMBER` | — |

<a name="node-64"></a>

### Postshot Export (mtb)

Workflow ID `Postshot Export (mtb)` · Menu `mtb/postshot`

![Postshot Export (mtb) · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `project_file` | `STRING` | Connected input |
| Required | `export_splat_ply` | `STRING` | Text |
| Required | `postshot_cli` | `STRING` | Text |
| Output 1 | `exported_ply_path` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-65"></a>

### Postshot Train (mtb)

Workflow ID `Postshot Train (mtb)` · Menu `mtb/postshot`

![Postshot Train (mtb) · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `profile` | `COMBO` | Dropdown |
| Required | `image_select` | `COMBO` | Dropdown |
| Required | `train_steps_limit` | `INT` | 1 to 1000 |
| Required | `output_path` | `STRING` | Text |
| Required | `postshot_cli` | `STRING` | Text |
| Optional | `gpu` | `INT` | 0 to 255 |
| Optional | `num_train_images` | `INT` | Integer |
| Optional | `max_image_size` | `INT` | Integer |
| Optional | `max_num_features` | `INT` | Integer |
| Optional | `splat_density` | `FLOAT` | 0.125 to 8.0 |
| Optional | `max_num_splats` | `INT` | Integer |
| Optional | `export_splat_ply` | `STRING` | Text |
| Output 1 | `project_file_path` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-66"></a>

### Model Pruner (mtb)

Workflow ID `Model Pruner (mtb)` · Menu `mtb/prune`

![Model Pruner (mtb) · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `save_separately` | `BOOLEAN` | Boolean |
| Required | `save_folder` | `STRING` | Text |
| Required | `fix_clip` | `BOOLEAN` | Boolean |
| Required | `remove_junk` | `BOOLEAN` | Boolean |
| Required | `ema_mode` | `COMBO` | Dropdown |
| Required | `precision_unet` | `COMBO` | Dropdown |
| Required | `operation_unet` | `COMBO` | Dropdown |
| Required | `precision_clip` | `COMBO` | Dropdown |
| Required | `operation_clip` | `COMBO` | Dropdown |
| Required | `precision_vae` | `COMBO` | Dropdown |
| Required | `operation_vae` | `COMBO` | Dropdown |
| Optional | `unet` | `MODEL` | Diffusion model |
| Optional | `clip` | `CLIP` | Text encoder |
| Optional | `vae` | `VAE` | VAE |

This node can serve as a workflow output.

<a name="node-67"></a>

### String Replace (mtb)

Workflow ID `String Replace (mtb)` · Menu `mtb/string`

![String Replace (mtb) · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Connected input |
| Required | `old` | `STRING` | Text |
| Required | `new` | `STRING` | Text |
| Required | `use_regex` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-68"></a>

### Tensor Ops (mtb)

Workflow ID `Tensor Ops (mtb)` · Menu `mtb/tensor_ops`

![Tensor Ops (mtb) · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tensor` | `IMAGE` | Image batch |
| Required | `operation` | `COMBO` | Dropdown |
| Required | `value` | `FLOAT` | -1000000.0 to 1000000.0 |
| Required | `source_min` | `FLOAT` | -1000000.0 to 1000000.0 |
| Required | `source_max` | `FLOAT` | -1000000.0 to 1000000.0 |
| Required | `target_min` | `FLOAT` | -1000000.0 to 1000000.0 |
| Required | `target_max` | `FLOAT` | -1000000.0 to 1000000.0 |
| Required | `dtype` | `COMBO` | `uint8` / `float32` / `float16` / `bfloat16` |
| Required | `use_mean` | `BOOLEAN` | Boolean |
| Optional | `target_tensor` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-69"></a>

### Deep Bump (mtb)

Workflow ID `Deep Bump (mtb)` · Menu `mtb/textures`

![Deep Bump (mtb) · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `Color to Normals` / `Normals to Curvature` / `Normals to Height` |
| Required | `color_to_normals_overlap` | `COMBO` | Dropdown |
| Required | `normals_to_curvature_blur_radius` | `COMBO` | Dropdown |
| Required | `normals_to_height_seamless` | `BOOLEAN` | Boolean |
| Optional | `auto_download` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-70"></a>

### Model Patch Seamless (mtb)

Workflow ID `Model Patch Seamless (mtb)` · Menu `mtb/textures`

![Model Patch Seamless (mtb) · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `startStep` | `INT` | Integer |
| Required | `stopStep` | `INT` | Integer |
| Required | `tilingX` | `BOOLEAN` | Boolean |
| Required | `tilingY` | `BOOLEAN` | Boolean |
| Output 1 | `Original Model (passthrough)` | `MODEL` | Diffusion model |
| Output 2 | `Patched Model` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
