class PGConnectionException(Exception):
    """ Ошибка подключения к БД Postgres """
    pass


class PGQueryException(Exception):
    """ Ошибка исполнения запроса БД Postgres """
    pass