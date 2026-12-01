from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        self.G.clear()
        filiali = DAO.get_all_filiali()
        self._nodes = filiali

        self.G.add_nodes_from(filiali)

        bonifici = DAO.get_collegamenti()

        coppia_bonifici_filiali = {}
        for bonifico in bonifici:
            costo = bonifico.importo
            id_origine = bonifico.id_filiale_origine
            id_destinazione = bonifico.id_filiale_destinazione

            coppia = (min(id_origine, id_destinazione),max(id_origine,id_destinazione))

            if coppia not in coppia_bonifici_filiali:
                coppia_bonifici_filiali[coppia] = []
            coppia_bonifici_filiali[coppia].append(costo)

        valori_accettati = []
        for coppia, importi in coppia_bonifici_filiali.items():
            media = sum(importi) / len(importi)

            if media >= threshold:
                valori_accettati.append((coppia,media))

        id_map = {}
        for filiale in filiali:
            id_map[filiale.id] = filiale

        for coppia, media in valori_accettati:
            id1 = coppia[0]
            id2 = coppia[1]

            filiale1 = id_map[id1]
            filiale2 = id_map[id2]
            self.G.add_edge(filiale1, filiale2, weight=media)


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        return self.G.edges(data = True)