from faster_whisper import WhisperModel
import logging
import argparse

logging.basicConfig()
logging.getLogger("faster_whisper").setLevel(logging.DEBUG)

parser = argparse.ArgumentParser("faster-whisper-divide-by-zero-issue")
parser.add_argument("audio_file", help="The path to the audio file to transcribe", type=str)
parser.add_argument("--model_dir", help="The path to the folder containing the model to load within faster-whisper", type=str, default="large-v2")
args = parser.parse_args()

device_index = 0
cpu_threads = 1

model = WhisperModel(args.model_dir, device_index=device_index, cpu_threads=cpu_threads)
segments, info = model.transcribe(args.audio_file, word_timestamps=True)
segments = list(segments)
