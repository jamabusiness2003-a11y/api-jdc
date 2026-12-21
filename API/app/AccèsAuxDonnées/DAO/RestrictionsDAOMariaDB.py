import mariadb
from contextlib import closing
from .DAOMariaDB import DAOMariaDB
from app.Métier.Modèle.Restriction import Restriction
from app.Métier.Modèle.Carte import Carte, Type, Rareté
from app.Métier.Exceptions.RestrictionsExceptions import (
    IdentifiantRestrictionExistantException,
    NomRestrictionExistantException
)

class RestrictionsDAOMariaDB(DAOMariaDB):
    def _lire(self, filtre='', paramètres=()):
        with self.connexion() as c, closing(c.cursor()) as q:
            q.execute(
                'SELECT r.id, r.nom, r.description, '
                'c.id, c.nom, c.type, c.code_identifiant, '
                'c.rarete, c.cout, c.puissance, '
                'c.mots_cles, c.texte_effet '
                'FROM Restrictions r '
                'LEFT JOIN Cartes c ON r.id=c.restriction_id '
                + filtre +
                ' ORDER BY r.id, c.id',
                paramètres
            )
            restrictions = {}
            for (id, nom, description, 
                carte_id, carte_nom, carte_type,
                code_identifiant, rarete, cout,
                puissance, mots_cles, texte_effet) in q.fetchall():
                if id not in restrictions:
                    restrictions[id] = Restriction(id, nom, description)
                if carte_id is not None:
                    restrictions[id].cartes.append(Carte(
                        id=carte_id,
                        nom=carte_nom,
                        type=Type(carte_type),
                        code_identifiant=code_identifiant,
                        rareté=Rareté(rarete),
                        coût=int(cout),
                        puissance=puissance or "",
                        mots_clefs=mots_cles or [],
                        texte_effet=texte_effet or ""
                    ))
            return list(restrictions.values())

    def obtenir_restrictions(self):
        return self._lire()

    def obtenir_restriction_par_id(self, restriction_id: int):
        return next(iter(self._lire('WHERE r.id=?', (restriction_id,))), None)

    def obtenir_restriction_par_nom(self, nom: str):
        return next(iter(self._lire('WHERE r.nom=?', (nom,))), None)

    @staticmethod
    def _écrire_restriction(q, sql, paramètres):
        try:
            q.execute(sql, paramètres)
        except mariadb.IntegrityError as e:
            if e.errno == 1062:
                if 'pk_restrictions' in str(e):
                    raise IdentifiantRestrictionExistantException(
                        "Une restriction avec cet identifiant existe déjà"
                    ) from e
                if 'uq_restrictions_nom' in str(e):
                    raise NomRestrictionExistantException(
                        "Une restriction avec ce nom existe déjà"
                    ) from e

            raise

    def ajouter_restriction(self, restriction: Restriction):
        with self.transaction() as c, closing(c.cursor()) as q:
            self._écrire_restriction(q, 'INSERT INTO Restrictions (id, nom, description) VALUES (?, ?, ?)',
                                     (restriction.id, restriction.nom, restriction.description))
            for carte in restriction.cartes:
                q.execute('INSERT INTO Cartes (id, nom, type, code_identifiant, ' \
                'rarete, cout, puissance, mots_cles, texte_effet, restriction_id) ' \
                'VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)', 
                (carte.id, carte.nom, carte.type, carte.code_identifiant, 
                 carte.rareté, carte.coût, carte.puissance, carte.mots_clefs, carte.texte_effet,
                 restriction.id))
        return restriction

    def remplacer_restriction(self, restriction: Restriction):
        with self.transaction() as c, closing(c.cursor()) as q:
            q.execute('SELECT id FROM Restrictions WHERE id=? FOR UPDATE', (restriction.id,))
            if q.fetchone() is None:
                raise ValueError("Restriction absente du stockage lors du remplacement")
            q.execute('SELECT id FROM Cartes WHERE restriction_id=?', (restriction.id,))
            if q.fetchall() or restriction.cartes:
                raise ValueError("Le remplacement direct exige une restriction vide")
            self._écrire_restriction(q, 'UPDATE Restrictions SET nom=?, description=? WHERE id=?',
                                     (restriction.nom, restriction.description, restriction.id))
        return restriction

    def modifier_restriction(self, restriction: Restriction):
        with self.transaction() as c, closing(c.cursor()) as q:
            q.execute('SELECT id FROM Restrictions WHERE id=? FOR UPDATE', (restriction.id,))
            if q.fetchone() is None:
                raise ValueError(
                    "Restriction absente du stockage lors de la modification"
                )
            self._écrire_restriction(q, 'UPDATE Restrictions SET nom=?, description=? WHERE id=?',
                    (restriction.nom, restriction.description, restriction.id))
            
        return restriction
            

    def supprimer_restriction(self, restriction_id: int):
        with self.transaction() as c, closing(c.cursor()) as q:
            q.execute('DELETE FROM Restrictions WHERE id=?', (restriction_id,))
            if q.rowcount == 0:
                raise ValueError("Restriction absente du stockage lors de la suppression")