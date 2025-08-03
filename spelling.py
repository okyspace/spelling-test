import argparse
from gtts import gTTS
import time
import tempfile
import sys
from playsound3 import playsound

INTERVAL = 15  # seconds between words

def parse_args():
    parser = argparse.ArgumentParser(description="Spelling test with text-to-speech")
    parser.add_argument(
        "--language",
        type=str,
        default="english",
        help="Language code for TTS (e.g. 'english' for English, 'chinese' for Chinese). Default is 'english'.",
    )
    parser.add_argument(
        "--word-file",
        type=str,
        default="words.txt",
        help="Path to the text file containing words to spell (one per line). Default is 'words.txt'.",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=INTERVAL,
        help=f"Interval in seconds between words. Default is {INTERVAL} seconds.",
    )
    return parser.parse_args()

def read_words(file_path):
    """Read and return a list of words from a text file (one word per line)."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            words = [line.strip() for line in f if line.strip()]
        if not words:
            print(f"Warning: '{file_path}' is empty.")
        return words
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
        sys.exit(1)

def speak_word(word, lang):
    if lang == "english": 
        lang = "en"
    elif lang == "chinese":
        lang ="zh"

    tts = gTTS(text=word, lang=lang)
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=True) as fp:
        tts.save(fp.name)
        playsound(fp.name)

def main():
    args = parse_args()
    words = read_words(args.word_file)
    lang = args.language
    interval = args.interval

    start_msg = {
        "english": "Spelling test is starting now.",
        "chinese": "拼写测试开始。",
    }
    done_msg = {
        "english": "Spelling test is done, you have two minutes to check your answers.",
        "chinese": "拼写测试结束，你有三分钟时间检查答案。",
    }
    times_up_msg = {
        "english": "Time's up.",
        "chinese": "时间到。",
    }

    # Use messages depending on language if available; else fallback to English
    print(start_msg.get(lang, start_msg["english"]))
    speak_word(start_msg.get(lang, start_msg["english"]), lang)
    time.sleep(1)

    for word in words:
        print(f"Spell: {word}")
        speak_word(word, lang)
        time.sleep(interval)

    print(done_msg.get(lang, done_msg["english"]))
    speak_word(done_msg.get(lang, done_msg["english"]), lang)
    time.sleep(2 * 60)

    print(times_up_msg.get(lang, times_up_msg["english"]))
    speak_word(times_up_msg.get(lang, times_up_msg["english"]), lang)

if __name__ == "__main__":
    main()
