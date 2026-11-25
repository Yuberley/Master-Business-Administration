#!/usr/bin/env node
// Convierte una transcripción .vtt de las clases UNIR en Markdown legible:
// une las líneas consecutivas del mismo hablante en párrafos y marca el minuto
// de inicio de cada párrafo [hh:mm:ss] para poder saltar al vídeo.
//
// Uso: node scripts/limpiar-vtt.js <entrada.vtt> <salida.md> "<Título>"

const fs = require('fs');

const [, , entrada, salida, titulo = 'Transcripción'] = process.argv;
if (!entrada || !salida) {
  console.error('Uso: node scripts/limpiar-vtt.js <entrada.vtt> <salida.md> "<Título>"');
  process.exit(1);
}

const texto = fs.readFileSync(entrada, 'utf8').replace(/\r/g, '');
const bloques = texto.split(/\n\n+/);
const cues = [];
for (const b of bloques) {
  const lineas = b.split('\n').filter(Boolean);
  const iT = lineas.findIndex(l => l.includes('-->'));
  if (iT < 0) continue;
  const inicio = lineas[iT].split('-->')[0].trim().replace(/\.\d+$/, '');
  const cuerpo = lineas.slice(iT + 1).join(' ').trim();
  if (!cuerpo) continue;
  const m = cuerpo.match(/^([^:]{2,60}):\s*(.*)$/);
  cues.push({ inicio, hablante: m ? m[1].trim() : '', texto: (m ? m[2] : cuerpo).trim() });
}

const aSeg = t => t.split(':').reduce((acc, x) => acc * 60 + Number(x), 0);
const MAX_PARRAFO_SEG = 90;
const parrafos = [];
for (const c of cues) {
  const ult = parrafos[parrafos.length - 1];
  if (ult && ult.hablante === c.hablante && aSeg(c.inicio) - aSeg(ult.inicio) < MAX_PARRAFO_SEG) {
    ult.texto += ' ' + c.texto;
  } else {
    parrafos.push({ ...c });
  }
}

const hablantes = [...new Set(cues.map(c => c.hablante).filter(Boolean))];
const out = [
  `# ${titulo}`,
  '',
  `> Transcripción automática generada por UNIR (convertida desde .vtt). Puede contener errores de reconocimiento de voz.`,
  `> Hablantes: ${hablantes.join(', ') || '—'}`,
  '',
  ...parrafos.map(p => `**[${p.inicio}]${p.hablante ? ' ' + p.hablante : ''}:** ${p.texto}\n`),
].join('\n');

fs.writeFileSync(salida, out, 'utf8');
console.log(`${salida}: ${parrafos.length} párrafos, ${hablantes.length} hablantes`);
