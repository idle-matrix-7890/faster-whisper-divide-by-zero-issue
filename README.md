# faster-whisper-divide-by-zero-issue

## Introduction

This repo is intended to reproduce an issue seen in faster-whisper 1.1.1 with certain audio files where the process
will terminate with a divide by zero error. This appears to be influenced by the 'word_timestamps' setting and model
in use, but little information is available as the exception kills the process before python can catch an exception.

## Prerequisites

- Install Python 3.10
- Install NVIDIA CUDA 12.3
- Ensure the following CUDA libraries are available on your PATH:
  - cublas64_12.dll (6.14.11.1234)
  - cublasLt64_12.dll (6.14.11.1234)
  - cudnn_cnn64_9.dll (9.10.2.21)
  - cudnn_engines_precompiled64_9.dll (9.10.2.21)
  - cudnn_engines_runtime_compiled64_9.dll (9.10.2.21)
  - cudnn_graph64_9.dll
  - cudnn_heuristic64_9.dll
  - cudnn_ops64_9.dll (9.10.2.21)
  - cudnn64_9.dll (9.10.2.21)
- Create venv and restore frozen dependencies (run the following from the repository root folder in a terminal):
```
  python -m venv venv
  venv\scripts\python -m pip install -U pip
  venv\scripts\python -m pip install -r requirements.txt
```

## Usage

By default, the script will use the [faster-whisper-large-v2](https://huggingface.co/Systran/faster-whisper-large-v2) 
model which is downloaded from HuggingFace if it isn't found, you can provide your own using the --model_dir parameter 

usage: faster-whisper-divide-by-zero-issue [-h] [--model_dir MODEL_DIR]
                                           audio_file

positional arguments:
  audio_file            The path to the audio file to transcribe

options:
  -h, --help            show this help message and exit
  --model_dir MODEL_DIR
                        The path to the folder containing the model to load
                        within faster-whisper

## Example error output

```
C:\dev\faster-whisper-divide-by-zero-issue\venv\Scripts\python.exe C:\dev\faster-whisper-divide-by-zero-issue\main.py "C:\<PATH_TO_MODEL_FOLDER>" C:\<AUDIO_FILE>.wav 
C:\dev\faster-whisper-divide-by-zero-issue\venv\lib\site-packages\ctranslate2\__init__.py:8: UserWarning: pkg_resources is deprecated as an API. See https://setuptools.pypa.io/en/latest/pkg_resources.html. The pkg_resources package is slated for removal as early as 2025-11-30. Refrain from using this package or pin to Setuptools<81.
  import pkg_resources
[2025-08-15 09:20:50.532] [ctranslate2] [thread 34184] [warning] The compute type inferred from the saved model is float16, but the target device or backend do not support efficient float16 computation. The model weights have been automatically converted to use the float32 compute type instead.
INFO:faster_whisper:Processing audio with duration 04:04.692
INFO:faster_whisper:Detected language 'en' with probability 1.00
DEBUG:faster_whisper:Processing segment at 00:00.000
DEBUG:faster_whisper:Processing segment at 00:27.760
DEBUG:faster_whisper:Processing segment at 00:54.800
DEBUG:faster_whisper:Processing segment at 01:22.860
DEBUG:faster_whisper:Processing segment at 01:47.160
DEBUG:faster_whisper:Processing segment at 02:15.020
DEBUG:faster_whisper:Processing segment at 02:40.860
DEBUG:faster_whisper:Processing segment at 03:06.120
DEBUG:faster_whisper:Processing segment at 03:34.680
DEBUG:faster_whisper:Processing segment at 04:04.680
DEBUG:faster_whisper:Compression ratio threshold is not met with temperature 0.0 (13.250000 > 2.400000)

Process finished with exit code -1073741676 (0xC0000094)
```