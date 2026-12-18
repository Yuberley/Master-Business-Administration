---
asignatura: Finanzas Corporativas
actividad: Caso 1, Quesos Sierra Alba
tipo: contexto para continuar en otra sesión
fecha: 2026-12-17
---

# Contexto de la sesión del 17 de diciembre de 2026

Este archivo resume lo trabajado en una sesión anterior con un asistente de IA, para que otra sesión pueda continuar desde el mismo punto. Va acompañado del borrador `borrador-1-1-y-1-2-yuberley.md` (no llegó a este equipo; quedó en la otra cuenta).

## Instrucciones para el asistente que lea esto

- Yuberley estudia un MBA en UNIR. Este es el Caso 1 de Finanzas Corporativas. Parte de cero en finanzas: explicar primero el problema en palabras simples, luego la causa y al final las cifras. Respuestas cortas.
- La ficha del caso está en `01-asignaturas/05-finanzas-corporativas/casos/caso-1/README.md` del repositorio `Master-Business-Administration`. Leerla antes de responder, junto con el `CLAUDE.md` del repositorio.
- No inventar cifras ni decisiones del simulador. Las cifras salen del Anexo 1 del caso (miles de euros).
- Las instrucciones de la actividad penalizan el uso inadecuado de IA y la universidad usa detectores. El borrador es una base: Yuberley debe reescribirlo con sus palabras.

## Dónde está la actividad

- Entrega: domingo 20 de diciembre de 2026, 17:59 hora de Colombia. Vale 4,0 puntos de la asignatura.
- Equipo G004. Yuberley es el representante: maneja el simulador, guarda el resumen, llena la hoja de control y entrega.
- Reparto (versión 2 de Vanessa): Yuberley 1.1 y 1.2; Derly 1.3 y 1.4; Mario 1.5; Vanessa 1.6 y resumen ejecutivo. La página de uso de IA no tiene responsable.
- Reuniones: jueves 17 dic, 9 pm (borradores); sábado 19 dic, 10 am (revisión).
- Formato: máximo 10 páginas, Calibri 11, interlineado 1,5, APA, archivo `G004_Actividad1`. Tablas de elaboración propia con número, título y fuente.

## El caso en pocas palabras

Quesera familiar española. Vende 138 millones de euros, pero el resultado de explotación (EBIT) cayó de más de 20 millones a 12 millones. El Comité debe decidir si entra al mercado de Estados Unidos o si primero estabiliza sus finanzas. El equipo actúa como asesor.

Las seis preguntas del informe:

1. Situación financiera (2 puntos).
2. Ciclo de caja y NOF (1,5).
3. Rentabilidad financiera, ROE (1,5).
4. Medidas de mejora (1,5).
5. Capital circulante y expansión internacional (1,5).
6. Diagnóstico, recomendaciones y reflexión (1,5).

Presentación: 0,5 puntos.

## Lo que ya se hizo

- Se explicó el caso completo desde cero.
- Se recalcularon todos los ratios desde el Anexo 1 y coinciden con los del caso.
- Se escribió el borrador de los apartados 1.1 y 1.2 (`borrador-1-1-y-1-2-yuberley.md` y su PDF). No tiene commit.

## Conclusiones del análisis

- La empresa no tiene problema de liquidez, deuda ni solvencia. Su problema es el margen: gana menos por cada euro vendido.
- El margen de explotación cayó de 17,4 % (2023) a 8,7 % (2024). Causa principal: la materia prima consumida pasó de 76,5 % a 84,3 % de las ventas. Causa secundaria: otros gastos de explotación, de 3,3 % a 4,3 %.
- El ROE cayó de 79,8 % (2022) a 18,7 % (2024), pero sigue por encima del tercer cuartil del sector (16,9 %). El riesgo es la tendencia.
- El plazo de cobro es la partida más deteriorada: de 44 a 61 días. Diez días menos liberan unos 3,8 millones de euros.
- La expansión a Estados Unidos alargaría el ciclo de caja a 115 días (hoy 72) y consumiría entre 5 y 10 millones de caja. La tesorería actual es de 14,7 millones.

## Cifras verificadas (2022 / 2023 / 2024)

