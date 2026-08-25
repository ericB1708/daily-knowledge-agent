from gtts import gTTS
import re
import emoji


def clean_text_for_tts(text):

    text = emoji.replace_emoji(text, replace="")
    text = re.sub(r"[*_#`~]", "", text)
    text = re.sub(r"http\S+", "", text)
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text).strip()

    return text


def create_tts_audio_from_clean_text(cleanText, language):
    tts = gTTS(text=cleanText, lang=language, slow=False)
    audioFile = "output.ogg"
    tts.save(audioFile)
    return audioFile
