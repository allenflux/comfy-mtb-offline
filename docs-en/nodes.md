# Comfy MTB · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [batch_processing](#group-1) (2)
- [image](#group-2) (1)
- [mtb/IO](#group-3) (6)
- [mtb/animation](#group-4) (2)
- [mtb/batch](#group-5) (15)
- [mtb/color](#group-6) (1)
- [mtb/conditioning](#group-7) (4)
- [mtb/converters](#group-8) (1)
- [mtb/crop](#group-9) (7)
- [mtb/curve](#group-10) (2)
- [mtb/debug](#group-11) (2)
- [mtb/decode](#group-12) (1)
- [mtb/facetools](#group-13) (5)
- [mtb/filters](#group-14) (1)
- [mtb/generate](#group-15) (2)
- [mtb/image](#group-16) (2)
- [mtb/image utils](#group-17) (3)
- [mtb/latent](#group-18) (1)
- [mtb/math](#group-19) (2)
- [mtb/number](#group-20) (3)
- [mtb/postshot](#group-21) (2)
- [mtb/prune](#group-22) (1)
- [mtb/string](#group-23) (1)
- [mtb/tensor_ops](#group-24) (1)
- [mtb/textures](#group-25) (2)
- [mtb/transform](#group-26) (1)
- [mtb/utils](#group-27) (13)
- [mtb/vitmatte](#group-28) (2)

</details>

<a name="group-1"></a>

### batch_processing

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Batch To Sublist (mtb)](ports-01.md#node-1) | `Image Batch To Sublist (mtb)` | 1 / 2 | `IMAGE` · `MASK` · `INT` |
| [Sublist To Image Batch (mtb)](ports-01.md#node-2) | `Sublist To Image Batch (mtb)` | 1 / 0 | `IMAGE` |

<a name="group-2"></a>

### image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image H264 Compression (mtb)](ports-01.md#node-3) | `Image H264 Compression (mtb)` | 2 / 0 | `IMAGE` |

<a name="group-3"></a>

### mtb/IO

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Add To Playlist (mtb)](ports-01.md#node-4) | `Add To Playlist (mtb)` | 4 / 0 | Output node |
| [Export With Ffmpeg (mtb)](ports-01.md#node-5) | `Export With Ffmpeg (mtb)` | 4 / 2 | `VIDEO` |
| [Load Image Sequence (mtb)](ports-01.md#node-6) | `Load Image Sequence (mtb)` | 2 / 1 | `IMAGE` · `MASK` · `INT` |
| [Read Playlist (mtb)](ports-01.md#node-7) | `Read Playlist (mtb)` | 4 / 0 | `PLAYLIST` |
| [Save Gif (mtb)](ports-01.md#node-8) | `Save Gif (mtb)` | 7 / 0 | Output node |
| [Save Image Sequence (mtb)](ports-01.md#node-9) | `Save Image Sequence (mtb)` | 3 / 0 | Output node |

<a name="group-4"></a>

### mtb/animation

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Animation Builder (mtb)](ports-01.md#node-10) | `Animation Builder (mtb)` | 5 / 0 | `INT` · `FLOAT` · `BOOLEAN` |
| [Get Batch From History (mtb)](ports-02.md#node-11) | `Get Batch From History (mtb)` | 4 / 1 | `IMAGE` |

<a name="group-5"></a>

### mtb/batch

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Batch Float (mtb)](ports-02.md#node-12) | `Batch Float (mtb)` | 5 / 0 | `FLOATS` |
| [Batch Float Assemble (mtb)](ports-02.md#node-13) | `Batch Float Assemble (mtb)` | 1 / 0 | `FLOATS` |
| [Batch Float Fill (mtb)](ports-02.md#node-14) | `Batch Float Fill (mtb)` | 4 / 0 | `FLOATS` |
| [Batch Float Fit (mtb)](ports-02.md#node-15) | `Batch Float Fit (mtb)` | 8 / 0 | `FLOATS` |
| [Batch Float Normalize (mtb)](ports-02.md#node-16) | `Batch Float Normalize (mtb)` | 1 / 0 | `FLOATS` |
| [Batch From Folder (mtb)](ports-02.md#node-17) | `Batch From Folder (mtb)` | 5 / 1 | `IMAGE` |
| [Batch Make (mtb)](ports-02.md#node-18) | `Batch Make (mtb)` | 2 / 1 | `IMAGE` |
| [Batch Merge (mtb)](ports-02.md#node-19) | `Batch Merge (mtb)` | 2 / 0 | `IMAGE` |
| [Batch Sequence (mtb)](ports-02.md#node-20) | `Batch Sequence (mtb)` | 1 / 0 | `IMAGE` |
| [Batch Sequence Plus (mtb)](ports-03.md#node-21) | `Batch Sequence Plus (mtb)` | 3 / 0 | `IMAGE` |
| [Batch Shake (mtb)](ports-03.md#node-22) | `Batch Shake (mtb)` | 8 / 0 | `IMAGE` · `FLOATS` |
| [Batch Shape (mtb)](ports-03.md#node-23) | `Batch Shape (mtb)` | 11 / 0 | `IMAGE` |
| [Batch Time Wrap (mtb)](ports-03.md#node-24) | `Batch Time Wrap (mtb)` | 3 / 0 | `IMAGE` · `FLOATS` |
| [Batch2d Transform (mtb)](ports-03.md#node-25) | `Batch2d Transform (mtb)` | 3 / 6 | `IMAGE` |
| [Plot Batch Float (mtb)](ports-03.md#node-26) | `Plot Batch Float (mtb)` | 5 / 0 | `IMAGE` |

<a name="group-6"></a>

### mtb/color

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Color Input (mtb)](ports-03.md#node-27) | `Color Input (mtb)` | 1 / 0 | `COLOR` |

<a name="group-7"></a>

### mtb/conditioning

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Interpolate Clip Sequential (mtb)](ports-03.md#node-28) | `Interpolate Clip Sequential (mtb)` | 4 / 0 | `CONDITIONING` |
| [Interpolate Condition (mtb)](ports-03.md#node-29) | `Interpolate Condition (mtb)` | 1 / 0 | `CONDITIONING` |
| [Smart Step (mtb)](ports-03.md#node-30) | `Smart Step (mtb)` | 3 / 0 | `INT` |
| [Styles Loader (mtb)](ports-04.md#node-31) | `Styles Loader (mtb)` | 1 / 0 | `STRING` |

<a name="group-8"></a>

### mtb/converters

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Any To String (mtb)](ports-04.md#node-32) | `Any To String (mtb)` | 1 / 0 | `STRING` |

<a name="group-9"></a>

### mtb/crop

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Bbox (mtb)](ports-04.md#node-33) | `Bbox (mtb)` | 4 / 0 | `BBOX` |
| [BBox Force Dimensions (mtb)](ports-04.md#node-34) | `BBox Force Dimensions (mtb)` | 4 / 1 | `BBOX` |
| [Bbox From Mask (mtb)](ports-04.md#node-35) | `Bbox From Mask (mtb)` | 2 / 1 | `BBOX` · `IMAGE` |
| [Crop (mtb)](ports-04.md#node-36) | `Crop (mtb)` | 1 / 6 | `IMAGE` · `MASK` · `BBOX` |
| [Split Bbox (mtb)](ports-04.md#node-37) | `Split Bbox (mtb)` | 1 / 0 | `INT` |
| [Uncrop (mtb)](ports-04.md#node-38) | `Uncrop (mtb)` | 4 / 0 | `IMAGE` |
| [Upscale Bbox By (mtb)](ports-04.md#node-39) | `Upscale Bbox By (mtb)` | 2 / 0 | `BBOX` |

<a name="group-10"></a>

### mtb/curve

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Curve (mtb)](ports-04.md#node-40) | `Curve (mtb)` | 1 / 0 | `FLOAT_CURVE` |
| [Curve To Float (mtb)](ports-05.md#node-41) | `Curve To Float (mtb)` | 2 / 0 | `FLOATS` · `FLOAT` |

<a name="group-11"></a>

### mtb/debug

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Debug (mtb)](ports-05.md#node-42) | `Debug (mtb)` | 1 / 1 | Output node |
| [Save Tensors (mtb)](ports-05.md#node-43) | `Save Tensors (mtb)` | 1 / 3 | Output node |

<a name="group-12"></a>

### mtb/decode

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Vae Decode (mtb)](ports-05.md#node-44) | `Vae Decode (mtb)` | 5 / 0 | `IMAGE` |

<a name="group-13"></a>

### mtb/facetools

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Face Swap (mtb)](ports-05.md#node-45) | `Face Swap (mtb)` | 5 / 1 | `IMAGE` |
| [Load Face Analysis Model (mtb)](ports-05.md#node-46) | `Load Face Analysis Model (mtb)` | 1 / 0 | `FACE_ANALYSIS_MODEL` |
| [Load Face Enhance Model (mtb)](ports-05.md#node-47) | `Load Face Enhance Model (mtb)` | 2 / 1 | `FACEENHANCE_MODEL` |
| [Load Face Swap Model (mtb)](ports-05.md#node-48) | `Load Face Swap Model (mtb)` | 1 / 0 | `FACESWAP_MODEL` |
| [Restore Face (mtb)](ports-05.md#node-49) | `Restore Face (mtb)` | 6 / 1 | `IMAGE` |

<a name="group-14"></a>

### mtb/filters

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Filter Z (mtb)](ports-05.md#node-50) | `Filter Z (mtb)` | 5 / 0 | `IMAGE` |

<a name="group-15"></a>

### mtb/generate

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Text To Image (mtb)](ports-06.md#node-51) | `Text To Image (mtb)` | 15 / 3 | `IMAGE` |
| [Unsplash Image (mtb)](ports-06.md#node-52) | `Unsplash Image (mtb)` | 3 / 1 | `IMAGE` |

<a name="group-16"></a>

### mtb/image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Concat Images (mtb)](ports-06.md#node-53) | `Concat Images (mtb)` | 1 / 1 | `IMAGE` |
| [Image Remove Background Rembg (mtb)](ports-06.md#node-54) | `Image Remove Background Rembg (mtb)` | 7 / 0 | `IMAGE` · `MASK` |

<a name="group-17"></a>

### mtb/image utils

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Pick From Batch (mtb)](ports-06.md#node-55) | `Pick From Batch (mtb)` | 3 / 1 | `IMAGE` · `MASK` |
| [Save Image (mtb)](ports-06.md#node-56) | `Save Image (mtb)` | 2 / 0 | `IMAGE` |
| [Stack Images (mtb)](ports-06.md#node-57) | `Stack Images (mtb)` | 1 / 2 | `IMAGE` |

<a name="group-18"></a>

### mtb/latent

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Latent Lerp (mtb)](ports-06.md#node-58) | `Latent Lerp (mtb)` | 3 / 0 | `LATENT` |

<a name="group-19"></a>

### mtb/math

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Fit Number (mtb)](ports-06.md#node-59) | `Fit Number (mtb)` | 7 / 0 | `FLOAT` |
| [Math Expression (mtb)](ports-06.md#node-60) | `Math Expression (mtb)` | 1 / 0 | `FLOAT` · `INT` |

<a name="group-20"></a>

### mtb/number

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Float To Number (mtb)](ports-07.md#node-61) | `Float To Number (mtb)` | 1 / 0 | `NUMBER` |
| [Int To Bool (mtb)](ports-07.md#node-62) | `Int To Bool (mtb)` | 1 / 0 | `BOOLEAN` |
| [Int To Number (mtb)](ports-07.md#node-63) | `Int To Number (mtb)` | 1 / 0 | `NUMBER` |

<a name="group-21"></a>

### mtb/postshot

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Postshot Export (mtb)](ports-07.md#node-64) | `Postshot Export (mtb)` | 3 / 0 | `STRING` |
| [Postshot Train (mtb)](ports-07.md#node-65) | `Postshot Train (mtb)` | 6 / 7 | `STRING` |

<a name="group-22"></a>

### mtb/prune

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Model Pruner (mtb)](ports-07.md#node-66) | `Model Pruner (mtb)` | 11 / 3 | Output node |

<a name="group-23"></a>

### mtb/string

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [String Replace (mtb)](ports-07.md#node-67) | `String Replace (mtb)` | 4 / 0 | `STRING` |

<a name="group-24"></a>

### mtb/tensor_ops

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Tensor Ops (mtb)](ports-07.md#node-68) | `Tensor Ops (mtb)` | 9 / 1 | `IMAGE` |

<a name="group-25"></a>

### mtb/textures

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Deep Bump (mtb)](ports-07.md#node-69) | `Deep Bump (mtb)` | 5 / 1 | `IMAGE` |
| [Model Patch Seamless (mtb)](ports-07.md#node-70) | `Model Patch Seamless (mtb)` | 5 / 0 | `MODEL` |

<a name="group-26"></a>

### mtb/transform

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Transform Image (mtb)](ports-08.md#node-71) | `Transform Image (mtb)` | 8 / 4 | `IMAGE` |

<a name="group-27"></a>

### mtb/utils

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Apply Text Template (mtb)](ports-08.md#node-72) | `Apply Text Template (mtb)` | 1 / 0 | `STRING` |
| [Apply Vit Matte (mtb)](ports-08.md#node-73) | `Apply Vit Matte (mtb)` | 4 / 0 | `IMAGE` · `MASK` |
| [Auto Pan Equilateral (mtb)](ports-08.md#node-74) | `Auto Pan Equilateral (mtb)` | 7 / 3 | `IMAGE` |
| [Batch Float Math (mtb)](ports-08.md#node-75) | `Batch Float Math (mtb)` | 2 / 0 | `FLOATS` |
| [Boolean Not (mtb)](ports-08.md#node-76) | `Boolean Not (mtb)` | 1 / 0 | `BOOLEAN` |
| [End Clock (mtb)](ports-08.md#node-77) | `End Clock (mtb)` | 1 / 1 | `*` · `STRING` · `FLOAT` … |
| [Float To Floats (mtb)](ports-08.md#node-78) | `Float To Floats (mtb)` | 1 / 0 | `FLOATS` |
| [Floats To Float (mtb)](ports-08.md#node-79) | `Floats To Float (mtb)` | 1 / 0 | `FLOAT` |
| [Floats To Ints (mtb)](ports-08.md#node-80) | `Floats To Ints (mtb)` | 1 / 0 | `INTS` · `INT` |
| [Get Item (mtb)](ports-09.md#node-81) | `Get Item (mtb)` | 2 / 0 | `*` |
| [Match Dimensions (mtb)](ports-09.md#node-82) | `Match Dimensions (mtb)` | 3 / 0 | `IMAGE` · `INT` |
| [Start Clock (mtb)](ports-09.md#node-83) | `Start Clock (mtb)` | 2 / 1 | `*` · `STRING` |
| [To Device (mtb)](ports-09.md#node-84) | `To Device (mtb)` | 2 / 2 | `IMAGE` · `MASK` |

<a name="group-28"></a>

### mtb/vitmatte

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Generate Trimap (mtb)](ports-09.md#node-85) | `Generate Trimap (mtb)` | 3 / 0 | `IMAGE` |
| [Load Vit Matte Model (mtb)](ports-09.md#node-86) | `Load Vit Matte Model (mtb)` | 2 / 0 | `VITMATTE_MODEL` |
