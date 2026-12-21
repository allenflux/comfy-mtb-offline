# Comfy MTB

[简体中文](README.md) · English

## About

Animate image batches with camera shake, drive parameters from number sequences and refine foreground edges with ViTMatte.

**Features**

- Control horizontal, vertical and rotational shake independently
- Retrieve position and rotation values for each frame
- Refine foreground edges with ViTMatte

<a name="catalog"></a>

**Registry offline ZIP · 0.5.16 · 111 nodes**

[Wiring guide for the original 86 nodes](docs-en/nodes.md) · [25 new nodes](#registry-nodes)

<a name="registry-nodes"></a>

## Transcribe audio with Whisper

| Canvas name and workflow `class_type` | Inputs | Outputs |
| --- | --- | --- |
| `Load Whisper (mtb)` | `model_size`, optional `download_missing` | `pipeline` · `WHISPER_PIPELINE` |
| `Audio To Text (mtb)` | `pipeline`, `audio` (`AUDIO`), `language`, `return_timestamps` | Transcript as `STRING`, structured result as `WHISPER_OUTPUT` |

1. Place the full model, processor and tokenizer under `ComfyUI/models/whisper/whisper-<model_size>/`. The default `tiny` model uses `ComfyUI/models/whisper/whisper-tiny/`. Check for `config.json`, the weights and the processor configuration.
2. Connect the `pipeline` output of Load Whisper to the matching input on Audio To Text. Connect the `AUDIO` output of your audio loader to `audio`.
3. Leave `language` on `auto` or select a language such as `zh` for Mandarin. Keep `return_timestamps=true` for timestamps. Connect the first output to a text preview.

Supply the weights separately. The offline ZIP defaults to `download_missing=false`. If an older workflow enables it, the node also checks the local Hugging Face cache. It does not download files.

### Identify speakers

Send `WHISPER_OUTPUT` to `Process Whisper Output (mtb)`. Connect its `WHISPER_CHUNKS` output and the original audio to `Process Whisper Diarization (mtb)`. Basic transcription works independently of diarization. For speaker labels, install one backend and supply its local files.

- Pyannote requires `pyannote.audio` and `ComfyUI/models/whisper/speaker-diarization-3.1/config.yaml`. Use absolute local paths for the segmentation and embedding models in the configuration.
- NVIDIA NeMo ASR reads `diar_infer.yaml`, `vad.nemo` and `speaker.nemo` from `ComfyUI/models/whisper/nemo/`.

### Audio and image tools

Use `Audio Cut (mtb)` to trim a clip, `Audio Sequence (mtb)` to join clips in order or `Audio Stack (mtb)` to mix them. Image tools include resizing, comparison, color correction and QR code generation. `Load Image From Url (mtb)` needs network access at execution time. Use trusted direct HTTP(S) image links. The loader limits responses to 64 MiB and rejects redirects.

<details>
<summary>Canvas names, inputs and outputs for 25 nodes</summary>

| Workflow `class_type` | Canvas search | First 3 required inputs | Output types in order |
| --- | --- | --- | --- |
| `Audio Cut (mtb)` | `Audio Cut (mtb)` | `audio`, `length`, `offset` | `AUDIO` |
| `Audio Duration (mtb)` | `Audio Duration (mtb)` | `audio` | `INT` |
| `Audio Isolate Speaker (mtb)` | `Audio Isolate Speaker (mtb)` | `audio`, `whisper_data`, `target_speaker` … | `AUDIO` |
| `Audio Resample (mtb)` | `Audio Resample (mtb)` | `audio`, `sample_rate` | `AUDIO` |
| `Audio Sequence (mtb)` | `Audio Sequence (mtb)` | `silence_duration` | `AUDIO` |
| `Audio Stack (mtb)` | `Audio Stack (mtb)` | — | `AUDIO` |
| `Audio To Text (mtb)` | `Audio To Text (mtb)` | `pipeline`, `audio`, `language` … | `STRING`, `WHISPER_OUTPUT` |
| `Blur (mtb)` | `Blur (mtb)` | `image`, `sigmaX`, `sigmaY` | `IMAGE` |
| `Color Correct (mtb)` | `Color Correct (mtb)` | `image`, `clamp`, `gamma` … | `IMAGE` |
| `Color Correct GPU (mtb)` | `Color Correct GPU (mtb)` | `image`, `force_gpu`, `clamp` … | `IMAGE` |
| `Colored Image (mtb)` | `Colored Image (mtb)` | `color`, `width`, `height` | `IMAGE` |
| `Coordinates To String (mtb)` | `Coordinates To String (mtb)` | `coordinates`, `frame` | `STRING` |
| `Extract Coordinates From Image (mtb)` | `Extract Coordinates From Image (mtb)` | `threshold`, `max_points` | `BATCH_COORDINATES`, `IMAGE` |
| `Image Compare (mtb)` | `Image Compare (mtb)` | `imageA`, `imageB`, `mode` | `IMAGE` |
| `Image Premultiply (mtb)` | `Image Premultiply (mtb)` | `image`, `mask`, `invert` | `IMAGE` |
| `Image Resize Factor (mtb)` | `Image Resize Factor (mtb)` | `image`, `factor`, `supersample` … | `IMAGE`, `MASK` |
| `Image Tile Offset (mtb)` | `Image Tile Offset (mtb)` | `image`, `tilesX`, `tilesY` | `IMAGE` |
| `Load Image From Url (mtb)` | `Load Image From Url (mtb)` | `url`, `retry_count`, `retry_interval` | `IMAGE` |
| `Load Whisper (mtb)` | `Load Whisper (mtb)` | `model_size` | `WHISPER_PIPELINE` |
| `Mask To Image (mtb)` | `Mask To Image (mtb)` | `mask`, `color`, `background` | `IMAGE` |
| `Process Whisper Diarization (mtb)` | `Process Whisper Diarization (mtb)` | `whisper_chunks`, `audio`, `backend` … | `WHISPER_CHUNKS` |
| `Process Whisper Output (mtb)` | `Process Whisper Output (mtb)` | `whisper_output`, `min_chunk_length` | `STRING`, `WHISPER_CHUNKS` |
| `Qr Code (mtb)` | `Qr Code (mtb)` | `url`, `width`, `height` … | `IMAGE` |
| `Save Image Grid (mtb)` | `Save Image Grid (mtb)` | `images`, `filename_prefix`, `save_intermediate` | — |
| `Sharpen (mtb)` | `Sharpen (mtb)` | `image`, `sharpen_radius`, `sigma_x` … | `IMAGE` |

</details>

## Examples

<details>
<summary>Add camera shake to a frame sequence</summary>

1. Load consecutive frames.
2. Set horizontal and vertical displacement.
3. Adjust the shake frequency.
4. Preview the camera motion.

Nodes · [Load Image Sequence (mtb)](docs-en/ports-01.md#node-6) · [Batch Shake (mtb)](docs-en/ports-03.md#node-22)

![Add camera shake to a frame sequence (Chinese diagram)](docs-cn/art/workflow.svg)

![Load Image Sequence (mtb) wiring diagram](docs-cn/art/node-006.svg)

</details>

<details>
<summary>Boolean negation</summary>

The workflow applies logical negation to `False` and previews the Boolean result.

Example node · [Boolean Not (mtb)](docs-en/ports-08.md#node-76)

![Boolean negation](docs-cn/art/node-076.svg)

</details>

## ComfyUI workflow

[Boolean negation · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/003-boolean-not.json)

The preview should contain `True`.

[Generate seamless textures · JSON](examples/05-seamless_texture.json) · [Animate a transition between prompts · JSON](examples/03-animation_builder-condition-lerp.json)

## Model management in the offline package · 0.5.16

Whisper stays on the CPU between requests. Chunks and language detection share one managed session. Only that model is offloaded after completion or interruption. Generation settings and the decoder position limit determine the token budget independently of the audio mask.

Keep the complete local checkpoint in `models/whisper/whisper-large-v3-turbo/` when selecting `large-v3-turbo`. The package retains all 111 node IDs.

[PR #1](https://github.com/allenflux/comfy-mtb-offline/pull/1)

<a name="install"></a>

## Installation

This guide covers the Registry offline ZIP. Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`. If your registry lists this version, point the CLI to it and run the following command.

```bash
comfy node install comfy-mtb-offline@0.5.16 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Batch Shake (mtb)`.

Target environment · Linux x86_64 · Python 3.12 · ComfyUI 0.49.0

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
