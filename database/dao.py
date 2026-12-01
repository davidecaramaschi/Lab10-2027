from database.DB_connect import DBConnect
from model.bonifico import Bonifico

from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_filiali():
        connessione = DBConnect.get_connection()

        if connessione is None:
            return []

        cursor = connessione.cursor(dictionary = True)
        query = """SELECT *
                   FROM filiale"""
        cursor.execute(query)

        result = []
        for row in cursor:
            oggetto = Filiale(row['id'],row['codice'],row['nome'],row['citta'],row['provincia'],
                              row['latitudine'],row['longitudine'])
            result.append(oggetto)

        cursor.close()
        connessione.close()
        return result

    @staticmethod
    def get_collegamenti():

        connessione = DBConnect.get_connection()

        if connessione is None:
            return []

        cursor = connessione.cursor(dictionary=True)
        query = """SELECT *
                   FROM bonifico"""
        cursor.execute(query)

        result = []
        for row in cursor:
            oggetto = Bonifico(row['id'],row['id_banca'],row['codice_operazione'],row['id_filiale_origine'],
                               row['id_filiale_destinazione'],row['data_disposizione'], row['commissione'],
                               row['data_accredito'],row['importo'])
            result.append(oggetto)

        cursor.close()
        connessione.close()
        return result

