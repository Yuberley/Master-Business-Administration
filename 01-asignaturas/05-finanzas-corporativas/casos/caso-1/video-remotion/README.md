# Video explicativo del Caso 1 (Remotion)

Video de unos 22 minutos que explica el caso Quesos Sierra Alba desde cero: cómo leer el Anexo 1, cada indicador (pregunta, fila, fórmula, cuenta, resultado y significado), ciclo de caja, NOF, DuPont, medidas, expansión y las 10 decisiones del simulador.

- Guion y datos: `src/guion.json` (una entrada por escena, una frase por paso).
- Voz: `python -E voz.py` genera `public/audio/*.mp3` con edge-tts (voz es-CO-GonzaloNeural, +22 %) y `src/timing.json`. Los mp3 no van a git.
- Vista previa: `npm run studio`.
- Render: `npx remotion render CasoSierraAlba out/caso-sierra-alba-explicado.mp4 --browser-executable="C:/Program Files/Google/Chrome/Application/chrome.exe"` (Remotion no puede descargar su navegador en este equipo).
