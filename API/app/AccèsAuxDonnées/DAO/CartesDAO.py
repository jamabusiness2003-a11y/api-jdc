import mariadb
from contextlib import closing
from .DAOMariaDB import DAOMariaDB
from app.Métier.Modèle.Carte import Carte
from app.Métier.Exceptions.CartesExceptions import CarteInexistanteException, IdentifiantCarteExistantException

class CartesDAO(DAOMariaDB):
    def _lire(self, filtre='', paramètres=()):
        with self.connexion() as connexion, closing(connexion.cursor()) as curseur:
            curseur.execute('SELECT c.id,c.nom,c.code_identifiant,c.rareté,c.coût,c.puissance,c.mots_clefs,c.texte_effet '
                      'FROM Cartes c '
                      + filtre + ' ORDER BY c.id', paramètres)
            cartes = {}
            for id, nom, code_identifiant, rareté, coût, puissance, mots_clefs, texte_effet in curseur.fetchall():
                if id not in cartes:
                    cartes[id] = Carte(id, nom, code_identifiant, rareté, coût, puissance, mots_clefs, texte_effet)
            return list(cartes.values())


    def obtenir_cartes(self):
        return self._lire()

    def créer_carte(self, carte):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
            self._écrire_carte(curseur, 'INSERT INTO Cartes (id,nom,code_identifiant,rareté,coût,puissance,mots_clefs,texte_effet) VALUES (?,?,?,?,?,?,?,?)',
                                 (carte.id,carte.nom,carte.code_identifiant,carte.rareté,carte.coût,carte.puissance,carte.mots_clefs,carte.texte_effet))
        return carte


    def obtenir_carte_par_id(self, carte_id: int):
            return next(iter(self._lire('WHERE c.id=?', (carte_id,))), None)

    def remplacer_carte(self, carte):
        return self._mettre_à_jour_carte(carte)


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



    def supprimer_carte(self, carte_id: int):
        with self.transaction() as connexion, closing(connexion.cursor()) as curseur:
            curseur.execute('DELETE FROM Cartes WHERE id=?', (carte_id,))
            if curseur.rowcount == 0:
                raise ValueError('Carte absente du stockage lors de la suppression')
