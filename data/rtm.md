# Requirements Traceability Matrix (RTM)

## US_YASS_001 — Navigation accueil et catégories (Issue #1)

| User Story | Issue GitHub | Critère | Test ID | Script | Statut | Dernière exécution | Preuve / Note |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| US_YASS_001 | #1 | AC01 | TC_YASS_001_01 | `tests/test_us_yass_001_navigation.py::test_TC_YASS_001_home_loads_with_title` | FAILED | 2026-12-31 (Linux, headless) | `reports/report_us_yass_001.html` — `NameError: WebDriverWait is not defined` (`SCRIPT_ISSUE`) |
| US_YASS_001 | #1 | AC02 | TC_YASS_001_02 | `tests/test_us_yass_001_navigation.py::test_TC_YASS_001_02_category_links_visible_and_clickable` | PASSED | 2026-12-31 (Linux, headless) | `reports/report_us_yass_001.html` — Pytest OK |
| US_YASS_001 | #1 | AC03 | TC_YASS_001_03 | `tests/test_us_yass_001_navigation.py::test_TC_YASS_001_03_category_click_redirects_to_listing_with_items` | FAILED | 2026-12-31 (Linux, headless) | `reports/report_us_yass_001.html` — `TimeoutException` sur `self.MAIN` dans `HomePage.get_visible_catalog_items()` (`SCRIPT_ISSUE` / `DEFECT_CANDIDATE` à confirmer) |

## Incidents clos
- **ENV_ISSUE (2026-12-31, Linux / Chrome 159) :** `SessionNotCreatedException` liée au conflit `GLIBCXX` / modules Snap-GIO (`LD_LIBRARY_PATH`, `GIO_MODULE_DIR`). Résolu par isolation des variables d'environnement dans la fixture `driver` de `conftest.py`, sans modification de `requirements.txt` ni des assertions fonctionnelles.