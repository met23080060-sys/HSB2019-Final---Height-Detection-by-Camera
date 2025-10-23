import pyttsx3
import pygame
import sys, os

def resource_path(relative_path):
    """Lấy đường dẫn thực cho cả khi chạy .py và khi đóng gói .exe"""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

# --- Khởi tạo giọng nói ---
engine = pyttsx3.init()
engine.setProperty('rate', 150)

def speak(text):
    """Đọc văn bản bằng giọng nói"""
    engine.say(text)
    engine.runAndWait()

# --- Âm thanh nền ---
def play_sound(file_path):
    """Phát âm thanh khởi động hoặc báo hiệu"""
    pygame.mixer.init()
    pygame.mixer.music.load(resource_path("sound.mp3"))
    pygame.mixer.music.play()
