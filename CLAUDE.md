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

## Protocolo de sesión (seguirlo siempre que se trabaje en este repo)

**Automatizaciones del repo** (`.claude/`):
- **Hook `SessionStart`** (`.claude/hooks/aviso-inicio.js`, registrado en `.claude/settings.json`): al abrir cualquier sesión en esta carpeta lee el README y avisa de las entregas pendientes (⬜) que vencen en ≤ 7 días, la sección Urgente, los pendientes abiertos y si falta la bitácora de la semana. Depende del formato de la tabla "🔥 Próximas entregas" (`| 13 dic 2026 | asignatura | actividad | pts | ⬜/✅ |`): no cambiarlo.
- **Comando `/cierre`** (`.claude/skills/cierre/SKILL.md`): bitácora, estados, README, conceptos, commit y push. Úsalo también cuando el usuario diga que terminó por hoy.

**Al empezar una sesión** relacionada con el MBA:
1. Leer la sección "🚨 Urgente", "🔥 Próximas entregas" y "✅ Pendientes" del `README.md`, y la bitácora de la semana actual en `07-bitacora/`.
2. Si hay una entrega que vence en ≤ 7 días y no está marcada como hecha, avisar al usuario al principio.
3. Si la bitácora de la semana actual no existe, crearla desde `06-plantillas/bitacora-semanal.md` con el plan sacado de las `programacion-semanal.md`.

**Durante la sesión:** todo material nuevo (apuntes, clases, enunciados, entregas, feedback, PDFs) se archiva según "Al añadir información nueva".

**Al cerrar una sesión con cambios** (lo hace `/cierre`):
1. Añadir una línea en la sección "Hecho" de la bitácora de la semana (fecha + qué se hizo).
2. Actualizar estados (temas ✅, casos entregados, puntos de continua) en la ficha de la asignatura y en el `README.md`; mover lo terminado fuera de "Pendientes".
3. `git fetch`, commit convencional en español **sin Co-Authored-By ni atribución de IA**, y `git push` (remoto: `origin` → github.com/Yuberley/Master-Business-Administration, privado).

## Ingesta de clases grabadas

El campus ofrece, por cada sesión grabada (pestaña *Clases*): grabación, **transcripción** y **resumen** descargables. Flujo:
1. El usuario descarga la transcripción y el resumen (o "Descargar todo": zip con `.mp4`, `.vtt` y `.txt`) y los deja en `01-asignaturas/<asig>/clases/` (o en `recursos/` si es pesado). **Abrir las Clases de una sola asignatura a la vez**: todas comparten `pv.lti.unir.net/sesiones` y la herramienta muestra la última asignatura abierta en cualquier pestaña. Verificar por el sufijo del nombre de la sesión (`-ESTRA`, `-INNO`, `-ENTORNO`, `-FINANZAS`, `-SEMFIN`…).
2. Claude copia `.vtt` y `.txt` a `clases/transcripciones/AAAA-MM-DD-claseNN{.vtt,-resumen-unir.txt}` y genera la versión legible con `node scripts/limpiar-vtt.js <vtt> <md> "<título>"`. La fecha y hora reales de cada sesión salen del campus (pestaña Clases; las horas se muestran en hora de Colombia).
3. Claude crea `clases/AAAA-MM-DD-claseNN.md` con la plantilla `clase.md`, sintetizando la transcripción (no copiarla entera), enlazando conceptos en `05-conceptos/` y marcando lo que el profesor enfatice como posible examen o pista de caso.
4. Los vídeos (`*.mp4`) no se suben a git (están en `.gitignore`); si alguna sesión no trae transcripción, transcribir localmente con faster-whisper (GPU RTX 3050 8 GB).
5. Si la clase muestra diapositivas que el profesor no publica (tablas, ejercicios con números), extraerlas con `python scripts/extraer-diapositivas.py <mp4> <carpeta> --hoja` (requiere `pip install opencv-python-headless`; tarda unos 7 min por hora y media de vídeo). Revisar la hoja de contactos, guardar solo las útiles recortadas en `clases/capturas/AAAA-MM-DD-claseNN/` y enlazarlas desde la nota de la clase. No capturar caras.

## Campus virtual UNIR

- **Mi espacio** (https://campusvirtual.unir.net/p/home): agenda, tareas (incluidas las administrativas), trámites, mentor. **Aulas** (https://campusvirtual.postgrados.unir.net/my/, Moodle; login vía crosscutting.unir.net): contenido y entregas. Detalle en `00-programa/campus-unir.md`.
- Las entregas próximas de todas las aulas se obtienen con la API AJAX de Moodle `core_calendar_get_action_events_by_timesort` (desde una pestaña del Moodle, usando `M.cfg.sesskey`). Ver `00-programa/campus-unir.md` para la organización del campus e IDs de cada asignatura.
- La sesión está iniciada en el **Chrome del usuario** (usar la extensión Claude in Chrome); el navegador integrado de la app no tiene la sesión.
- La "Programación semanal" de cada asignatura es una herramienta LTI que se lee abriendo directamente `https://campusvirtual.postgrados.unir.net/mod/lti/launch.php?id=<ID>` y mostrando las filas ocultas (todas las semanas están en el DOM).
- Nunca introducir credenciales, enviar entregas ni responder encuestas en el campus en nombre del usuario.

## Equipo de trabajo

Los casos se hacen en equipo: **G004** (Mario Antonio Monzón Frías, Derly Xiomara Díaz Correa, Vanessa Tafur Restrepo y el usuario). Detalle, representantes y acuerdos en `00-programa/equipo-g004.md`. Al registrar un caso, anotar el reparto de tareas del equipo. Nunca escribir ni enviar mensajes a los compañeros en nombre del usuario sin su confirmación explícita.

## Sistema de evaluación (resumen)

40 % evaluación continua (actividades; solo suman las aprobadas con > 5/10; las actividades suman 15 pts y se puede alcanzar un máx. de 10) + 60 % examen final presencial/online obligatorio (hay que sacar ≥ 5/10 en el examen para que sume la continua). Detalle en `00-programa/evaluacion.md`.
