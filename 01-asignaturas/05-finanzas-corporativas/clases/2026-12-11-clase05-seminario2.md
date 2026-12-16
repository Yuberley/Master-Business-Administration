---
asignatura: Finanzas Corporativas
clase: 5
tipo: Seminario II (introducción a los temas 5, 6 y 7)
fecha: 2026-12-11 (15:00 Colombia)
profesor: Alejandro Otoniel (Alex) Estrada
duracion: 50 min
asistencia: en directo (pregunté en [00:05:50], [00:19:28], [00:30:19] y [00:37:19])
cuenta-para-asistencia: el campus marca "Has asistido en directo" (comprobado el 15 dic 2026); ya tenía 2/2
fuentes: transcripcion → transcripciones/2026-12-11-clase05-seminario2.md · resumen UNIR → transcripciones/2026-12-11-clase05-seminario2-resumen-unir.txt
---

# Seminario II — Inversiones: ciclos, coste de capital, flujos de caja, payback, VAN y TIR

Cierra el bloque 1 (temas 1 a 4) y adelanta los temas 5, 6 y 7. Idea de partida: el director financiero no solo analiza los estados financieros, también **valora inversiones y gestiona riesgos**.

## Puntos principales
- **Dos ciclos en el balance** [00:01:38]:
  - **Ciclo de capital (largo)**: el activo no corriente. Se compra una máquina, se usa, se amortiza y se renueva; tarda años.
  - **Ciclo de explotación (corto)**: el activo corriente. Comprar existencias, producir, vender y cobrar. El desfase entre pagos y cobros genera las [NOF](../../../05-conceptos/necesidades-operativas-de-fondos.md).
  - **Regla de financiación** [00:06:53]: el ciclo largo con **deuda a largo plazo**. Si una máquina se paga con deuda a corto, hay que devolverla en un año y se ahoga el ciclo de explotación. El ciclo corto con deuda a corto **o con una mezcla** de largo plazo, que da más tiempo y no presiona la operación.
- **Presupuesto de capital** [00:03:16]: el plan de una nueva inversión. Identifica de dónde sale el dinero (deuda o accionistas), la estructura financiera óptima y la información para los **estados previsionales**.
- **Coste de cada fuente** [00:09:54]: el de la deuda son los **intereses**; el de los accionistas, la rentabilidad que exigen (los dividendos dependen de ella).
- **WACC** (coste medio ponderado del capital) [00:10:17–00:13:58]: WACC = E/V · Ke + D/V · Kd · (1 − t).
  - **Regla de oro**: un proyecto debe rendir **más que el WACC**. Si no, destruye valor y se rechaza.
  - Ver [WACC](../../../05-conceptos/wacc-coste-de-capital.md).
- **Valorar por flujos de caja** [00:14:09–00:21:10]: es el método más importante. Flujo de caja = cobros − pagos del proyecto. El año 0 es el desembolso inicial (negativo) y se proyecta normalmente **a 5 años**: a 10 años puede pasar de todo (inflación, tipos).
  - Solo cuentan los **flujos incrementales**, los que crea el proyecto:
  - **Costes hundidos**: **no** se incluyen. Ejemplo: el estudio de mercado ya pagado, se haga o no el proyecto.
  - **Coste de oportunidad**: **sí** se incluye. Ejemplo: el terreno propio que podría alquilarse como parqueadero.
  - **Gastos generales**: solo si el proyecto los cambia.
  - **Canibalización**: **sí** se incluye. Ejemplo: el café helado nuevo le quita ventas al café caliente.
- **Payback** [00:22:10]: el tiempo en recuperar la inversión. Se restan los flujos hasta cubrir lo invertido. En el ejemplo, 500.000 se recuperan hacia el año 5. Cuanto antes, mejor: un dólar hoy vale más que mañana.
  - Debilidad: ignora lo que el proyecto genera después.
  - Hay un **payback descontado**, con los flujos a valor presente, que se verá en el tema 5.
