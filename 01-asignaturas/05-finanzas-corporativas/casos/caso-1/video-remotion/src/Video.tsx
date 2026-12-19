import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import guionRaw from './guion.json';
import timing from './timing.json';
import {C, FUENTE} from './tema';

export const FPS = 30;
const GAP = 0.45; // pausa tras cada frase (s)
const INICIO = 0.4; // pausa al empezar la escena (s)
const FIN = 1.0; // pausa al terminar la escena (s)

// eslint-disable-next-line @typescript-eslint/no-explicit-any
const guion: any[] = guionRaw as any[];
const t = timing as number[][];

type Plan = {from: number; dur: number; beats: {from: number; dur: number}[]};
const planes: Plan[] = [];
let cursor = 0;
guion.forEach((_, i) => {
  const beats: {from: number; dur: number}[] = [];
  let local = Math.round(INICIO * FPS);
  t[i].forEach((d) => {
    const dur = Math.round((d + GAP) * FPS);
    beats.push({from: local, dur});
    local += dur;
  });
  const dur = local + Math.round(FIN * FPS);
  planes.push({from: cursor, dur, beats});
  cursor += dur;
});
export const totalFrames = cursor;
const ANIOS = ['2022', '2023', '2024'];

// ---------- utilidades ----------
const useAparece = (desde: number) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = spring({frame: f - desde, fps, config: {damping: 200}, durationInFrames: 18});
  return {opacity: p, transform: `translateY(${(1 - p) * 30}px)`};
};
const Aparece: React.FC<{desde: number; children: React.ReactNode; style?: React.CSSProperties}> = ({desde, children, style}) => {
  const a = useAparece(desde);
  const f = useCurrentFrame();
  if (f < desde) return null;
  return <div style={{...style, ...a}}>{children}</div>;
};

const Encabezado: React.FC<{seccion?: string; titulo: string}> = ({seccion, titulo}) => (
  <div style={{position: 'absolute', top: 60, left: 110, right: 110}}>
    {seccion ? <div style={{color: C.oro, fontSize: 30, fontWeight: 600, letterSpacing: 2, textTransform: 'uppercase'}}>{seccion}</div> : null}
    <div style={{color: C.texto, fontSize: 64, fontWeight: 700, marginTop: 6}}>{titulo}</div>
    <div style={{height: 5, width: 140, background: C.oro, borderRadius: 3, marginTop: 14}} />
  </div>
);

const Tarjeta: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <div style={{background: C.tarjeta, border: `2px solid ${C.borde}`, borderRadius: 22, padding: '26px 34px', ...style}}>{children}</div>
);

// ---------- escenas ----------
type P = {esc: any; inicio: number[]; paso: number};

const Titulo: React.FC<P> = ({esc, inicio}) => (
  <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', textAlign: 'center'}}>
    <Aparece desde={0}>
      <div style={{fontSize: 40, color: C.oro, fontWeight: 600, letterSpacing: 4}}>FINANZAS CORPORATIVAS · CASO 1</div>
      <div style={{fontSize: 130, color: C.texto, fontWeight: 800, marginTop: 10}}>{esc.titulo}</div>
    </Aparece>
    <Aparece desde={inicio[1] ?? 20}>
      <div style={{fontSize: 48, color: C.suave, marginTop: 20}}>{esc.subtitulo}</div>
      <div style={{fontSize: 30, color: C.suave, marginTop: 50}}>{esc.pie}</div>
    </Aparece>
  </AbsoluteFill>
);

const Puntos: React.FC<P> = ({esc, inicio}) => (
  <AbsoluteFill>
    <Encabezado titulo={esc.titulo} />
    <div style={{position: 'absolute', top: 260, left: 140, right: 140, display: 'flex', flexDirection: 'column', gap: 30}}>
      {esc.puntos.map((p: string, i: number) => (
        <Aparece key={i} desde={inicio[i]}>
          <Tarjeta style={{fontSize: 46, color: C.texto, display: 'flex', alignItems: 'center', gap: 28}}>
            <div style={{minWidth: 18, height: 18, borderRadius: 9, background: p.startsWith('✖') ? C.rojo : p.startsWith('✔') ? C.verde : C.oro}} />
            <div>{p}</div>
          </Tarjeta>
        </Aparece>
      ))}
    </div>
  </AbsoluteFill>
);

