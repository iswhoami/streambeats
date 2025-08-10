from flask import Flask


class Webserver(Flask):
    def __init__(self, import_name='webserver', *args, **kwargs):
        super().__init__(import_name=import_name, *args, **kwargs)


if __name__ == '__main__':
    webserver = Webserver()
    webserver.run()
