# Genera las tablas del apartado 1.1 y 1.2 como HTML -> PNG (Chrome headless)
import re, subprocess, pathlib, sys
md = pathlib.Path('../apartados-1-1-y-1-2-borrador.md').read_text(encoding='utf-8')
def tabla(n):
    bloque = md.split(f'**Tabla {n}.**')[1]
    filas = []
    for l in bloque.splitlines()[1:]:
        if l.startswith('|'): filas.append(l)
        elif filas: break
    filas = [[c.strip() for c in l.strip('|').split('|')] for l in filas if not set(l) <= set('|-: ')]
    return filas[0], filas[1:]
CSS = """body{margin:0;background:#fff;font-family:Calibri,'Segoe UI',sans-serif;color:#1d2433}
table{border-collapse:collapse;width:780px;font-size:15.5px}
th{font-weight:700;text-align:right;padding:4px 7px;border-top:1.6px solid #1d2433;border-bottom:1px solid #1d2433;background:#eef2f7}
th:first-child{text-align:left}
td{padding:3px 7px;text-align:right;border-bottom:.5px solid #d6dbe3;white-space:nowrap}
td:first-child{text-align:left;white-space:normal}
tr:last-child td{border-bottom:1.6px solid #1d2433}
.f{font-size:13.5px;line-height:1.15;color:#5d6575;text-align:left!important}th.fh{text-align:left;font-weight:600;color:#5d6575}td:first-child{white-space:nowrap!important}
.mal{color:#c0392b;font-weight:700}.bien{color:#1e8449;font-weight:700}"""
def html(n, resaltar):
    cab, filas = tabla(n)
    h = '<tr>' + ''.join(f'<th class="{"fh" if i==1 else ""}">{c}</th>' for i,c in enumerate(cab)) + '</tr>'
    for f in filas:
        celdas = f'<td>{f[0]}</td><td class="f">{f[1]}</td>'
        for j,v in enumerate(f[2:]):
            cls = resaltar.get((f[0], j), '')
            celdas += f'<td class="{cls}">{v}</td>'
        h += f'<tr>{celdas}</tr>'
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><table>{h}</table></body></html>'
CH = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
for n, res in [(1, {('Margen EBIT',2):'mal',('ROA (ROI)',2):'mal',('ROE',2):'mal',('Liquidez corriente',2):'bien'}),
               (2, {('Materia prima consumida',1):'mal',('Margen EBIT',1):'mal'}),
               (3, {('Días de cobro (PMC)',2):'mal',('Fondo de maniobra − NOF (miles €)',2):'bien'})]:
    p = pathlib.Path(f'tabla-{n}.html').resolve(); p.write_text(html(n, res), encoding='utf-8')
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=3',
        '--window-size=780,700', f'--screenshot={pathlib.Path(f"tabla-{n}-raw.png").resolve()}', p.as_uri()], capture_output=True)
from PIL import Image, ImageChops
for n in (1,2,3):
    im = Image.open(f'tabla-{n}-raw.png').convert('RGB')
    bg = Image.new('RGB', im.size, (255,255,255)); box = ImageChops.difference(im,bg).getbbox()
    im.crop((0,0,box[2]+3,box[3]+6)).save(f'tabla-{n}.png'); pathlib.Path(f'tabla-{n}-raw.png').unlink()
    print(n, Image.open(f'tabla-{n}.png').size)
