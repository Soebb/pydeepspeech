# pydeepspeech

A simple speech-to-text tool for long WAV recordings. It uses Mozilla DeepSpeech 0.9.3 and WebRTC VAD to split long audio into speech segments before transcription.

The DeepSpeech Python wheels are provided by the [Soebb/deepspeech](https://github.com/Soebb/deepspeech) project. The package automatically selects the matching wheel for your Python version and operating system.

## Supported environments

| Operating system | Architecture | Python |
|---|---|---|
| Linux | x86_64 | 3.10–3.15 |
| Windows | x86_64 | 3.10–3.15 |

macOS, ARM, and other architectures are not currently supported because this project does not publish matching DeepSpeech wheels for them.

## Installation

Use a virtual environment (recommended), then install the current repository version:

```bash
python -m pip install --upgrade pip
python -m pip install "git+https://github.com/Soebb/pydeepspeech.git"
```

Alternatively, clone this repository and run `python -m pip install .` from its root directory.

The installer selects one of the 12 DeepSpeech wheels from the [v0.9.3 GitHub Release](https://github.com/Soebb/deepspeech/releases/tag/v0.9.3), based on the active Python version and platform. The GitHub source install is recommended until this updated package version is published to PyPI.

## Quick start

Transcribe a WAV file:

```bash
pydeepspeech --wav_file input.wav --aggressive 1 --out_file transcript.txt
```

The input must be mono, 16-bit PCM WAV audio sampled at 8, 16, or 32 kHz. The VAD transcription pipeline currently requires 16 kHz audio.

If `--out_file` is omitted, the transcript is written beside the input WAV file with a `.txt` extension.

## Models

On first use, the package downloads the standard English DeepSpeech 0.9.3 acoustic model and scorer from the original Mozilla release. These model files are separate from the Python wheels.

To provide your own model files:

```bash
pydeepspeech --wav_file input.wav --out_file transcript.txt --model_dir /path/to/models
```

The model directory must contain one `.pbmm` file and one `.scorer` file.

You can also install model files manually:

```bash
pydeepspeech_installmodels --pbmm /path/to/model.pbmm --scorer /path/to/model.scorer
```

The `--pbmm` and `--scorer` arguments also accept URLs.

## Python API

```python
from pydeepspeech.transcribe import transcribe

transcript = transcribe(
    aggressive=1,
    audio="input.wav",
    model=None,  # Download/use the default model directory.
    just_as_text=True,
)
print(transcript)
```

## Development and tests

```bash
python -m pip install -e ".[test]"
python -m pytest
```

The GitHub Actions workflows smoke-test installation and imports on all supported Python versions on Linux and Windows.

## DeepSpeech wheel builds

The 12 platform-specific wheels are published separately in [Soebb/deepspeech Releases](https://github.com/Soebb/deepspeech/releases). They are not downloaded from the temporary GitHub Actions artifact storage, so their availability is not affected by artifact expiration.

## License

MIT. See [LICENSE](LICENSE).
