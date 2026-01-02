import os
import uuid
import threading
import pygame
from gtts import gTTS

pygame.mixer.init()

_recent = set()

def _speak(text, lang):
    filename = f"audio/{uuid.uuid4()}.mp3"

    try:
        tts = gTTS(text=text, lang=lang)
        tts.save(filename)

        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

    finally:
        if os.path.exists(filename):
            os.remove(filename)

def announce(text, lang="en", cooldown=5):
    if text in _recent:
        return

    _recent.add(text)

    threading.Thread(
        target=_speak,
        args=(text, lang),
        daemon=True
    ).start()

    threading.Timer(
        cooldown,
        lambda: _recent.remove(text)
    ).start()
