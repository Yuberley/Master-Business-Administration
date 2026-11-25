# CLAUDE.md — Base de conocimiento del MBA (UNIR)

Este repositorio es la **base de conocimiento única** del Máster Universitario en Dirección y Administración de Empresas (MBA) de UNIR, Plan 2025, edición octubre 2026 (código **PER 18403**). Aquí se concentra todo: apuntes, clases, casos/actividades, TFM, prácticas y programas complementarios. Todo el contenido se escribe en **español**.

## Estructura

```
README.md                       Panel principal: estado, próximas entregas, índice
00-programa/                    Info general: plan de estudios, calendario, evaluación, contactos, campus
01-asignaturas/NN-slug/         Una carpeta por asignatura (numeración = "Asig N" del plan oficial)
  README.md                     Ficha: profesores, evaluación, estado de temas y casos
  programacion-semanal.md       Programación oficial (copiada del campus)
  temas/tema-NN-slug.md         Apuntes por tema (plantilla: 06-plantillas/apunte-tema.md)
  clases/AAAA-MM-DD-claseNN.md  Notas de clases en directo (plantilla: clase.md)
  casos/caso-N/                 enunciado.md, trabajo/borradores, entrega final, feedback.md (plantilla: caso.md)
  recursos/                     PDFs, lecturas, material descargado del campus
02-tfm/                         Trabajo Fin de Máster (12 ECTS)
03-practicas/                   Prácticas Académicas Externas (6 ECTS)
04-programas-complementarios/   Fintech e Insurtech; Microcredencial Simulación Estratégica con IA
05-conceptos/                   Notas atómicas transversales (frameworks, modelos, fórmulas) — una por concepto
06-plantillas/                  Plantillas de apunte, clase, caso, concepto y bitácora
07-bitacora/                    Registro semanal (AAAA-Www.md): qué se estudió, pendientes, reflexiones
```

## Convenciones

- **Nombres de archivo:** minúsculas, sin tildes, separados por guiones (`tema-02-herramientas-analisis-estrategico.md`).
- **Fechas:** ISO `AAAA-MM-DD` en nombres de archivo y metadatos; en texto, formato legible (13 dic 2026).
- **Enlaces:** Markdown relativo estándar (`[PESTEL](../../05-conceptos/pestel.md)`), para que funcione en VS Code, GitHub y Obsidian.
- **Conceptos transversales:** cuando un framework aparece en un tema (p. ej. PESTEL, 5 fuerzas, DAFO, VAN/TIR, CAC/CLTV), crear o ampliar su nota en `05-conceptos/` y enlazarla desde el apunte. Registrar en la nota de concepto qué asignaturas lo usan. Actualizar `05-conceptos/README.md`.
- **Fuente:** indicar siempre de dónde viene la información (tema del manual, clase, lectura, campus) y la fecha de consulta si viene del campus.
- **Entregas:** al trabajar un caso, mantener `casos/caso-N/README.md` con enunciado, criterios, fecha límite, estado y nota/feedback cuando llegue.

## Al añadir información nueva

1. Ubicarla en la carpeta correcta según la estructura.
2. Actualizar la ficha (`README.md`) de la asignatura: estado de temas, casos, notas.
3. Si cambia una fecha o entrega, actualizar el **README principal** (sección "Próximas entregas") y `00-programa/calendario-academico.md`.
4. Extraer conceptos clave a `05-conceptos/` y enlazarlos.
5. Si es una sesión de estudio relevante, añadir una línea en la bitácora de la semana.

## Campus virtual UNIR

- URL: https://campusvirtual.postgrados.unir.net/my/ (Moodle; login vía crosscutting.unir.net). Ver `00-programa/campus-unir.md` para la organización del campus e IDs de cada asignatura.
- La sesión está iniciada en el **Chrome del usuario** (usar la extensión Claude in Chrome); el navegador integrado de la app no tiene la sesión.
- La "Programación semanal" de cada asignatura es una herramienta LTI que se lee abriendo directamente `https://campusvirtual.postgrados.unir.net/mod/lti/launch.php?id=<ID>` y mostrando las filas ocultas (todas las semanas están en el DOM).
- Nunca introducir credenciales, enviar entregas ni responder encuestas en el campus en nombre del usuario.

## Sistema de evaluación (resumen)

40 % evaluación continua (actividades; solo suman las aprobadas con > 5/10; las actividades suman 15 pts y se puede alcanzar un máx. de 10) + 60 % examen final presencial/online obligatorio (hay que sacar ≥ 5/10 en el examen para que sume la continua). Detalle en `00-programa/evaluacion.md`.
