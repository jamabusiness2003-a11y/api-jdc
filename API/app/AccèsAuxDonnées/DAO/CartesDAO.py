import mariadb
from contextlib import closing
from app.AccèsAuxDonnées.DonnéesMémoire import CartesDonnées
from app.Métier.Modèle.Carte import Carte
from app.Métier.Exceptions.CartesExceptions import CarteInexistanteException, IdentifiantCarteExistantException

class CartesDAO:
    def __init__(self, cartes: list[Carte] | None = None):
            self.cartes = cartes if cartes is not None else []

    def obtenir_cartes(self) -> list[Carte]:
            return self.cartes

    def créer_carte(self, carte: Carte) -> Carte:
            self.cartes.append(carte)
            return carte

    def obtenir_carte_par_id(self, carte_id: int) -> Carte | None:
            return next((c for c in self.cartes if c.id == carte_id), None)

    def remplacer_carte(self, carte: Carte) -> Carte:
        for index, courante in enumerate(self.cartes):
            if courante.id == carte.id:
                self.cartes[index] = carte
                return carte
        raise ValueError("Carte absente du stockage lors du remplacement")

    def modifier_carte(self, carte):
        return self._mettre_à_jour_carte(carte)

    def _mettre_à_jour_carte(self, carte):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
            curseur.execute('SELECT id FROM Cartes WHERE id=? FOR UPDATE', (carte.id,))
            if curseur.fetchone() is None:
                raise CarteInexistanteException("Carte inexistante")
            self._écrire_carte(curseur, 'UPDATE Cartes SET nom=?,code_identifiant=?,rareté=?,coût=?,puissance=?,mots_clefs=?,texte_effet=? WHERE id=?',
                                 (carte.nom,carte.code_identifiant,carte.rareté,carte.coût,carte.puissance,carte.mots_clefs,carte.texte_effet,carte.id))
        return carte

    @staticmethod
    def _écrire_carte(curseur, requête, paramètres):
        try:
            curseur.execute(requête, paramètres)
        except mariadb.IntegrityError as e:
            if e.errno == 1062:
                if "'PRIMARY'" in str(e):
                    raise IdentifiantCarteExistantException('Une station avec cet identifiant existe déjà') from e
            raise



    def supprimer_carte(self, carte_id: int) -> None:
            for index, carte in enumerate(self.cartes):
                if carte.id == carte_id:
                    self.cartes.pop(index)
                    return
                return ValueError("Carte absente du stockage lors de la suppression")