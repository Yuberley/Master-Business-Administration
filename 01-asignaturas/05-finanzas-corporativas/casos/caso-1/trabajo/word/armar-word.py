# Arma G004_Actividad1.docx desde el documento de trabajo del equipo (exportado de Google Docs).
# Uso: python -E armar-word.py doc-equipo.docx
# Quita las instrucciones de reparto y deja: portada, índice, resumen ejecutivo,
# informe (1.1 a 1.6), Anexo 1. Bibliografía. Calibri 11, interlineado 1,5.
import sys, re, pathlib, copy
import docx
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph

AQUI = pathlib.Path(__file__).parent
TABLAS = AQUI.parent / 'tablas'
src = docx.Document(sys.argv[1] if len(sys.argv) > 1 else AQUI / 'doc-equipo.docx')
NS_BLIP = '{http://schemas.openxmlformats.org/drawingml/2006/main}blip'

# ---------- leer el documento del equipo ----------
from docx.table import Table
# elementos del cuerpo en orden: párrafos y tablas
items = []
for el in src.element.body.iterchildren():
    if el.tag == qn('w:p'): items.append(Paragraph(el, src))
    elif el.tag == qn('w:tbl'): items.append(Table(el, src))
es_p = lambda x: isinstance(x, Paragraph)
txt = lambda x: x.text.strip() if es_p(x) else ''
tiene_img = lambda x: es_p(x) and bool(x._p.findall('.//' + NS_BLIP))
def idx(pred, desde=0):
    for i in range(desde, len(items)):
        if pred(items[i]): return i
    return None
def entre(ini, fin):
    return [x for x in items[ini + 1:fin] if (not es_p(x)) or txt(x) or tiene_img(x)]
cab = lambda n: (lambda x: re.match(rf'^1\.{n}\.? ', txt(x)) is not None and len(txt(x)) < 90)
i_res = idx(lambda x: txt(x).lower().startswith('resumen ejecutivo'))
marcas = [idx(cab(n)) for n in range(1, 7)]
i_ref = idx(lambda x: txt(x).lower() in ('referencias', 'bibliografía'))
lim = marcas + [i_ref]
secciones = {'res': entre(i_res, marcas[0]), 'ref': entre(i_ref, len(items))}
for n in range(1, 7):
    secciones[f'1.{n}'] = entre(lim[n - 1], lim[n])

# correcciones de texto (se aplican run a run)
FIX = [('s. f.-b', 's. f.-c'), ('s. f.-a', 's. f.-b'),
       ('(Anexo 1 del caso, en miles de euros)', '(Universidad Internacional de La Rioja [UNIR], s. f.-a, Anexo 1; cifras en miles de euros)'),
       ('Según las hipótesis del Anexo 3 del caso,', 'Según las hipótesis del Anexo 3 del caso (UNIR, s. f.-a),'),
       ('que coincide con la caja acumulada', 'que explica buena parte de la caja acumulada'),
       ('sólo', 'solo'), ('Tabla 3. Descomposición DuPont', 'Tabla 4. Descomposición DuPont del ROE, 2022-2024'),
       ('La Tabla 5 resume', 'La Tabla 6 resume'), ('Tabla 5. Comparativa', 'Tabla 6. Comparativa'),
       ('Nota 1.', 'Nota.')]
PFIX = [('refleja una estrategia que prioriza el crecimiento y mantiene un riesgo controlado', 'refleja una estrategia que logra crecimiento con un riesgo controlado'),
        ('antes de asumir mayores compromisos de expansión.', 'antes de asumir mayores compromisos de expansión. Por ello, se recomienda entrar en Estados Unidos de forma gradual, mediante una alianza con un distribuidor local (Opción B).'),
        ('Los resultados finales del simulador: 95 puntos en crecimiento, 80 en liquidez y 10 en riesgo reflejan', 'Los resultados finales del simulador (95 puntos en crecimiento, 80 en liquidez y 10 en riesgo) reflejan')]
def corregir(t):
    for a, b in FIX: t = t.replace(a, b)
    return t

# ---------- documento nuevo ----------
d = docx.Document()
sec = d.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21)
for m in ('top_margin', 'bottom_margin', 'left_margin', 'right_margin'): setattr(sec, m, Cm(2.5))

def fuente(estilo, tam, negrita=False, cursiva=False):
    estilo.font.name = 'Calibri'; estilo.font.size = Pt(tam)
    estilo.font.bold = negrita; estilo.font.italic = cursiva
    estilo.font.color.rgb = RGBColor(0, 0, 0)
    rpr = estilo.element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'): rf.set(qn(a), 'Calibri')
    for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme'):
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]

