from gtts import gTTS

def text_to_voice(text):

    tts = gTTS(text=text, lang="en")

    tts.save("response.mp3")

    return "Voice Generated"