import os
import pandas as pd
from pydub import AudioSegment

# Set your base directory where your MP3 files are actually stored
AUDIO_BASE_DIR = r"D:\SpeechBrain\tr\clips"

def convert_mp3_to_wav(mp3_path, wav_path):
    try:
        # Load MP3 and convert to 16kHz, mono, 16-bit PCM
        audio = AudioSegment.from_mp3(mp3_path)
        audio = audio.set_frame_rate(16000).set_channels(1).set_sample_width(2)
        audio.export(wav_path, format="wav")
        print(f"Converted: {mp3_path} -> {wav_path}")
    except Exception as e:
        print(f"Error converting {mp3_path}: {e}")

def process_tsv_dataset(input_file, limit, output_file):
    # Read the TSV dataset; adjust encoding if needed
    df = pd.read_csv(input_file, sep='\t', encoding='iso-8859-9')
    # Limit the number of rows processed
    df = df.head(limit)
    
    # Use the directory of the input TSV as the base for output folder
    base_dir = os.path.dirname(os.path.abspath(input_file))
    wav_folder = os.path.join(base_dir, "wav_files")
    os.makedirs(wav_folder, exist_ok=True)
    
    new_paths = []
    for idx, row in df.iterrows():
        mp3_path = row['path']
        
        # First, ensure the path is absolute:
        mp3_path_abs = os.path.abspath(mp3_path)
        
        # If the file doesn't exist at the given absolute path, try the AUDIO_BASE_DIR
        if not os.path.exists(mp3_path_abs):
            mp3_path_abs = os.path.join(AUDIO_BASE_DIR, os.path.basename(mp3_path))
            if not os.path.exists(mp3_path_abs):
                print(f"File not found: {row['path']}")
                new_paths.append("")  # or continue to next file
                continue
        
        base_name = os.path.splitext(os.path.basename(mp3_path_abs))[0]
        wav_filename = base_name + ".wav"
        wav_path = os.path.join(wav_folder, wav_filename)
        
        convert_mp3_to_wav(mp3_path_abs, wav_path)
        new_paths.append(os.path.abspath(wav_path))
    
    # Update the 'path' column with the new WAV file paths
    df['path'] = new_paths
    df.to_csv(output_file, index=False, sep='\t', encoding='iso-8859-9')
    print(f"Saved processed dataset to: {output_file}")

# Example usage:
train_input = r"D:\SpeechBrain\tr\train.tsv"
train_output = r"D:\SpeechBrain\tr\train_converted.tsv"
process_tsv_dataset(train_input, 5000, train_output)

dev_input = r"D:\SpeechBrain\tr\dev.tsv"
dev_output = r"D:\SpeechBrain\tr\dev_converted.tsv"
process_tsv_dataset(dev_input, 1000, dev_output)

test_input = r"D:\SpeechBrain\tr\test.tsv"
test_output = r"D:\SpeechBrain\tr\test_converted.tsv"
process_tsv_dataset(test_input, 1000, test_output)