normal = d.styles['Normal']; fuente(normal, 11)
pf = normal.paragraph_format; pf.line_spacing = 1.5; pf.space_after = Pt(6); pf.space_before = Pt(0)
for n, tam in (('Heading 1', 14), ('Heading 2', 12), ('Title', 20)):
    s = d.styles[n]; fuente(s, tam, negrita=True)
    s.paragraph_format.space_before = Pt(12); s.paragraph_format.space_after = Pt(6)
    s.paragraph_format.line_spacing = 1.5; s.paragraph_format.keep_with_next = True
for n in ('List Bullet', 'TOC Heading'):
    fuente(d.styles[n], 11)

def campo(par, instr, marcador=''):
    r = par.add_run(); f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), 'begin'); r._r.append(f)
    r = par.add_run(); t = OxmlElement('w:instrText'); t.set(qn('xml:space'), 'preserve'); t.text = instr; r._r.append(t)
    r = par.add_run(); f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), 'separate'); r._r.append(f)
    par.add_run(marcador)
    r = par.add_run(); f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), 'end'); r._r.append(f)

def salto(): d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

def resaltar(run):
    h = OxmlElement('w:highlight'); h.set(qn('w:val'), 'yellow'); run._r.get_or_add_rPr().append(h)

# ---------- portada ----------
for _ in range(2): d.add_paragraph()
def centrado(texto, tam=11, negrita=False, cursiva=False, pendiente=False):
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(texto); r.font.size = Pt(tam); r.bold = negrita; r.italic = cursiva
    if pendiente: resaltar(r)
    return p
centrado('Universidad Internacional de La Rioja (UNIR)', 12)
centrado('Máster Universitario en Dirección y Administración de Empresas (MBA)', 12)
centrado('Finanzas Corporativas', 12)
d.add_paragraph()
centrado('Actividad 1. Caso práctico grupal', 20, negrita=True)
centrado('Quesos Sierra Alba: informe de análisis financiero al Comité de Dirección', 14, cursiva=True)
for _ in range(2): d.add_paragraph()
centrado('Equipo G004-B', 12, negrita=True)
centrado('Lote: PER 18403 200L J OCT26', 12)
d.add_paragraph()
centrado('Integrantes', 12, negrita=True)
for nombre in ('Derly Xiomara Díaz Correa', 'Yeferson Yuberley Guerrero Castro', 'Mario Antonio Monzón Frías', 'Vanessa Tafur Restrepo'):
    centrado(nombre, 12)
d.add_paragraph()
centrado('20 de diciembre de 2026', 12)

# ---------- índice (nueva sección: numeración desde aquí) ----------
salto()
h = d.add_paragraph(); rh = h.add_run('Índice de contenidos'); rh.bold = True; rh.font.size = Pt(14)
p = d.add_paragraph(); campo(p, 'TOC \\o "1-2" \\h \\z \\u', 'Clic derecho › Actualizar campo para generar el índice.')

# ---------- copiar párrafos del equipo ----------
IMGS = iter([1, 2, 3, 4, 6])   # imágenes del documento del equipo -> tablas regeneradas
def imagen(n):
    pn = d.add_paragraph(); pn.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pn.paragraph_format.keep_with_next = True; pn.paragraph_format.line_spacing = 1.0
    pn.add_run().add_picture(str(TABLAS / f'tabla-{n}.png'), width=Cm(16))
def titulo_tabla(num, titulo):
    pn = d.add_paragraph(); pn.paragraph_format.keep_with_next = True; pn.paragraph_format.space_before = Pt(6)
    pn.add_run(f'Tabla {num}. ').bold = True; pn.add_run(titulo).italic = True
def nota(texto):
    pn = d.add_paragraph(); pn.paragraph_format.line_spacing = 1.0; pn.paragraph_format.space_after = Pt(10)
    r = pn.add_run('Nota. '); r.italic = True; r.font.size = Pt(10)
    pn.add_run(texto).font.size = Pt(10)
