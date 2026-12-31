# Requirements Traceability Matrix (RTM)

## US_YASS_001 — Navigation accueil et catégories (Issue #1)

| User Story | Issue GitHub | Critère | Test ID | Script | Statut | Dernière exécution | Preuve / Note |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| US_YASS_001 | #1 | AC01 | TC_YASS_001_01 | `tests/test_us_yass_001_navigation.py::test_TC_YASS_001_home_loads_with_title` | PASSED | 2026-12-31 (Linux, headless) | `reports/report_linux_check.html` — Incident `ENV_ISSUE` (GLIBCXX / Snap-GIO) résolu dans `conftest.py` |
| US_YASS_001 | #1 | AC02 | TC_YASS_001_02 | `tests/test_us_yass_001_navigation.py` | À développer | — | — |
| US_YASS_001 | #1 | AC03 | TC_YASS_001_03 | `tests/test_us_yass_001_navigation.py` | À développer | — | — |

## Incidents clos
- **ENV_ISSUE (2026-12-31, Linux / Chrome 159) :** `SessionNotCreatedException` liée au conflit `GLIBCXX` / modules Snap-GIO (`LD_LIBRARY_PATH`, `GIO_MODULE_DIR`). Résolu par isolation des variables d'environnement dans la fixture `driver` de `conftest.py`, sans modification de `requirements.txt` ni des assertions fonctionnelles.