| Indicador | 2022 | 2023 | 2024 |
|---|---|---|---|
| Liquidez corriente | 1,61 | 2,54 | 2,61 |
| Prueba ácida | 0,97 | 1,40 | 1,78 |
| Tesorería / pasivo corriente | 0,22 | 0,37 | 0,68 |
| Endeudamiento | 48,1 % | 33,2 % | 30,6 % |
| Solvencia | 2,08 | 3,01 | 3,27 |
| Margen de explotación | 18,9 % | 17,4 % | 8,7 % |
| ROA | 54,5 % | 35,5 % | 16,7 % |
| ROE | 79,8 % | 40,5 % | 18,7 % |
| Días de inventario | 50 | 79 | 58 |
| Días de cobro | 44 | 59 | 61 |
| Días de pago | 42 | 40 | 47 |
| Ciclo de caja (días) | 51 | 98 | 72 |
| NOF (miles de euros) | 18.433 | 31.242 | 26.701 |
| NOF sobre ventas | 13,6 % | 24,9 % | 19,3 % |
| Fondo de maniobra (miles de euros) | 13.325 | 30.379 | 34.637 |

## Dudas que Yuberley ya resolvió

- **El «−47» de los días de pago no es un número negativo.** Es una resta: ciclo de caja = días de inventario + días de cobro − días de pago (58 + 61 − 47 = 72). Los días de pago se restan porque durante ese tiempo el proveedor financia a la empresa.
- **Estados Unidos aparece porque es la decisión del caso**, no una comparación entre países: se mide cuánto dinero inmoviliza la expansión.
- **El simulador es una página web**, no una plantilla de Excel: https://simulador-quesos-sierra-alba.netlify.app/

## Las 10 decisiones del simulador

Cada una tiene tres opciones y mueve tres marcadores (liquidez, crecimiento, riesgo). No hay respuesta correcta: se califica la justificación en el informe. Al final sale una tabla con lo elegido; hay que guardarla con el botón de imprimir o con una captura.

1. **Liquidez:** reducir inventarios y acelerar cobros / mantener la política actual / optimizar de forma selectiva.
2. **Solvencia y endeudamiento:** más deuda / mantener con prudencia / reducir deuda.
3. **Rentabilidad operativa:** subir precios / reducir costes con eficiencia / priorizar volumen con menos margen.
4. **Ciclo de caja:** acortarlo con cobros e inventarios / mantener el modelo / optimizar parcialmente.
5. **ROE:** actuar sobre márgenes / aumentar la rotación del activo / más apalancamiento.
6. **Eficiencia operativa:** invertir en tecnología / optimizar procesos sin gran inversión / mantener.
7. **Financiación:** más banco / inversores externos / reducir inversiones y autofinanciar.
8. **Precios:** subirlos / subidas moderadas / absorber costes para mantener cuota.
9. **Diversificación:** agresiva / pilotos controlados / foco en el negocio principal.
10. **Internacionalización:** entrada agresiva / entrada gradual / posponer.

Para los apartados de Yuberley cuentan las decisiones 1, 2 y 3 (apartado 1.1) y 1 y 4 (apartado 1.2).

## Incoherencias del caso

- El texto habla de un margen EBITDA del 19 % en 2024; con las cuentas sale cerca del 9,8 %.
- La filial aparece con 6 millones de inversión en un sitio y 16 millones en otro.
- Las instrucciones y el simulador hablan de aumento de inventarios; en 2024 bajan de 22,4 a 17,8 millones.
- El simulador dice que el crecimiento se financió con deuda; según el Anexo 1 la deuda bajó y equivale a 0,3 veces el EBITDA.
- La directora financiera se llama Elena en un sitio y Marta Collado en otro.

El borrador usa siempre las cuentas del Anexo 1.

## Pendientes

1. ~~Confirmar si el equipo ya hizo el simulador y conseguir el resumen.~~ Hecho el 17 dic: `simulador-resumen-decisiones-2026-12-17.png` (decisiones en el README del caso).
2. Llenar los seis huecos `[SIMULADOR]` del borrador con las decisiones reales.
3. Añadir la cita del manual de la asignatura (`[CITA DEL MANUAL]`).
4. Reescribir el borrador con palabras propias.
5. Pasar el texto a Word con el formato exigido.
6. Asignar responsable a la página de uso de IA.
7. Hacer commit del borrador y de este archivo en el repositorio.