def copiar(x):
    if not es_p(x):   # la tabla de medidas (1.4) pasa a imagen con su título y nota
        titulo_tabla(5, 'Medidas de mejora propuestas y efecto esperado')
        imagen(5); nota('Elaboración propia a partir de los apartados 1.1 a 1.3.')
        return
    if tiene_img(x):
        imagen(next(IMGS)); return
    t = txt(x)
    m = re.match(r'^Tabla (\d+)\.\s*(.*)$', corregir(t))
    if m: titulo_tabla(int(m.group(1)), m.group(2)); return
    lista = (x._p.pPr is not None and x._p.pPr.numPr is not None) or t.startswith('·')
    pn = d.add_paragraph(style='List Bullet' if lista else None)
    es_titulo_tabla = re.match(r'^Tabla \d+\.', t)
    es_nota = t.startswith('Nota') or t.startswith('Fuente:')
    pn.alignment = WD_ALIGN_PARAGRAPH.LEFT if (es_titulo_tabla or es_nota) else WD_ALIGN_PARAGRAPH.JUSTIFY
    if es_titulo_tabla: pn.paragraph_format.keep_with_next = True; pn.paragraph_format.space_before = Pt(6)
    if es_nota:
        pn.paragraph_format.line_spacing = 1.0; pn.paragraph_format.space_after = Pt(10)
    tp = t
    for o, n_ in PFIX: tp = tp.replace(o, n_)
    tp = re.sub(r'cercano a 1\)\s+\(UNIR, (s\. f\.-[ab])\)', r'cercano a 1; UNIR, \1)', tp)
    if tp != t:   # corrección a nivel de párrafo (párrafos sin negritas)
        pn.add_run(re.sub(r'^[·\s]+', '', corregir(tp)) if lista else corregir(tp)); return
    primero = True
    for r in x.runs:
        tr = r.text
        if not tr: continue
        if primero and lista: tr = re.sub(r'^[·\s]+', '', tr)
        if not tr.strip() and primero: continue
        primero = False
        tr = corregir(tr)
        if not tr: continue
        rn = pn.add_run(tr); rn.bold = r.bold; rn.italic = r.italic
        if es_nota: rn.font.size = Pt(10)

def apartado(titulo, clave, quien=None):
    d.add_paragraph(titulo, style='Heading 2')
    pars_sec = secciones.get(clave)
    if pars_sec:
        for p in pars_sec: copiar(p)
    else:
        r = d.add_paragraph().add_run(f'[Pendiente: texto de {quien}]'); resaltar(r)

salto()
d.add_paragraph('Resumen ejecutivo', style='Heading 1')
for p in secciones['res']: copiar(p)

salto()
d.add_paragraph('Informe de análisis financiero', style='Heading 1')
apartado('1.1. Análisis de la situación financiera', '1.1')
apartado('1.2. Ciclo de caja y necesidades operativas de fondos (NOF)', '1.2')
apartado('1.3. Rentabilidad financiera (ROE)', '1.3', 'Derly')
apartado('1.4. Medidas de mejora', '1.4', 'Derly')
apartado('1.5. Expansión internacional', '1.5', 'Mario')
apartado('1.6. Reflexión sobre el proceso de decisión', '1.6', 'Vanessa')

salto()
d.add_paragraph('Anexo 1. Bibliografía', style='Heading 1')
REF_IA = [('Anthropic. (2026). ', False), ('Claude', True), (' [Modelo de lenguaje de gran tamaño]. https://claude.ai', False)]
refs = [[(r.text, r.italic) for r in p.runs if r.text] for p in secciones['ref']] + [REF_IA]
for runs in sorted(refs, key=lambda rr: ''.join(t for t, _ in rr)):
    pn = d.add_paragraph(); pn.paragraph_format.left_indent = Cm(1.27)
    pn.paragraph_format.first_line_indent = Cm(-1.27)
    for t, it in runs: pn.add_run(t).italic = it

# ---------- anexo 2: uso de la IA (máx. 1 página, Arial 12, interlineado 1,5) ----------
salto()
d.add_paragraph('Anexo 2. Declaración de uso de la inteligencia artificial', style='Heading 1')
for linea in (AQUI / 'anexo-ia.txt').read_text(encoding='utf-8').strip().split('\n\n'):
    pn = d.add_paragraph(); pn.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pn.paragraph_format.space_after = Pt(4)
    cab_ia, _, cuerpo = linea.partition('|')
    trozos = [(cab_ia + ' ', True, False)] + [(t, False, t.startswith('[')) for t in re.split(r'(\[PENDIENTE[^\]]*\])', cuerpo) if t]
    for texto, neg, pend in trozos:
        r = pn.add_run(texto); r.bold = neg; r.font.name = 'Arial'; r.font.size = Pt(12)
        if pend: resaltar(r)

# ---------- número de página en el pie, sin número en la portada ----------
sec.different_first_page_header_footer = True
pie = sec.footer.paragraphs[0]; pie.alignment = WD_ALIGN_PARAGRAPH.RIGHT
campo(pie, 'PAGE', '1')
# que Word actualice el índice al abrir
upd = OxmlElement('w:updateFields'); upd.set(qn('w:val'), 'true'); d.settings.element.append(upd)

salida = AQUI / 'G004_Actividad1.docx'
d.save(salida)
print('ok', salida.name, {k: (len(v) if v else 'PENDIENTE') for k, v in secciones.items()})
