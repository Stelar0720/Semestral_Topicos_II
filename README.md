# CobraTo — preparación académica

Jack García · 1GS241 · Universidad Tecnológica de Panamá · Profesor Regis Rivera · entrega: 16 de diciembre de 2026.

El nombre oficial del proyecto y de su carpeta local es CobraTo.

**Estado: descubrimiento y preparación. No existe aún una aplicación ejecutable.** El módulo vecino `../cobros` se consultó como referencia; no es una dependencia ni forma parte de este proyecto. Utilizar únicamente datos ficticios. La implementación, stack y alcance detallado requieren aprobación de Jack.

- [Descubrimiento y matriz](docs/discovery.md)
- [Resultado y alcance](specs/outcome.md) · [Arquitectura](specs/architecture.md) · [Reglas](specs/business-rules.md) · [Modelo](specs/data-model.md) · [API](specs/api.md) · [Aceptación y pruebas](specs/acceptance-criteria.md)
- [Backlog e issues propuestos](docs/backlog.md) · [Registro IA](docs/ai-log.md) · [Demostración y cumplimiento](docs/demo-script.md)

No hay instrucciones de instalación todavía: se definirán cuando se apruebe e implemente el prototipo. No copiar código empresarial, secretos ni datos reales.

## Git propuesto
Repositorio local independiente inicializado, sin commits ni remoto; Git creó inicialmente `master` sin commits. Se propone `main` estable, `develop` integración, `feature/COB-NNN-descripcion` y `fix/COB-NNN-descripcion`; aún no se han creado esas ramas. Por cada historia: issue propuesto, rama, revisión independiente y PR o revisión local equivalente antes de integrar. Los mensajes `docs(human): …`, `docs(agent-analyst): …`, `feat(agent-dev): …`, `test(agent-qa): …` o `review(agent-reviewer): …` describen contribuciones reales; no suplantan la identidad Git. No crear commits, ramas, issues ni remotos ficticios. La aprobación humana se registra solo cuando ocurra.

En el entorno de preparación, Git advirtió que la carpeta pertenece al usuario del sandbox. Se verificó el repositorio usando `git -c safe.directory='<ruta absoluta de CobraTo>' status` sin modificar la configuración global; la persona que lo use debe evaluar su propia configuración de confianza.
