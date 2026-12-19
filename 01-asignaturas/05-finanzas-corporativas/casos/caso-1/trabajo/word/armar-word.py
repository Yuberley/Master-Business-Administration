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
pars = [Paragraph(el, src) for el in src.element.body.iterchildren() if el.tag == qn('w:p')]
def idx(pred, desde=0):
    for i in range(desde, len(pars)):
        if pred(pars[i]): return i
    return None
txt = lambda p: p.text.strip()
def entre(ini, fin):
    """Párrafos con contenido entre los índices ini (excluido) y fin (excluido)."""
    out = []
    for p in pars[ini + 1:fin]:
        tiene_img = bool(p._p.findall('.//' + NS_BLIP))
        if txt(p) or tiene_img: out.append(p)
    return out

i_res = idx(lambda p: txt(p).lower().startswith('resumen ejecutivo'))
i_dist = idx(lambda p: txt(p).lower().startswith('distribución de actividades'))
i_11 = idx(lambda p: re.match(r'^1\.1\.? ', txt(p)) and p.style.name.startswith('Heading 3'))
i_12h = idx(lambda p: '1.2.' in txt(p) and p.style.name.startswith('Heading 2'))
i_12 = idx(lambda p: re.match(r'^1\.2\.? ', txt(p)) and p.style.name.startswith('Heading 3'))
i_derly = idx(lambda p: txt(p).startswith('Derly'))
i_16 = idx(lambda p: re.match(r'^1\.6\.? Reflexión$', txt(p)))
i_rev = idx(lambda p: txt(p).lower().startswith('revisión final conjunta'))
i_ref = idx(lambda p: txt(p).lower() in ('referencias', 'bibliografía'))

def texto_propio(ini, fin, encabezado):
    """Busca un encabezado de apartado (p. ej. '1.3') con texto propio entre ini y fin."""
    j = idx(lambda p: re.match(rf'^{re.escape(encabezado)}\.? ', txt(p)) and
            (p.style.name.startswith('Heading 3') or len(txt(p)) < 80), ini)
    if j is None or j >= fin: return None
    k = idx(lambda p: p.style.name.startswith('Heading') or re.match(r'^1\.\d\.? ', txt(p)), j + 1) or fin
    return entre(j, min(k, fin)) or None

secciones = {
    'res': entre(i_res, i_dist),
    '1.1': entre(i_11, i_12h),
    '1.2': entre(i_12, i_derly),
    '1.3': texto_propio(i_derly, len(pars), '1.3'),
    '1.4': texto_propio(i_derly, len(pars), '1.4'),
    '1.5': texto_propio(i_derly, len(pars), '1.5'),
    '1.6': entre(i_16, i_rev),
    'ref': entre(i_ref, len(pars)),
}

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
centrado('Equipo G004', 12, negrita=True)
centrado('Lote: [completar]', 12, pendiente=True)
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
n_tabla = [0]
def copiar(p_src):
    if p_src._p.findall('.//' + NS_BLIP):
        n_tabla[0] += 1
        pn = d.add_paragraph(); pn.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pn.paragraph_format.keep_with_next = True; pn.paragraph_format.line_spacing = 1.0
        pn.add_run().add_picture(str(TABLAS / f'tabla-{n_tabla[0]}.png'), width=Cm(16))
        return
    lista = p_src._p.pPr is not None and p_src._p.pPr.numPr is not None
    pn = d.add_paragraph(style='List Bullet' if lista else None)
    t = txt(p_src)
    es_titulo_tabla = re.match(r'^Tabla \d+\.', t)
    es_nota = t.startswith('Nota.') or t.startswith('Fuente:')
    pn.alignment = WD_ALIGN_PARAGRAPH.LEFT if (es_titulo_tabla or es_nota) else WD_ALIGN_PARAGRAPH.JUSTIFY
    if es_titulo_tabla: pn.paragraph_format.keep_with_next = True; pn.paragraph_format.space_before = Pt(6)
    if es_nota:
        pn.paragraph_format.line_spacing = 1.0; pn.paragraph_format.space_after = Pt(10)
    for r in p_src.runs:
        if not r.text: continue
        rn = pn.add_run(r.text); rn.bold = r.bold; rn.italic = r.italic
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
for p in sorted(secciones['ref'], key=lambda p: txt(p)):
    pn = d.add_paragraph(); pn.paragraph_format.left_indent = Cm(1.27)
    pn.paragraph_format.first_line_indent = Cm(-1.27)
    for r in p.runs:
        if r.text: rn = pn.add_run(r.text); rn.italic = r.italic

# ---------- número de página en el pie, sin número en la portada ----------
sec.different_first_page_header_footer = True
pie = sec.footer.paragraphs[0]; pie.alignment = WD_ALIGN_PARAGRAPH.RIGHT
campo(pie, 'PAGE', '1')
# que Word actualice el índice al abrir
upd = OxmlElement('w:updateFields'); upd.set(qn('w:val'), 'true'); d.settings.element.append(upd)

salida = AQUI / 'G004_Actividad1.docx'
d.save(salida)
print('ok', salida.name, {k: (len(v) if v else 'PENDIENTE') for k, v in secciones.items()})
