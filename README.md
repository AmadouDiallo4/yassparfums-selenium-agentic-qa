# YASS Parfums — Selenium Agentic QA

Framework d'automatisation QA pour `https://yassparfums.com/` basé sur **Selenium 4 + Pytest + Page Object Model (POM)**.

## Objectif

Ce dépôt sert à :
- analyser les User Stories issues de GitHub,
- concevoir des cas de test traçables,
- implémenter et exécuter des tests UI,
- reporter les résultats dans une matrice RTM locale et dans les Issues GitHub.

## Agents disponibles (9)

Les agents sont définis dans [`.github/agents/`](.github/agents/) :

1. [`requirements-analyzer.agent.md`](.github/agents/requirements-analyzer.agent.md) — analyse des exigences et AC
2. [`test-designer.agent.md`](.github/agents/test-designer.agent.md) — conception détaillée des cas de test
3. [`test-developer.agent.md`](.github/agents/test-developer.agent.md) — implémentation des tests/POM
4. [`test-executor.agent.md`](.github/agents/test-executor.agent.md) — exécution des campagnes Pytest
5. [`test-analyzer.agent.md`](.github/agents/test-analyzer.agent.md) — classification des échecs (script/app/env)
6. [`test-reporter.agent.md`](.github/agents/test-reporter.agent.md) — mise à jour RTM + brouillons de commentaires Issue
7. [`readme-maintainer.agent.md`](.github/agents/readme-maintainer.agent.md) — maintenance de la documentation projet
8. [`pr-manager.agent.md`](.github/agents/pr-manager.agent.md) — coordination et qualité des PR
9. [`article-writer.agent.md`](.github/agents/article-writer.agent.md) — rédaction de contenus/synthèses

## Statut actuel des Issues GitHub (#1 à #5)

_Source : états et labels récupérés sur `AmadouDiallo4/yassparfums-selenium-agentic-qa` (31/12/2026)._ 

| Issue | User Story | État GitHub | Statut planning | Labels QA | Priorité |
|---|---|---|---|---|---|
| [#1](https://github.com/AmadouDiallo4/yassparfums-selenium-agentic-qa/issues/1) | US_YASS_001 — Navigation accueil et catégories | Open | In progress | `qa: failed` | `priority: high` |
| [#2](https://github.com/AmadouDiallo4/yassparfums-selenium-agentic-qa/issues/2) | US_YASS_002 — Recherche et filtrage du catalogue | Open | Todo | `qa: in-progress` | `priority: medium` |
| [#3](https://github.com/AmadouDiallo4/yassparfums-selenium-agentic-qa/issues/3) | US_YASS_003 — Consultation de la fiche produit | Open | In progress | `qa: in-progress` | `priority: high` |
| [#4](https://github.com/AmadouDiallo4/yassparfums-selenium-agentic-qa/issues/4) | US_YASS_004 — Gestion du panier | Open | In progress | `qa: in-progress` | `priority: high` |
| [#5](https://github.com/AmadouDiallo4/yassparfums-selenium-agentic-qa/issues/5) | US_YASS_005 — Tunnel de commande & validations | Open | In progress | `qa: in-progress` | `priority: critical` |

### Focus exécution actuel (Issue #1)

Dernier bilan communiqué : **2 passed / 1 failed** (AC03 en échec), avec preuve HTML dans `reports/`.

## Configuration MCP GitHub

Le projet est configuré pour utiliser le serveur MCP GitHub via [`.vscode/mcp.json`](.vscode/mcp.json) :

```json
{
  "servers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
```

Cette configuration permet aux agents de :
- lire/mettre à jour les Issues,
- gérer les labels,
- ajouter des commentaires de suivi QA,
- synchroniser la traçabilité locale et GitHub.

## Structure utile du dépôt

- [`pages/`](pages/) — Page Objects Selenium
- [`tests/`](tests/) — tests Pytest
- [`data/rtm.md`](data/rtm.md) — matrice de traçabilité des exigences
- [`data/user_stories/`](data/user_stories/) — miroir local des US/Issues
- [`reports/`](reports/) — rapports d'exécution HTML

## Notes QA importantes

- Attentes explicites prioritaires (`WebDriverWait` + `expected_conditions`), pas de `time.sleep`.
- Ne jamais transformer un `FAILED/ERROR` en `PASSED` sans preuve d'exécution réelle.
- Ne pas inclure les pop-ups/bannières volatiles dans les assertions rigides.
- `US_YASS_005` (checkout) reste un périmètre sensible à valider en environnement isolé.
