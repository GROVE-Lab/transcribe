import whisper
import os
import sys
import subprocess
from tqdm import tqdm

print("Whisper version:", whisper.__version__)
print("Current working directory:", os.getcwd())

try:
    r = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True)
    print(r.stdout[:200])
except FileNotFoundError as e:
    print(f"ffmpeg NOT found by kernel: {e}")

print("Available models:", whisper.available_models())

model = input("Enter model name:").strip()

if model not in whisper.available_models():
    print(f"ERROR: Model '{model}' is not available. Please choose from: {', '.join(whisper.available_models())}")
    sys.exit(1)

transcribe_model= whisper.load_model(model)

arguments = len(sys.argv) - 1

if arguments < 1:
    print("ERROR: No input file provided")
    sys.exit(1)

user_args = sys.argv[1:]

for index, file in enumerate(tqdm(user_args, desc="Transcribing"), start = 1):
    if not "wav" in file and not "mp3" in file and not "m4a" in file:
        print(f"ERROR: Input file must be a .wav, .mp3, or .m4a file: {file}")
        continue

    txt_file_name = os.path.splitext(file)[0] + ".txt"

    if os.path.exists(txt_file_name):
        print(f"SKIP: {file} already transcribed -> {txt_file_name}")
        continue

    print(f"Processing file {index}/{arguments}: {file}")
    result = transcribe_model.transcribe(file, verbose=None)
    content = result["text"]
    with open(txt_file_name, "w", encoding="utf-8") as f:
        f.write(content)