const Anexo: React.FC<P> = ({esc, inicio, paso}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const W = 1200; const H = (W * 4896) / 4212; const CH = 800; const CW = 1700;
  const calc = (foco: any) => {
    const h = (foco.y1 - foco.y0) * H;
    const s = Math.min(CH / h, CW / W);
    return {s, ty: -foco.y0 * H * s, tx: (CW - W * s) / 2};
  };
  const a = calc(esc.focos[Math.max(0, paso - 1)] ?? esc.focos[0]);
  const b = calc(esc.focos[paso]);
  const p = spring({frame: f - inicio[paso], fps, config: {damping: 200}, durationInFrames: 30});
  const s = interpolate(p, [0, 1], [a.s, b.s]);
  const ty = interpolate(p, [0, 1], [a.ty, b.ty]);
  const tx = interpolate(p, [0, 1], [a.tx, b.tx]);
  return (
    <AbsoluteFill>
      <Encabezado titulo={esc.titulo} />
      <div style={{position: 'absolute', top: 230, left: 110, width: CW, height: CH, overflow: 'hidden', borderRadius: 18, background: '#fff'}}>
        <Img src={staticFile('anexo1.png')} style={{position: 'absolute', width: W, left: 0, top: 0, transformOrigin: '0 0', transform: `translate(${tx}px, ${ty}px) scale(${s})`}} />
      </div>
      <div style={{position: 'absolute', bottom: 40, left: 110, right: 110, textAlign: 'center'}}>
        <span style={{background: C.oro, color: C.fondo, fontSize: 36, fontWeight: 700, padding: '10px 26px', borderRadius: 14}}>{esc.focos[paso].etiqueta}</span>
      </div>
    </AbsoluteFill>
  );
};

const Barras: React.FC<P> = ({esc, inicio, paso}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const max = Math.max(...esc.series.flatMap((s: any) => s.valores));
  const altoMax = 480;
  return (
    <AbsoluteFill>
      <Encabezado titulo={esc.titulo} />
      <div style={{position: 'absolute', top: 290, left: 200, right: 200, height: 620, display: 'flex', justifyContent: 'space-around', alignItems: 'flex-end'}}>
        {ANIOS.map((anio, k) => (
          <div key={anio} style={{display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
            <div style={{display: 'flex', gap: 24, alignItems: 'flex-end', height: altoMax + 60}}>
              {esc.series.map((s: any, i: number) => {
                const p = spring({frame: f - inicio[i] - k * 6, fps, config: {damping: 200}, durationInFrames: 25});
                const h = f < inicio[i] ? 0 : (s.valores[k] / max) * altoMax * p;
                return (
                  <div key={i} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'flex-end'}}>
                    {f >= inicio[i] ? <div style={{color: C.texto, fontSize: 30, fontWeight: 700, opacity: p, marginBottom: 8}}>{s.valores[k].toLocaleString('de-DE')}</div> : null}
                    <div style={{width: 120, height: h, background: s.color, borderRadius: '10px 10px 0 0', outline: paso >= 2 && k === 2 ? `4px solid ${C.texto}` : 'none'}} />
                  </div>
                );
              })}
            </div>
            <div style={{color: C.suave, fontSize: 38, marginTop: 14, fontWeight: 600}}>{anio}</div>
          </div>
        ))}
      </div>
      <div style={{position: 'absolute', top: 215, left: 700, right: 110, display: 'flex', flexDirection: 'row', gap: 40, justifyContent: 'flex-end'}}>
        {esc.series.map((s: any, i: number) => (
          <Aparece key={i} desde={inicio[i]}>
            <div style={{display: 'flex', alignItems: 'center', gap: 14, fontSize: 28, color: C.texto}}>
              <div style={{width: 26, height: 26, background: s.color, borderRadius: 6}} />
              {s.nombre}
            </div>
          </Aparece>
        ))}
      </div>
      <Aparece desde={inicio[2]} style={{position: 'absolute', bottom: 40, left: 0, right: 0, textAlign: 'center'}}>
        <span style={{background: C.rojo, color: '#fff', fontSize: 40, fontWeight: 700, padding: '12px 30px', borderRadius: 14}}>{esc.nota}</span>
      </Aparece>
    </AbsoluteFill>
  );
};

