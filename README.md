# Model Transkript

DeepSpeech ile ses transkripsiyon deneyleri ve Mozilla Common Voice Türkçe veri setini işlemek için yardımcı scriptler.

## Dosyalar

| Dosya | Açıklama |
|-------|----------|
| `deneme.py` | DeepSpeech modeliyle WAV dosyası transkripsiyon denemesi |
| `mp3towav.py` | Common Voice MP3 dosyalarını 16kHz mono WAV formatına dönüştürme |
| `pathfix.py` | TSV veri seti dosyalarındaki ses dosyası yollarını güncelleme |
| `training_progress.py` | Eğitim sürecini tqdm ile görselleştirme |

## Gereksinimler

```bash
pip install deepspeech numpy pydub pandas tqdm
```

## Kullanım

1. `mp3towav.py` ile MP3 dosyalarını WAV'a dönüştür
2. `pathfix.py` ile TSV dosyalarındaki yolları güncelle
3. `deneme.py` ile model transkripsiyon testi yap
