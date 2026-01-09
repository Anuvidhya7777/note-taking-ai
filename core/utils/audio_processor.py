import whisper
from transformers import pipeline

# Load models once globally (saves time)
whisper_model = whisper.load_model("tiny")
summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")


def process_audio(file_path):
    result = whisper_model.transcribe(file_path)
    transcript = result["text"]

    summary = summarizer(transcript, max_length=60, min_length=20, do_sample=False)[0]["summary_text"]

    return transcript, summary
