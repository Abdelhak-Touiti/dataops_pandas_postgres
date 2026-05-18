# Pipeline ETL DataOps

![CI](https://github.com/YOUR_USERNAME/YOUR_REPO/actions/workflows/ci.yml/badge.svg)

> Extract → Transform (pandas) → Load (PostgreSQL)

---

## Stack

| Outil | Role |
|---|---|
| pandas | Transformations (clean, aggregate) |
| PostgreSQL | Data Warehouse (stockage uniquement) |
| Docker | Environnement reproductible |
| pytest | Tests unitaires + integration |
| GitHub Actions | CI automatique |

---

## Structure

```
src/
  extract.py      # E : lit le CSV -> DataFrame brut
  transform.py    # T : clean() + aggregate_by_month()
  load.py         # L : ecrit dans PostgreSQL
  run.py          # Orchestrateur E->T->L
data/
  ventes.csv      # Fichier source
tests/
  conftest.py     # Fixtures partagees
  test_transforms.py  # Tests pandas (sans DB)
  test_load.py        # Tests integration PostgreSQL
```

---

## Lancer localement

```bash
# 1. Demarrer PostgreSQL
docker-compose up -d

# 2. Installer les dependances
pip install -r requirements.txt

# 3. Lancer le pipeline
python src/run.py

# 4. Lancer les tests
pytest -v tests/

# 5. Avec couverture
pytest --cov=src --cov-report=term-missing tests/
```

---

## Valeurs attendues

- Lignes valides apres clean() : **8** (2 invalides supprimees)
- CA total : **1 290,40 EUR**
- Mois distincts : **3** (janvier, fevrier, mars)

---

Dr. Abdelhak Touiti — DataOps ETL Jour 2


## Notes

conftest présente des problèmes

