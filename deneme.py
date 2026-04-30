import deepspeech
import numpy as np
import wave

# Paths to the model and scorer files
model_file_path = 'D:/SpeechBrain/deepspeech-0.9.3-models.pbmm'
scorer_file_path = 'D:/SpeechBrain/deepspeech-0.9.3-models.scorer'

# Load the model
ds = deepspeech.Model(model_file_path)
ds.enableExternalScorer(scorer_file_path)

# Function to read WAV file
def read_wav_file(filename):
    with wave.open(filename, 'rb') as wf:
        frames = wf.getnframes()
        buffer = wf.readframes(frames)
        return np.frombuffer(buffer, dtype=np.int16)

# Replace with your WAV file path
audio = read_wav_file(r'C:\Users\ilhan\Downloads\Senordayoksun2.wav')
text = ds.stt(audio)
print("Transcription:", text)
