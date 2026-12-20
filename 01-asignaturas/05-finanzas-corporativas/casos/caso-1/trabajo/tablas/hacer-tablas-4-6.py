# Tablas 4 a 6 (DuPont, medidas, expansion) con el mismo estilo que las 1 a 3
import subprocess, pathlib
from PIL import Image, ImageChops
CSS = """body{margin:0;background:#fff;font-family:Calibri,'Segoe UI',sans-serif;color:#1d2433}
table{border-collapse:collapse;width:780px;font-size:15.5px}
th{font-weight:700;text-align:left;padding:4px 7px;border-top:1.6px solid #1d2433;border-bottom:1px solid #1d2433;background:#eef2f7;vertical-align:bottom}
td{padding:3px 7px;text-align:left;border-bottom:.5px solid #d6dbe3;vertical-align:top;line-height:1.2}
tr:last-child td{border-bottom:1.6px solid #1d2433}
.n{text-align:right;white-space:nowrap}.f{font-size:13.5px;color:#5d6575;white-space:nowrap}.b{font-weight:700}
.mal{color:#c0392b;font-weight:700}.p{font-size:14px}"""
def tabla(cab, filas, clases):
    h = '<tr>' + ''.join(f'<th class="{c}">{x}</th>' for x, c in zip(cab, clases)) + '</tr>'
    for f in filas:
        h += '<tr>' + ''.join(f'<td class="{c}">{x}</td>' for x, c in zip(f, clases)) + '</tr>'
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><table>{h}</table></body></html>'
T = {
 4: tabla(['Componente', 'Fórmula', '2022', '2023', '2024'], [
     ['Margen neto', 'Resultado neto / Ventas', '14,42 %', '13,22 %', '<span class="mal">6,79 %</span>'],
     ['Rotación de activos', 'Ventas / Activo total', '2,87', '2,04', '1,91'],
     ['Apalancamiento', 'Activo total / Patrimonio neto', '1,93', '1,50', '1,44'],
     ['<b>ROE</b>', 'Margen × Rotación × Apalancamiento', '<b>79,8 %</b>', '<b>40,5 %</b>', '<span class="mal">18,7 %</span>']],
     ['', 'f', 'n', 'n', 'n']),
 5: tabla(['Prioridad y medida', 'Aplicación', 'Efecto esperado en ROE', 'Efecto en liquidez y NOF'], [
     ['<b>1. Recuperar el margen y controlar costes</b>', 'Negociar con proveedores, reducir mermas y controlar gastos operativos.', 'Mejora el margen y aumenta la rentabilidad.', 'Favorece la generación de efectivo.'],
     ['<b>2. Acelerar cobros</b>', 'Mejorar el seguimiento de clientes y establecer plazos de pago adecuados.', 'Reduce costes financieros y mejora el beneficio.', 'Disminuye las NOF y permite disponer de efectivo.'],
     ['<b>3. Optimizar inventarios</b>', 'Mejorar la planificación de producción y controlar existencias.', 'Reduce costes de almacenamiento y financiación.', 'Libera recursos y disminuye las NOF.'],
     ['<b>4. Mantener financiación prudente</b>', 'Priorizar la autofinanciación y evaluar nuevas inversiones.', 'Evita mayores gastos financieros y protege la rentabilidad.', 'Conserva la liquidez y limita el riesgo financiero.']],
     ['p', 'p', 'p', 'p']),
 6: tabla(['Criterio', 'Opción A: filial propia', 'Opción B: alianza con distribuidor local'], [
     ['<b>Inversión inicial</b>', '6.000 miles € (escenario máximo citado: hasta 16.000 miles €)', '500 miles € (escenario máximo citado: hasta 4.000 miles €)'],
     ['<b>Gastos fijos adicionales</b>', '+1.000 miles €/año (personal, marketing y regulación)', 'Reducidos (el socio asume almacén y logística)'],
     ['<b>NOF incremental</b>', '+5 % sobre ventas incrementales', '+1 % sobre ventas incrementales'],
     ['<b>Crecimiento estimado</b>', 'Año 1: +10 % · Años 2–5: +15 % anual', 'Año 1: +6 % · Años 2–5: +10 % anual'],
     ['<b>Efecto en liquidez y deuda</b>', 'Erosiona la tesorería y puede exigir deuda bancaria adicional', 'Financiable con caja propia manteniendo bajo endeudamiento'],
     ['<b>Control y rentabilidad</b>', 'Control total de marca y 100 % del margen a largo plazo', 'Menor control comercial y cesión aprox. del 30 % del margen']],
     ['p', 'p', 'p']),
}
CH = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
for n, html in T.items():
    p = pathlib.Path(f'tabla-{n}.html').resolve(); p.write_text(html, encoding='utf-8')
    raw = pathlib.Path(f'tabla-{n}-raw.png').resolve()
    subprocess.run([CH, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=3',
                    '--window-size=780,700', f'--screenshot={raw}', p.as_uri()], capture_output=True)
    im = Image.open(raw).convert('RGB'); box = ImageChops.difference(im, Image.new('RGB', im.size, (255,) * 3)).getbbox()
    im.crop((0, 0, box[2] + 3, box[3] + 6)).save(f'tabla-{n}.png'); raw.unlink(); p.unlink()
    print(n, Image.open(f'tabla-{n}.png').size)
