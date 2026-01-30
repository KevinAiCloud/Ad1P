import ffmpeg
import whisper
import os

INPUT_AUDIO = r"C:\Users\KevinRuban\Downloads\sample_audio.wav"      # raw MP3 audio
OUTPUT_AUDIO = "processed.wav"  # Temporary WAV for AI

# ar=16000   sample rate (16 kHz)
# ac=1       mono audio
# sample_fmt=s16  16-bit depth
(
    ffmpeg
    .input(INPUT_AUDIO)
    .output(OUTPUT_AUDIO, ar=16000, ac=1, sample_fmt='s16')
    .overwrite_output()
    .run(quiet=True)
)
print("Audio converted to WAV (16kHz, mono, 16-bit)")

# Options: tiny,base,small,medium,large
model = whisper.load_model("base")
print("Whisper model loaded")

result = model.transcribe(OUTPUT_AUDIO)

print("\n Transcription Output:\n")
print(result["text"])

os.remove(OUTPUT_AUDIO)
