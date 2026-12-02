# Cómo está organizado el campus UNIR

> Para orientarse en el campus y para que Claude pueda volver a extraer información. Consultado 2026-11-24/25.

## Los dos portales (y cuál usar para qué)

| | **Mi espacio** — https://campusvirtual.unir.net/p/home | **Aulas (Moodle)** — https://campusvirtual.postgrados.unir.net/my/ |
|---|---|---|
| Qué es | Portal personal del estudiante (capa general de UNIR, todas las titulaciones) | Plataforma de las aulas de cada asignatura |
| Para qué usarlo | **Punto de partida diario**: agenda de hoy y próximos 5 días (clases con hora, entregas), **Tareas** (pendientes/vencidas de todas las aulas, incluidas las administrativas), correo, chats, calendario | **Estudiar y entregar**: programación semanal, temario, clases en directo y grabaciones, foros, actividades y entregas, documentación |
| Exclusivo de este portal | Mi mentor/a · Trámites y ayuda · Documentación de matrícula · Carné · Servicios al estudiante · tareas de matrícula (p. ej. "documentación pendiente") | Contenido académico completo |
| Enlace entre ambos | Botón "Acceder a mis aulas" → lleva al Moodle | — |

**Regla práctica:** abrir *Mi espacio* para ver qué toca hoy y qué vence; ir a las *Aulas* para hacerlo. Las fechas de entrega salen de las aulas, pero *Mi espacio › Tareas* también muestra entregas administrativas (prácticas, matrícula) que no aparecen en la programación semanal.

## Aulas (Moodle)

- **URL:** https://campusvirtual.postgrados.unir.net/my/ (Moodle con formato propio "proexperience").
- **Menú lateral:** Inicio · Tus titulaciones · Calendario · Exámenes · Biblioteca.
- **Menú superior:** Centro de ayuda · Servicios para estudiantes · Mentorías · Atención técnica · Asistente virtual · notificaciones · mensajes.

## Pestañas de cada asignatura

| Pestaña | Qué hay |
|---|---|
| Programación semanal | Calendario de temas, clases y actividades (LTI) — copiada en `programacion-semanal.md` de cada asignatura |
| Temario | Manual / material de estudio por tema (LTI) |
| Recursos audiovisuales | Vídeos complementarios (LTI) |
| Clases | Clases en directo y grabaciones (LTI, `pv.lti.unir.net/sesiones`). Cada sesión grabada tiene **Ver grabación** y **Descargas → Descargar grabación / transcripción / resumen / todo** ("Descargar todo" = zip con `.mp4` + `.vtt` transcripción + `.txt` resumen) |

> ⚠️ **Las "Clases" de todas las asignaturas comparten la misma dirección (`pv.lti.unir.net/sesiones`) y la herramienta solo recuerda la última asignatura abierta.** Si tienes la pestaña de Finanzas abierta y luego abres Entorno en otra, al volver a Finanzas (o recargarla) verás y descargarás las clases de **Entorno**. Comprobado el 2026-11-25. **Regla:** abrir las Clases de **una asignatura a la vez** y, antes de descargar, confirmar que el nombre de la sesión (`…-ESTRA`, `-INNO`, `-MKT…`, `-ENTORNO`, `-FINANZAS`, `-SEMFIN`) corresponde a la asignatura.
>
> ✅ **Asistencia en directo: solo cuenta la que el campus marca.** En *Clases*, cada sesión pasada muestra "Has asistido en directo" o "No has asistido en directo". Esa marca es la fuente de verdad para los 0,5 pts por clase, aunque se haya visto en directo por otra vía. Para que se registre, entrar a la sesión desde el botón **Unirse** de *Clases* con la sesión del campus iniciada (no con un enlace copiado en otro navegador). Criterio acordado el 2026-12-02.

> Códigos de sesión vistos: `ESTRA` (Estratégica), `INNO` (Innovación), `ENTORNO` (Entorno Económico Global), `FINANZAS` (clase de Finanzas), `SEMFIN` (seminario de Finanzas). Finanzas tiene clases **y** seminarios: el mismo día puede haber dos grabaciones.
| Foros | Foros de la asignatura |
| Actividades y test | Enunciados y entregas de los casos, tests |
| Documentación | Carpetas con documentos de la asignatura |

Bloque lateral: *Otros accesos* (Proyecto, Calificaciones, Revisiones y citas, Participantes) · *Tus profesores* · *Tu mentor/a*.

## IDs de cursos y herramientas

| Curso | course id | Programación semanal | Temario | Recursos AV | Clases |
|---|---|---|---|---|---|
| Dirección Estratégica | 8007 | 274630 | 274631 | 274632 | 274633 |
| Dirección de la Innovación | 8009 | 274725 | 274726 | 274727 | 274728 |
| Dirección de Marketing | 8008 | 274594 | 274595 | 274596 | 274597 |
| Entorno Económico Global | 8010 | 274564 | 274565 | 274566 | 274567 |
| Finanzas Corporativas | 8011 | 274667 | 274668 | 274669 | 274670 |
| Prácticas Académicas Externas | 8013 | — (Paso a paso) | — | 274761 | 274763 · Mis prácticas: 274762 |
| Trabajo Fin de Máster | 8012 | — (Bienvenida, Fases TFE) | — | — | 274708 · Gestión trabajo final: 274707 |
| Aula de Información General | 8086 | — | — | — | 224767 · Calendario académico: 224774 |
| Fintech e Insurtech | 8206 | 227579 | 227580 | 227581 | 227582 |
| Microcredencial IA | 8356 | — | Contenido: 233636 | — | Calificaciones: 233646 |

- Aula de una asignatura: `https://campusvirtual.postgrados.unir.net/course/view.php?id=<course id>`
- Herramienta LTI a pantalla completa (permite leer el texto): `https://campusvirtual.postgrados.unir.net/mod/lti/launch.php?id=<id>`
- Foros / actividades / documentación: `/course/format/proexperience/{forums,activities,folders}.php?id=<course id>`
