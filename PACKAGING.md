# Packaging & Hardening Summary — `comfy-mtb-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfy-mtb-offline` |
| Version | `0.5.6` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/melMass/comfy_mtb` (`unknown`) |
| Python Files Modified | `22` / `95` |
| OOM Preflight Call Sites Guarded | `62` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `5` |
| Runtime `pip` Calls Neutralized | `3` |
| `torch.cuda.empty_cache()` Guarded | `1` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `3` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |

## 本轮复核（2026-12-12）

- Hugging Face 本地模型缺失时提示配置路径、文件、缓存与修复步骤，保留原异常类型。
- 将运行时依赖名映射移出已移除的安装模块，修复启动导入。
- ZIP 候选版本为 `0.5.6`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。
