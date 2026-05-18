import pytest
from src.load import create_tables, load_ventes, load_mart
from src.transform import aggregate_by_month


@pytest.fixture(scope="module", autouse=True)
def setup_db(db, engine, df_clean):
    """Prepare la base : cree les tables et charge les donnees de test."""
    create_tables(db)
    load_ventes(df_clean, engine)
    load_mart(aggregate_by_month(df_clean), engine)


def query(db, sql):
    with db.cursor() as cur:
        cur.execute(sql)
        return cur.fetchone()[0]


class TestLoadVentes:

    def test_ventes_propres_count(self, db, df_clean):
        """La table doit contenir le meme nombre de lignes que le DataFrame."""
        n = query(db, "SELECT COUNT(*) FROM ventes_propres")
        assert n == len(df_clean)

    def test_ventes_pas_de_montant_negatif(self, db):
        """Aucun montant negatif dans la table."""
        n = query(db, "SELECT COUNT(*) FROM ventes_propres WHERE montant <= 0")
        assert n == 0

    def test_ventes_pas_email_vide(self, db):
        """Aucun email vide dans la table."""
        n = query(db, """
            SELECT COUNT(*) FROM ventes_propres
            WHERE client_email IS NULL OR client_email = ''
        """)
        assert n == 0

    def test_ventes_run_log_existe(self, db):
        """La table run_log doit exister."""
        n = query(db, "SELECT COUNT(*) FROM information_schema.tables WHERE table_name = 'run_log'")
        assert n == 1


class TestLoadMart:

    def test_ca_par_mois_count(self, db):
        """La table ca_par_mois doit contenir 2 mois."""
        n = query(db, "SELECT COUNT(*) FROM ca_par_mois")
        assert n == 2

    def test_ca_par_mois_ca_positif(self, db):
        """Tous les CA mensuels doivent etre positifs."""
        mini = query(db, "SELECT MIN(chiffre_affaires) FROM ca_par_mois")
        assert mini > 0

    def test_ca_par_mois_total(self, db):
        """Le CA total dans la DB doit etre 320.5 (fixture de test)."""
        total = query(db, "SELECT SUM(chiffre_affaires) FROM ca_par_mois")
        assert float(total) == pytest.approx(320.5, rel=1e-2)
