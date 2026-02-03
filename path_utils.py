import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def asset(path):
    """
        Bu funskiya rasmlarni, videolarni load qilganda
        absolute pathni olib beradi chunki autostart qilganda
        Absolute path bo'lmasa autostartda xatolik bo'ladi.
    """
    return os.path.join(BASE_DIR, path)
