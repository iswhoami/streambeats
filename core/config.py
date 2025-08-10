import configparser

LOG_PATH = ''
UPLOAD_FOLDER = ''

ALLOWED_PICTURE_EXTENSIONS = ['png', 'jpg', 'jpeg', 'gif']
ALLOWED_AUDIO_EXTENSIONS = ['mp3']
CONF_PATH = 'C:\\Users\\iswhoami\\Documents\\PYTHON_PROJECTS\\streambeats\\conf\\config.conf'


class Configuration:
    _instance = None

    def __new__(cls, *args, **kwargs):
        """ Используем паттерн синглтон для класса конфигурации """
        if not isinstance(cls._instance, cls):
            cls._instance = object.__new__(cls, *args, **kwargs)
        return cls._instance

    def __init__(self):
        self.config = configparser.ConfigParser()
        self.config.read(CONF_PATH, encoding='utf-8')

    def pg_connection(self, *args, **kwargs):
        pg_dbname = self.config.get('database', 'pg_dbname')
        pg_user = self.config.get('database', 'pg_user')
        pg_password = self.config.get('database', 'pg_password')
        pg_host = self.config.get('database', 'pg_host')
        pg_port = self.config.get('database', 'pg_port')
        params = {
            'pg_dbname': pg_dbname,
            'pg_user': pg_user,
            'pg_password': pg_password,
            'pg_host': pg_host,
            'pg_port': pg_port
        }
        return params