const MiniSerie: React.FC<{serie: any; desde: number}> = ({serie, desde}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const max = Math.max(...serie.valores);
  return (
    <div style={{display: 'flex', gap: 40, alignItems: 'flex-end', height: 190, justifyContent: 'center'}}>
      {serie.valores.map((v: number, k: number) => {
        const p = spring({frame: f - desde - k * 8, fps, config: {damping: 200}, durationInFrames: 20});
        return (
          <div key={k} style={{display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
            <div style={{color: k === 2 ? C.oro : C.texto, fontSize: 30, fontWeight: 700, opacity: p}}>{serie.texto[k]}</div>
            <div style={{width: 90, height: (v / max) * 120 * p, background: k === 2 ? C.oro : C.azul, borderRadius: '8px 8px 0 0', marginTop: 6}} />
            <div style={{color: C.suave, fontSize: 24, marginTop: 6}}>{ANIOS[k]}</div>
          </div>
        );
      })}
    </div>
  );
};

const Formula: React.FC<P> = ({esc, inicio}) => (
  <AbsoluteFill>
    <Encabezado seccion={esc.seccion} titulo={esc.titulo} />
    <div style={{position: 'absolute', top: 265, left: 110, width: 760, display: 'flex', flexDirection: 'column', gap: 26}}>
      <Aparece desde={inicio[0]}>
        <Tarjeta style={{borderColor: C.oro}}>
          <div style={{color: C.oro, fontSize: 24, fontWeight: 700, letterSpacing: 2}}>LA PREGUNTA</div>
          <div style={{color: C.texto, fontSize: 40, fontWeight: 600, marginTop: 8}}>{esc.pregunta}</div>
        </Tarjeta>
      </Aparece>
      <Aparece desde={inicio[1]}>
        <Tarjeta>
          <div style={{color: C.suave, fontSize: 24, fontWeight: 700, letterSpacing: 2}}>LOS DATOS · ANEXO 1, COLUMNA 2024</div>
          {esc.filas.map((r: any, i: number) => (
            <div key={i} style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', marginTop: 14, gap: 20}}>
              <div style={{fontSize: 30, color: C.texto}}>
                <span style={{color: C.suave, fontSize: 22}}>{r.tabla} › </span>{r.nombre}
              </div>
              <div style={{fontSize: 34, color: C.oro, fontWeight: 700, fontVariantNumeric: 'tabular-nums'}}>{r.valor}</div>
            </div>
          ))}
        </Tarjeta>
      </Aparece>
    </div>
    <div style={{position: 'absolute', top: 265, left: 920, right: 110, display: 'flex', flexDirection: 'column', gap: 26}}>
      <Aparece desde={inicio[2]}>
        <Tarjeta>
          <div style={{color: C.suave, fontSize: 24, fontWeight: 700, letterSpacing: 2}}>LA FÓRMULA</div>
          <div style={{color: C.texto, fontSize: 36, marginTop: 8}}>{esc.nombreFormula ?? esc.titulo.split(' (')[0]} = {esc.formula}</div>
        </Tarjeta>
      </Aparece>
      <Aparece desde={inicio[3]}>
        <Tarjeta>
          <div style={{color: C.suave, fontSize: 24, fontWeight: 700, letterSpacing: 2}}>CON LOS NÚMEROS</div>
          <div style={{color: C.texto, fontSize: 46, marginTop: 8, fontVariantNumeric: 'tabular-nums'}}>
            {esc.sustitucion} = <span style={{color: C.oro, fontWeight: 800}}>{esc.resultado}</span>
          </div>
        </Tarjeta>
      </Aparece>
      <Aparece desde={inicio[4]}>
        <Tarjeta style={{paddingTop: 14, paddingBottom: 14}}>
          <MiniSerie serie={esc.serie} desde={inicio[4]} />
        </Tarjeta>
      </Aparece>
    </div>
    <Aparece desde={inicio[5]} style={{position: 'absolute', bottom: 46, left: 110, right: 110}}>
      <div style={{background: C.oro, color: C.fondo, fontSize: 40, fontWeight: 700, padding: '20px 34px', borderRadius: 18, textAlign: 'center'}}>{esc.significado}</div>
    </Aparece>
  </AbsoluteFill>
);

const Tabla: React.FC<{filas: any[]; inicio: number[]; desdeFila: (i: number) => number; conFormula?: boolean; destacar?: number}> = ({filas, desdeFila, conFormula, destacar}) => (
  <div style={{background: C.tarjeta, border: `2px solid ${C.borde}`, borderRadius: 22, overflow: 'hidden'}}>
    <div style={{display: 'flex', background: C.borde, color: C.suave, fontSize: 28, fontWeight: 700, padding: '16px 30px'}}>
      <div style={{flex: conFormula ? 2.2 : 3}}>Indicador</div>
      {ANIOS.map((a) => <div key={a} style={{flex: 1, textAlign: 'right'}}>{a}</div>)}
    </div>
    {filas.map((r, i) => (
      <Aparece key={i} desde={desdeFila(i)}>
        <div style={{display: 'flex', alignItems: 'center', padding: '20px 30px', borderTop: `1px solid ${C.borde}`, background: destacar === i || r.destacar ? 'rgba(239,107,98,0.18)' : 'transparent'}}>
          <div style={{flex: conFormula ? 2.2 : 3}}>
            <div style={{fontSize: 36, color: C.texto, fontWeight: 600}}>{r.nombre}</div>
            {conFormula ? <div style={{fontSize: 24, color: C.suave}}>{r.formula}</div> : null}
          </div>
          {r.texto.map((v: string, k: number) => (
            <div key={k} style={{flex: 1, textAlign: 'right', fontSize: 40, fontWeight: 700, color: k === 2 ? C.oro : C.texto, fontVariantNumeric: 'tabular-nums'}}>{v}</div>
          ))}
        </div>
      </Aparece>
    ))}
  </div>
);

const Dupont: React.FC<P> = ({esc, inicio}) => (
  <AbsoluteFill>
    <Encabezado seccion="4. Rentabilidad" titulo={esc.titulo} />
    <Aparece desde={inicio[0]} style={{position: 'absolute', top: 250, left: 110, right: 110}}>
      <div style={{fontSize: 40, color: C.oro, fontWeight: 700, textAlign: 'center', marginBottom: 26}}>ROE = Margen neto × Rotación del activo × Apalancamiento</div>
    </Aparece>
    <div style={{position: 'absolute', top: 340, left: 110, right: 110}}>
      <Tabla filas={esc.filas} inicio={inicio} desdeFila={(i) => inicio[i + 1]} conFormula />
    </div>
  </AbsoluteFill>
);

const Ciclo: React.FC<P> = ({esc, inicio}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const px = 9; // píxeles por día
  const x0 = 260;
  const barra = (desde: number, left: number, dias: number, color: string, top: number, texto: string) => {
    const p = spring({frame: f - desde, fps, config: {damping: 200}, durationInFrames: 30});
    if (f < desde) return null;
    return (
      <div style={{position: 'absolute', top, left: x0 + left * px, width: dias * px * p, height: 90, background: color, borderRadius: 14, display: 'flex', alignItems: 'center', justifyContent: 'center', overflow: 'hidden'}}>
        <span style={{color: C.fondo, fontSize: 32, fontWeight: 800, whiteSpace: 'nowrap', opacity: p}}>{texto}</span>
      </div>
    );
  };
  return (
    <AbsoluteFill>
      <Encabezado titulo={esc.titulo} />
      <Aparece desde={inicio[0]} style={{position: 'absolute', top: 280, left: x0, fontSize: 30, color: C.suave}}>
        Día 0: compra la leche
      </Aparece>
      {barra(inicio[1], 0, 58, C.azul, 340, 'Inventario: 58 días en bodega')}
      {barra(inicio[2], 58, 62, C.oro, 340, 'Cobro: 62 días a crédito')}
      {barra(inicio[3], 0, 48, C.verde, 470, 'Pago al proveedor: 48 días')}
      <Aparece desde={inicio[3]} style={{position: 'absolute', top: 480, left: x0 + 48 * px + 30, fontSize: 30, color: C.verde, width: 900}}>
        ← durante estos días el proveedor pone el dinero
      </Aparece>
      <Aparece desde={inicio[4]} style={{position: 'absolute', top: 600, left: x0 + 48 * px, width: (120 - 48) * px}}>
        <div style={{height: 90, border: `4px dashed ${C.rojo}`, borderRadius: 14, display: 'flex', alignItems: 'center', justifyContent: 'center', color: C.rojo, fontSize: 32, fontWeight: 800}}>72 días con el dinero fuera de la caja</div>
      </Aparece>
      <Aparece desde={inicio[4]} style={{position: 'absolute', bottom: 60, left: 110, right: 110}}>
        <div style={{background: C.oro, color: C.fondo, fontSize: 42, fontWeight: 700, padding: '20px 34px', borderRadius: 18, textAlign: 'center'}}>
          Ciclo de caja = días de inventario + días de cobro − días de pago
        </div>
      </Aparece>
    </AbsoluteFill>
  );
};

const Dias: React.FC<P> = ({esc, inicio}) => (
  <AbsoluteFill>
    <Encabezado seccion="Ciclo de caja" titulo={esc.titulo} />
    <div style={{position: 'absolute', top: 260, left: 110, right: 110, display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 30}}>
      {esc.tarjetas.map((c: any, i: number) => (
        <Aparece key={i} desde={inicio[i]}>
          <Tarjeta style={{height: 330, borderColor: i === 3 ? C.oro : C.borde}}>
            <div style={{color: i === 3 ? C.oro : C.texto, fontSize: 40, fontWeight: 700}}>{c.nombre}</div>
            <div style={{color: C.suave, fontSize: 28, marginTop: 14}}>{c.formula}</div>
            <div style={{color: C.texto, fontSize: 38, marginTop: 24, fontVariantNumeric: 'tabular-nums'}}>{c.sustitucion}</div>
            <div style={{color: C.oro, fontSize: 64, fontWeight: 800, marginTop: 14}}>{c.resultado}</div>
          </Tarjeta>
        </Aparece>
      ))}
    </div>
  </AbsoluteFill>
);

const Evolucion: React.FC<P> = ({esc, inicio, paso}) => (
  <AbsoluteFill>
    <Encabezado seccion="Ciclo de caja" titulo={esc.titulo} />
    <div style={{position: 'absolute', top: 260, left: 110, right: 110}}>
      <Tabla filas={esc.filas.map((r: any) => ({...r, destacar: r.destacar && paso >= 1}))} inicio={inicio} desdeFila={() => inicio[0]} />
    </div>
    <Aparece desde={inicio[2]} style={{position: 'absolute', bottom: 60, left: 110, right: 110}}>
      <div style={{background: C.oro, color: C.fondo, fontSize: 38, fontWeight: 700, padding: '20px 34px', borderRadius: 18, textAlign: 'center'}}>{esc.nota}</div>
    </Aparece>
  </AbsoluteFill>
);

const Simulador: React.FC<P> = ({esc, inicio, paso}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const idx = esc.pasoPorBeat[paso];
  const prev = esc.pasoPorBeat[Math.max(0, paso - 1)];
  const p = spring({frame: f - inicio[paso], fps, config: {damping: 200}, durationInFrames: 30});
  const nombres = ['Liquidez', 'Crecimiento', 'Riesgo'];
  const colores = [C.azul, C.verde, C.rojo];
  return (
    <AbsoluteFill>
      <Encabezado titulo={esc.titulo} />
      <div style={{position: 'absolute', top: 250, left: 110, width: 1000, display: 'flex', flexDirection: 'column', gap: 12}}>
        {esc.decisiones.map((d: string, i: number) => {
          const activa = i < idx;
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 18, fontSize: 30, color: activa ? C.texto : '#53708f', background: activa ? C.tarjeta : 'transparent', border: `2px solid ${i === idx - 1 ? C.oro : activa ? C.borde : 'transparent'}`, borderRadius: 14, padding: '10px 18px'}}>
              <div style={{width: 46, height: 46, borderRadius: 23, background: activa ? C.oro : '#24405f', color: C.fondo, fontWeight: 800, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{i + 1}</div>
              {d}
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', top: 290, left: 1200, right: 110, display: 'flex', flexDirection: 'column', gap: 50}}>
        {nombres.map((n, k) => {
          const v = interpolate(p, [0, 1], [esc.estados[prev][k], esc.estados[idx][k]]);
          return (
            <div key={n}>
              <div style={{display: 'flex', justifyContent: 'space-between', color: C.texto, fontSize: 40, fontWeight: 700}}>
                <span>{n}</span><span>{Math.round(v)}</span>
              </div>
              <div style={{height: 34, background: '#24405f', borderRadius: 17, marginTop: 10}}>
                <div style={{height: 34, width: `${v}%`, background: colores[k], borderRadius: 17}} />
              </div>
            </div>
          );
        })}
        <Aparece desde={inicio[7]}>
          <Tarjeta style={{fontSize: 34, color: C.texto, textAlign: 'center'}}>
            Margen EBIT <b style={{color: C.oro}}>8,7 %</b> · ROI <b style={{color: C.oro}}>16,7 %</b>
          </Tarjeta>
        </Aparece>
      </div>
    </AbsoluteFill>
  );
};

const MAPA: Record<string, React.FC<P>> = {titulo: Titulo, puntos: Puntos, anexo: Anexo, barras: Barras, formula: Formula, dupont: Dupont, ciclo: Ciclo, dias: Dias, evolucion: Evolucion, simulador: Simulador};

const Escena: React.FC<{i: number}> = ({i}) => {
  const f = useCurrentFrame();
  const plan = planes[i];
  const inicio = plan.beats.map((b) => b.from);
  let paso = 0;
  inicio.forEach((s, k) => { if (f >= s) paso = k; });
  const Comp = MAPA[guion[i].tipo];
  const fade = interpolate(f, [0, 10, plan.dur - 10, plan.dur], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{opacity: fade}}>
      <Comp esc={guion[i]} inicio={inicio} paso={paso} />
      {plan.beats.map((b, k) => (
        <Sequence key={k} from={b.from} durationInFrames={b.dur}>
          <Audio src={staticFile(`audio/s${String(i).padStart(2, '0')}_b${String(k).padStart(2, '0')}.mp3`)} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

const Progreso: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <div style={{position: 'absolute', bottom: 0, left: 0, right: 0, height: 8, background: '#13243a'}}>
      <div style={{height: 8, width: `${(f / totalFrames) * 100}%`, background: C.oro}} />
    </div>
  );
};

export const Video: React.FC = () => (
  <AbsoluteFill style={{background: `radial-gradient(circle at 20% 0%, #17304f 0%, ${C.fondo} 60%)`, fontFamily: FUENTE}}>
    {planes.map((p, i) => (
      <Sequence key={i} from={p.from} durationInFrames={p.dur}>
        <Escena i={i} />
      </Sequence>
    ))}
    <Progreso />
  </AbsoluteFill>
);
