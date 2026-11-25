---
name: cierre
description: Cierra una sesión de trabajo del MBA — registra lo hecho en la bitácora semanal, actualiza estados de temas, casos y entregas en las fichas y el README, y hace commit y push a GitHub. Úsala cuando el usuario escriba /cierre o diga que terminó por hoy ("ya terminé", "cerremos", "guarda todo").
---

# /cierre — Cierre de sesión del MBA

Objetivo: que nada de lo trabajado en esta sesión se pierda y que la próxima sesión arranque con la base al día. Todo en español.

## Pasos

1. **Reunir qué cambió.** Ejecuta `git status --short` y `git diff --stat` en la raíz del repo, y repasa la conversación de esta sesión: qué se estudió, qué se creó (apuntes, clases, casos), qué se entregó, qué se decidió con el equipo G004, qué fechas o datos nuevos aparecieron.
   - Si no hay cambios en archivos **ni** nada relevante en la conversación, dilo y termina sin commit.

2. **Bitácora de la semana** (`07-bitacora/AAAA-Www.md`, semana ISO de hoy; si no existe, créala desde `06-plantillas/bitacora-semanal.md` con el plan de las `programacion-semanal.md`):
   - Añade en **Hecho** una línea `- AAAA-MM-DD: …` que resuma la sesión (concreta: "apuntes del tema 2 de Estratégica", no "estudié").
   - Marca `[x]` los pendientes de la bitácora que se cumplieron y añade los nuevos que surgieron.
   - Si hubo aprendizajes o reflexiones destacables, una línea en **Reflexiones**.

3. **Fichas de asignatura** (`01-asignaturas/<asig>/README.md`) afectadas:
   - Estado de temas (⬜ → 🟨 → ✅ → 🔁) y enlace al apunte en la columna "Apuntes".
   - Estado de casos y asistencia a clases; nota cuando llegue; recalcula **Puntos acumulados en continua**.

4. **README principal:**
   - "🔥 Próximas entregas": marca ✅ lo entregado, quita filas ya entregadas y vencidas, y añade las próximas desde `00-programa/calendario-academico.md` para que siempre haya al menos las ~6 siguientes. El aviso automático de inicio de sesión lee esta tabla: mantén el formato `| fecha | asignatura | actividad | pts | estado |`.
   - "🚨 Urgente": quita lo resuelto; añade lo que venza en ≤ 7 días y sea crítico.
   - "✅ Pendientes": marca o elimina lo terminado, añade lo nuevo.
   - "Última actualización": fecha de hoy y semana del cuatrimestre.

5. **Conceptos:** si en la sesión aparecieron frameworks o conceptos clave sin nota en `05-conceptos/`, créalas (o deja anotado en Pendientes que faltan) y actualiza `05-conceptos/README.md`.

6. **Commit y push:**
   - `git add -A`, revisa con `git status --short` que no entren vídeos, audios ni archivos personales sensibles (el `.gitignore` ya excluye vídeo/audio).
   - `git fetch` antes de hacer commit/push; si `origin/main` va por delante, integrarlo con merge commit.
   - Commit **convencional** en español (`docs(innovacion): …`, `feat: …`), primera línea ≤ 72 caracteres + viñetas, **sin Co-Authored-By ni atribución de IA**.
   - `git push` a `origin` (github.com/Yuberley/Master-Business-Administration, privado). El usuario ya autorizó el commit y push al invocar /cierre.

7. **Resumen final al usuario** (breve):
   - Qué quedó registrado.
   - Las entregas de los próximos 7 días.
   - 1–3 cosas sugeridas para la próxima sesión.

## Reglas
- No inventes avances: registra solo lo que pasó en la sesión o lo que el usuario confirme.
- No envíes nada al campus, ni correos o mensajes a los compañeros.
- Si el push falla (sin conexión, conflicto), deja el commit local y avisa.
