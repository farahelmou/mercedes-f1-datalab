# 🏎️ Mercedes F1 DataLab

Plateforme d'analyse de données, de télémétrie et de modélisation prédictive dédiée aux performances de Formule 1 (Mercedes-AMG Petronas F1 Team).

---

## 📁 Architecture du projet

```text
mercedes-f1-datalab/
│
├── data/
│   ├── raw/           # Données brutes (télémétrie brute, extractions API)
│   ├── silver/        # Données nettoyées, standardisées et enrichies
│   └── gold/          # Agrégations métiers et datasets prêts pour le ML
│
├── notebooks/         # Notebooks Jupyter pour l'exploration et le prototypage
│
├── src/               # Code source modulaire du projet
│   ├── ingestion/     # Scripts de collecte (FastF1, APIs, scraping)
│   ├── processing/    # Nettoyage, transformations et calculs métriques
│   ├── storage/       # Gestion du stockage (DuckDB, Parquet, SQLite)
│   ├── ml/            # Modèles prédictifs (dégradation pneus, rythme course)
│   └── dashboard/     # Application interactive (Streamlit / Plotly)
│
├── tests/             # Tests unitaires et d'intégration (pytest)
├── config/            # Fichiers de configuration (paramètres, saisons, circuits)
├── requirements.txt   # Dépendances Python du projet
├── .gitignore         # Fichiers et dossiers exclus du suivi Git
└── README.md          # Documentation du projet
```

---

## 🚀 Installation & Démarrage

### 1. Cloner ou ouvrir le projet
```bash
cd "mercedes-f1-datalab"
```

### 2. Créer un environnement virtuel
```bash
python3 -m venv .venv
source .venv/bin/activate  # Sur macOS/Linux
# ou .venv\Scripts\activate sous Windows
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Lancer le dashboard
```bash
streamlit run src/dashboard/app.py
```

---

## 🧪 Exécution des tests
```bash
pytest tests/
```

