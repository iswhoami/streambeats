LOG_PATH = ''
UPLOAD_FOLDER = ''

ALLOWED_PICTURE_EXTENSIONS = ['png', 'jpg', 'jpeg', 'gif']
ALLOWED_AUDIO_EXTENSIONS = ['mp3']


class Configuration:
    _instance = None

    def __new__(cls, *args, **kwargs):
        """ Используем паттерн синглтон для класса конфигурации """

        if not isinstance(cls._instance, cls):
            cls._instance = object.__new__(cls, *args, **kwargs)
        return cls._instance
