# Instructions globales QA — YASS Parfums (`https://yassparfums.com/`)

## Contexte & périmètre
- Projet : framework d'automatisation Selenium 4 + Pytest + Page Object Model (POM).
- Source de vérité des exigences : GitHub Issues (`AmadouDiallo4/yassparfums-selenium-agentic-qa`, `#1` à `#5`), reflétées en local dans `data/user_stories/` et `data/rtm.md` (SpiraService n'est plus utilisé).
- Périmètre pilote : `US_YASS_001` (Issue `#1`). Garder `US_YASS_005` (tunnel de commande) hors exécution automatisée sans environnement isolé.

## Architecture & conventions
- Configuration : `config/settings.py` (via `.env` : `BASE_URL`, `BROWSER`, `EXPLICIT_WAIT`).
- Fixtures : `conftest.py` (`driver` Chrome, `implicitly_wait(0)`, capture d'écran dans `reports/screenshots/` sur échec).
- Page Objects : `pages/` (sélecteurs et actions métier ; pas d'assertions Pytest dans les pages).
- Tests : `tests/` (marqueurs déclarés dans `pytest.ini` : `smoke`, `regression` ; traçabilité `US_YASS_xxx` / `ACxx` / `TC_YASS_xxx`).
- Attentes : privilégier `WebDriverWait` + `expected_conditions` plutôt que `time.sleep()`.

## Garde-fous stricts
- Ne jamais modifier ni affaiblir une assertion fonctionnelle pour faire passer un test en `PASS`.
- Ne jamais conclure à un défaut applicatif ou modifier un sélecteur sans preuve (DOM réel, logs, capture d'écran).
- Ne jamais exposer ni committer de secrets (`.env`, tokens, identifiants).
- Toute création ou modification de fichier/test reste soumise à revue humaine / Pull Request avant merge.