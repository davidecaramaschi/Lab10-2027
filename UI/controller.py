import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e,):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO

        importo = self._view.importo_medio_minimo.value

        try:
            importo = float(importo)
        except (ValueError, TypeError): # ricordati che type vale se esce None
            self._view.show_alert("Inserire un importo valido")
            return

        if importo < 0:
            self._view.show_alert("Inserire un importo valido")
            return

        self._model.costruisci_grafo(importo)
        self._view.lista_visualizzazione.controls.clear()

        numero_filiali = self._model.get_num_nodes()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero Filiali: {numero_filiali}"))

        numero_collegamenti = self._model.get_num_edges()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero Collegamenti: {numero_collegamenti}"))

        collegamenti = self._model.get_all_edges()

        for filiale1, filiale2, dati in collegamenti:
            peso = dati['weight']
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{filiale1} - {filiale2}: {peso} $"))

        self._view.update()