- **VAN** (valor actual neto) [00:26:09–00:31:30]: se traen los flujos a valor presente con el WACC como tasa de descuento, FC_t / (1 + k)^t, se suman y se resta la inversión.
  - Ejemplo: inversión de 500.000 y WACC del 10 % → **VAN = 86.125**.
  - **Regla**: VAN > 0 crea valor y se acepta; VAN < 0 destruye valor y se rechaza; VAN = 0 cubre el coste de capital pero no crea valor, así que decide la empresa.
- **TIR** (tasa interna de retorno) [00:38:11]: la tasa que hace el VAN igual a 0. En el ejemplo, **14,61 %**. Se calcula con Excel (función TIR o IRR) o con una calculadora financiera.
  - **Regla**: TIR > WACC se acepta; TIR < WACC se rechaza.
- **Si el VAN y la TIR no coinciden, manda el VAN** [00:41:17–00:48:00]. En la encuesta, el proyecto A tenía VAN 2.000 y TIR 18 %, y el B, VAN 5.000 y TIR 15 %. La mayoría votó A; **lo correcto es B**, porque el VAN es dinero y la TIR es solo un porcentaje.
- Ver [VAN, TIR y payback](../../../05-conceptos/van-tir-payback.md).

## Diapositivas
- [WACC: fórmula y regla de oro](capturas/2026-12-11-clase05-seminario2/wacc.jpg) · [VAN, ejemplo numérico](capturas/2026-12-11-clase05-seminario2/van-ejemplo.jpg) · [TIR: reglas de decisión](capturas/2026-12-11-clase05-seminario2/tir-reglas.jpg)

## Lo que el profesor enfatizó (posible examen)
- ⭐ **VAN frente a TIR: elegir por el VAN**, el ejemplo de la encuesta.
- ⭐ Qué entra en el flujo de caja: **no** los costes hundidos; **sí** el coste de oportunidad y la canibalización.
- ⭐ Las reglas de decisión: VAN > 0, TIR > WACC y, en el payback, cuanto antes mejor.
- ⭐ Financiar el ciclo largo con deuda a largo plazo.

## Pistas sobre casos / entregas
- El Caso 1 no pide VAN ni TIR. Pero el caso da un **coste de capital del 8,5 %**: la expansión a EE. UU. debería rendir más que eso (lo citó el grupo 4 en la clase siguiente).
- Lo más probable es que estas herramientas sean la base del **Caso 2**.

## Mi intervención
- [00:05:50] Pregunté por la regla para financiar cada parte del activo. Respuesta: el activo no corriente con deuda a largo plazo; el corriente con deuda a corto o con una mezcla de largo plazo.
- [00:19:28] Pregunté si un coste de oportunidad positivo significa que se pierde algo. Respuesta: es lo que dejas de ganar por elegir otra opción, y casi siempre tiene un valor.
- [00:30:19] Planteé que un VAN positivo no siempre es "bueno", porque el dinero podría rendir más en un CDT. La respuesta fue que el VAN ya descuenta al coste de capital y el proyecto puede seguir generando después de 5 años. **No me quedó claro del todo**: conviene hacer un ejercicio.
- [00:37:19] Con un VAN = 0, el proyecto recupera lo invertido y cubre el coste de capital, pero no crea valor. El profesor lo confirmó.

## Conceptos mencionados
[VAN, TIR y payback](../../../05-conceptos/van-tir-payback.md) · [WACC](../../../05-conceptos/wacc-coste-de-capital.md) · [NOF](../../../05-conceptos/necesidades-operativas-de-fondos.md) · [Fondo de maniobra](../../../05-conceptos/fondo-de-maniobra.md) · Presupuesto de capital · Flujos incrementales · Costes hundidos · Coste de oportunidad · Canibalización

## Preguntas / dudas pendientes
- Hacer un ejercicio de VAN para cerrar mi duda. El punto clave: el WACC ya es lo que se exige ganar. Si la alternativa (por ejemplo, un CDT) rinde más, la tasa de descuento debería ser al menos esa rentabilidad, y entonces el VAN saldría menor.
