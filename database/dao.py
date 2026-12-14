from database.DB_connect import DBConnect
from model.stazioni import Stazione
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def read_all_stations():
        conn = DBConnect.get_connection()
        curs = conn.cursor(dictionary = True)
        query = """SELECT * FROM stazione ORDER BY id DESC"""
        curs.execute(query)

        result = []
        for row in curs:
            stazione = Stazione(**row)
            result.append(stazione)

        curs.close()
        conn.close()
        return result


    @staticmethod
    def read_all_tratte(anno):
        conn = DBConnect.get_connection()
        curs = conn.cursor(dictionary = True)
        query = """SELECT *
                    FROM tratta
                    WHERE anno <= %s"""
        curs.execute(query, (anno,))

        result = []
        for row in curs:
            tratta = Tratta(**row)
            result.append(tratta)
        curs.close()
        conn.close()
        return result

