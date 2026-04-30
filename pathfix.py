import os
import pandas as pd

def update_tsv_paths(input_file, output_file):
    # Read the TSV file (adjust encoding if needed)
    df = pd.read_csv(input_file, sep='\t', encoding='iso-8859-9')
    
    # Get the directory where the TSV file is located
    base_dir = os.path.dirname(os.path.abspath(input_file))
    # Assume that the converted WAV files are in a subdirectory called "wav_files"
    wav_folder = os.path.join(base_dir, "wav_files")
    
    # Update the "path" column: replace the extension with .wav and point to wav_folder
    df['path'] = df['path'].apply(lambda p: os.path.join(wav_folder, os.path.splitext(os.path.basename(p))[0] + ".wav"))
    
    # Save the updated dataframe as a TSV file
    df.to_csv(output_file, sep='\t', index=False, encoding='iso-8859-9')
    print(f"Updated TSV saved to: {output_file}")

# Update your TSV files:
if __name__ == '__main__':
    update_tsv_paths(r"D:\SpeechBrain\tr\train.tsv", r"D:\SpeechBrain\tr\train_updated.tsv")
    update_tsv_paths(r"D:\SpeechBrain\tr\dev.tsv",   r"D:\SpeechBrain\tr\dev_updated.tsv")
    update_tsv_paths(r"D:\SpeechBrain\tr\test.tsv",  r"D:\SpeechBrain\tr\test_updated.tsv")
