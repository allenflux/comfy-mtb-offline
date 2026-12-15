# Comfy MTB

[简体中文](README.md) · English

## About

Animate image batches with camera shake, drive parameters from number sequences and refine foreground edges with ViTMatte.

**Features**

- Control horizontal, vertical and rotational shake independently
- Retrieve position and rotation values for each frame
- Refine foreground edges with ViTMatte

<a name="catalog"></a>

[Browse all 86 nodes and wiring diagrams](docs-en/nodes.md)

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

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfy-mtb-offline@0.5.14 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Batch Shake (mtb)`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
