from transformers import pipeline

transcriber = pipeline("automatic-speech-recognition", model="openai/whisper-base.en", device="cpu")
print(transcriber("audio.wav")["text"])
