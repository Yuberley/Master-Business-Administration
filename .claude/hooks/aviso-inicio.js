#!/usr/bin/env node
// Hook SessionStart: al abrir una sesión en este repo, avisa de lo urgente.
// Lee README.md (secciones "🚨 Urgente", "🔥 Próximas entregas", "✅ Pendientes")
// y comprueba si existe la bitácora de la semana actual en 07-bitacora/.
// Salida: JSON con systemMessage (lo ve el usuario) y additionalContext (lo lee Claude).

const fs = require('fs');
const path = require('path');

const root = process.env.CLAUDE_PROJECT_DIR || process.cwd();
const DIAS_AVISO = 7;
const MESES = { ene: 0, feb: 1, mar: 2, abr: 3, may: 4, jun: 5, jul: 6, ago: 7, sep: 8, oct: 9, nov: 10, dic: 11 };

function leer(rel) {
  try { return fs.readFileSync(path.join(root, rel), 'utf8'); } catch { return ''; }
}

function seccion(md, titulo) {
  // Devuelve el texto bajo el encabezado "## ...titulo..." hasta el siguiente "## ".
  const lineas = md.split(/\r?\n/);
  const ini = lineas.findIndex(l => /^##\s/.test(l) && l.includes(titulo));
  if (ini < 0) return [];
  const out = [];
  for (let i = ini + 1; i < lineas.length && !/^##\s/.test(lineas[i]); i++) out.push(lineas[i]);
  return out;
}

function parseFecha(txt) {
  const m = txt.replace(/[*~]/g, '').match(/(\d{1,2})\s+([a-záéíóú]{3})[a-z]*\s+(\d{4})/i);
  if (!m) return null;
  const mes = MESES[m[2].toLowerCase()];
  if (mes === undefined) return null;
  return new Date(Number(m[3]), mes, Number(m[1]));
}

function semanaISO(d) {
  const t = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
  const dia = t.getUTCDay() || 7;
  t.setUTCDate(t.getUTCDate() + 4 - dia);
  const inicioAnio = new Date(Date.UTC(t.getUTCFullYear(), 0, 1));
  const sem = Math.ceil(((t - inicioAnio) / 86400000 + 1) / 7);
  return `${t.getUTCFullYear()}-W${String(sem).padStart(2, '0')}`;
}

const hoy = new Date();
hoy.setHours(0, 0, 0, 0);
const readme = leer('README.md');
if (!readme) process.exit(0);

// 1) Entregas pendientes (⬜) vencidas o que vencen en ≤ DIAS_AVISO días.
const entregas = [];
for (const l of seccion(readme, 'Próximas entregas')) {
  if (!l.startsWith('|') || /^\|\s*-/.test(l) || /Fecha/.test(l)) continue;
  const celdas = l.split('|').slice(1, -1).map(c => c.trim());
  if (celdas.length < 3) continue;
  const fecha = parseFecha(celdas[0]);
  const estado = celdas[celdas.length - 1];
  if (!fecha || estado.includes('✅')) continue;
  const dias = Math.round((fecha - hoy) / 86400000);
  if (dias > DIAS_AVISO) continue;
  const quien = celdas[1].replace(/\*/g, '');
  const que = celdas[2].replace(/\*/g, '').replace(/\s*\(.*\)\s*$/, '');
  const cuando = dias < 0 ? `VENCIDA hace ${-dias} d` : dias === 0 ? 'HOY' : dias === 1 ? 'mañana' : `en ${dias} días`;
  entregas.push({ dias, texto: `${celdas[0].replace(/\*/g, '')} (${cuando}) — ${quien}: ${que}` });
}
entregas.sort((a, b) => a.dias - b.dias);

// 2) Sección Urgente (viñetas).
const urgente = seccion(readme, 'Urgente').filter(l => /^\s*-\s/.test(l)).map(l => l.replace(/^\s*-\s*/, '').replace(/\*\*/g, ''));

// 3) Pendientes sin marcar.
const pendientes = seccion(readme, 'Pendientes').filter(l => /^\s*-\s*\[ \]/.test(l)).map(l => l.replace(/^\s*-\s*\[ \]\s*/, '').replace(/\*\*/g, '').replace(/\s*→.*$/, ''));

// 4) Bitácora de la semana.
const semana = semanaISO(hoy);
const hayBitacora = fs.existsSync(path.join(root, '07-bitacora', `${semana}.md`));

// Mensaje para el usuario (corto).
const lineasUsuario = [];
if (entregas.length) {
  lineasUsuario.push(`📅 Entregas en los próximos ${DIAS_AVISO} días:`);
  entregas.forEach(e => lineasUsuario.push(`  • ${e.texto}`));
}
if (pendientes.length) lineasUsuario.push(`✅ ${pendientes.length} pendientes abiertos en el README.`);
if (!hayBitacora) lineasUsuario.push(`📝 Aún no existe la bitácora de la semana ${semana}.`);

// Contexto para Claude (completo).
const ctx = [
  `[MBA — aviso automático de inicio de sesión, ${hoy.toISOString().slice(0, 10)}]`,
  entregas.length ? `Entregas pendientes que vencen en ≤${DIAS_AVISO} días o vencidas:\n${entregas.map(e => '- ' + e.texto).join('\n')}` : `Sin entregas pendientes en los próximos ${DIAS_AVISO} días según el README.`,
  urgente.length ? `Sección Urgente del README:\n${urgente.map(u => '- ' + u).join('\n')}` : '',
  pendientes.length ? `Pendientes abiertos:\n${pendientes.map(p => '- ' + p).join('\n')}` : '',
  hayBitacora ? `Bitácora de la semana: 07-bitacora/${semana}.md` : `No existe 07-bitacora/${semana}.md: créala desde 06-plantillas/bitacora-semanal.md con el plan de las programaciones semanales.`,
  'Menciona al usuario al principio de tu primera respuesta las entregas que vencen en ≤ 3 días o vencidas (sin repetir todo si ya lo vio en el aviso). Si ya pasó la fecha de alguna, pregunta si se entregó y actualiza su estado.',
].filter(Boolean).join('\n\n');

const salida = { hookSpecificOutput: { hookEventName: 'SessionStart', additionalContext: ctx } };
if (lineasUsuario.length) salida.systemMessage = lineasUsuario.join('\n');
process.stdout.write(JSON.stringify(salida));
