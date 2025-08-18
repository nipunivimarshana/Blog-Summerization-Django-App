# posts/summarizer.py
from transformers import pipeline

# We will load the model the first time it's needed, not when the file is imported.
SUMMARIZER_PIPELINE = None

def generate_summary(text: str) -> str:
    """
    Uses an AI model to generate a summary for the given text.
    Loads the model on the first run.
    """
    global SUMMARIZER_PIPELINE

    # This is the important part: only load the model if it hasn't been loaded yet.
    if SUMMARIZER_PIPELINE is None:
        print("Initializing AI summarizer pipeline for the first time...")
        SUMMARIZER_PIPELINE = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
        print("AI pipeline initialized.")

    if len(text) < 200:
        return "Content is too short to summarize."

    result = SUMMARIZER_PIPELINE(text[:1024], max_length=150, min_length=40, do_sample=False)
    return result[0]['summary_text']