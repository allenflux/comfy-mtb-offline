"""Run with ComfyUI on PYTHONPATH. No model weights or downloads required."""
import importlib
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import torch
from comfy import model_management as mm


ROOT = Path(__file__).resolve().parents[1]


def package(name, path):
    module = ModuleType(name)
    module.__path__ = [str(path)]
    return module


def load_audio():
    with patch.dict(sys.modules, {
        "_mtb_test": package("_mtb_test", ROOT),
        "_mtb_test.nodes": package("_mtb_test.nodes", ROOT / "nodes"),
        "_mtb_test.log": SimpleNamespace(log=Mock()),
        "_mtb_test.utils": SimpleNamespace(get_model_path=Mock()),
        "torchaudio": ModuleType("torchaudio"),
    }):
        return importlib.import_module("_mtb_test.nodes.audio")


audio = load_audio()


class TinyWhisper(torch.nn.Linear):
    config = SimpleNamespace(max_length=20, max_target_positions=448)
    generation_config = SimpleNamespace(max_length=448)

    @property
    def device(self):
        return self.weight.device

    @property
    def dtype(self):
        return self.weight.dtype


class WhisperTest(unittest.TestCase):
    def test_decoder_limits(self):
        model = TinyWhisper(2, 2)
        for limit, expected in [(448, 448), (None, 448), (800, 448), (96, 96)]:
            model.generation_config = SimpleNamespace(max_length=limit)
            self.assertEqual(audio._whisper_max_length(model), expected)
        model.generation_config = None
        self.assertEqual(audio._whisper_max_length(model), 448)

    def test_reuse_multi_chunk_and_interrupt(self):
        model = TinyWhisper(2, 2)
        processor = Mock(return_value=SimpleNamespace(
            input_features=torch.zeros(1, 2, 16),
            attention_mask=torch.ones(1, 16),
        ))
        processor.tokenizer.convert_ids_to_tokens.return_value = ["tail"]
        processor.batch_decode.return_value = ["tail"]
        model.generate = Mock(return_value=torch.zeros(1, 40, dtype=torch.long))
        pipeline = {"processor": processor, "model": model}
        sample = {"waveform": torch.zeros(1, 1, 31 * 16000), "sample_rate": 16000}
        before = mm.loaded_models()
        transcribe = audio.MTB_AudioToText().transcribe
        self.assertEqual(transcribe(pipeline, sample, "en")[0], "tail tail")
        self.assertEqual(model.generate.call_count, 2)
        args = model.generate.call_args.kwargs
        self.assertEqual(args["max_length"], 448)
        self.assertEqual(args["attention_mask"].shape[-1], 16)
        self.assertTrue(processor.call_args.kwargs["return_attention_mask"])
        model.generate.side_effect = KeyboardInterrupt
        with self.assertRaises(KeyboardInterrupt):
            transcribe(pipeline, sample, "en")
        self.assertEqual(model.device.type, "cpu")
        self.assertEqual(mm.loaded_models(), before)


if __name__ == "__main__":
    unittest.main()
