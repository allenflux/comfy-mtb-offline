"""Dependency names used by the node registry and the diagnostics endpoint."""

pip_map = {
    "onnxruntime-gpu": "onnxruntime",
    "opencv-contrib": "cv2",
    "tb-nightly": "tensorboard",
    "protobuf": "google.protobuf",
    "qrcode[pil]": "qrcode",
}


def get_node_dependencies():
    return {
        "QrCode": ["qrcode"],
        "DeepBump": ["onnxruntime"],
        "FaceSwap": ["insightface", "onnxruntime"],
        "LoadFaceSwapModel": ["insightface", "onnxruntime"],
        "LoadFaceAnalysisModel": ["basicsr"],
        "Quantize": ["bitsandbytes"],
        "SaveGif": ["av"],
    }
