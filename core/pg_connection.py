import psycopg2
from psycopg2 import Error
from psycopg2.extras import RealDictCursor

from core.errors import PGConnectionException, PGQueryException


class Connection:
    def __init__(self, *args, **kwargs):
        try:
            self._conn = psycopg2.connect(
                dbname=kwargs.get('pg_dbname'),
                user=kwargs.get('pg_user'),
                password=kwargs.get('pg_password'),
                host=kwargs.get('pg_host'),
                port=kwargs.get('pg_port')
            )
        except Error as e:
            raise PGConnectionException(str(e))

    def execute(self, sql, *args):
        cursor = None
        try:
            cursor = self._conn.cursor(cursor_factory=RealDictCursor)
            cursor.execute(sql, *args)
            rows = cursor.fetchall()
            self._conn.commit()
            return rows
        except Error as e:
            self._conn.rollback()
            raise PGQueryException(str(e))
        finally:
            if cursor:
                cursor.close()

    def execute_single_value(self, sql, *args):
        cursor = None
        try:
            cursor = self._conn.cursor()
            cursor.execute(sql, *args)
            result = cursor.fetchone()[0]
            self._conn.commit()
            return result
        except Error as e:
            self._conn.rollback()
            raise PGQueryException(str(e))
        finally:
            if cursor:
                cursor.close()

    def execute_one_row(self, sql, *args):
        cursor = None
        try:
            cursor = self._conn.cursor(cursor_factory=RealDictCursor)
            cursor.execute(sql, *args)
            result = cursor.fetchone()
            self._conn.commit()
            return result
        except Error as e:
            self._conn.rollback()
            raise PGQueryException(str(e))
        finally:
            if cursor:
                cursor.close()

    def execute_void(self, sql, *args):
        cursor = None
        try:
            cursor = self._conn.cursor()
            cursor.execute(sql, *args)
            self._conn.commit()
        except Error as e:
            self._conn.rollback()
            raise PGQueryException(str(e))
        finally:
            if cursor:
                cursor.close()

    def close(self):
        if hasattr(self, '_conn') and self._conn:
            self._conn.close()
            del self._conn

    def __del__(self):
        self.close()