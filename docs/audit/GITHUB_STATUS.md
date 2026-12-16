# Estado de GitHub — 2026-12-13, consulta en vivo

- Repositorio [Stelar0720/Semestral_Topicos_II](https://github.com/Stelar0720/Semestral_Topicos_II): público; rama predeterminada `main`.
- [Project 5](https://github.com/users/Stelar0720/projects/5): privado, 16 elementos; 1 Done, 12 In Review y 3 Todo. Campos y prioridades consultados. Las 16 historias coinciden con el mapeo de `docs/github-evidence.md` (COB-014 excluido).
- Issues: 15 abiertos, **#15 cerrado**. La afirmación de fase 2.5 de que todos estaban abiertos ya no coincide con el estado actual; no se cambió estado alguno en esta auditoría.
- [PR #17](https://github.com/Stelar0720/Semestral_Topicos_II/pull/17): abierto, borrador, `develop` b732287 → `main`, sin fusión, revisiones GitHub ni checks. Revisión independiente previa en `docs/review.md` no es aprobación de GitHub.
- Cuatro ramas locales y remotas: main, develop, feature/COB-002-prototipo, fix/COB-013-etiquetas-contexto. `main` 0b8552e contiene documentación inicial y no contiene `app/`; `develop` b732287 sí contiene la aplicación.
- Actions: `gh run list` devolvió `[]`; API de workflows de la rama predeterminada reportó 0. El archivo `.github/workflows/tests.yml` existe en develop. Sin resultado de CI remota; no se investigó cambiando la configuración ni fusionando el PR.
- Labels inspeccionados en issues: categorías `feature`, `documentation`, `architecture`, `testing`, `review`, prioridades y responsables; la etiqueta indica rol, no identidad GitHub de agente.
- Commits: 8 en el historial observado; ver `GIT_HISTORY.txt`. No se modificaron ramas ni estados remotos durante la auditoría.
