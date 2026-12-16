---
concepto: VAN, TIR y payback (selección de inversiones)
tipo: métodos de valoración de proyectos
asignaturas: Finanzas Corporativas T5 (Seminario II, 11 dic 2026; probable Caso 2 y examen)
---

# VAN, TIR y payback

## Para qué sirven
Para decidir si un proyecto de inversión conviene (abrir una planta, lanzar un producto, entrar en otro país). Se trabaja con los **flujos de caja del proyecto**: el año 0 es la inversión (negativa) y después vienen los flujos previstos, normalmente a 5 años.

## Qué entra en el flujo de caja (solo los flujos incrementales)
- **Costes hundidos: no.** Ya se gastaron y no se recuperan, se haga o no el proyecto (el estudio de mercado ya pagado).
- **Coste de oportunidad: sí.** Lo que se deja de ganar por usar un recurso en el proyecto (el terreno propio que podría alquilarse).
- **Gastos generales:** solo si el proyecto los cambia.
- **Canibalización: sí.** Las ventas que el producto nuevo le quita a uno existente.

## Payback (plazo de recuperación)
- Años que tarda en recuperarse la inversión, restando los flujos acumulados.
- Cuanto antes, mejor: un dólar hoy vale más que uno mañana.
- **Debilidad:** ignora lo que el proyecto genera después del plazo. Existe el **payback descontado**, que usa flujos a valor presente.

## VAN (valor actual neto)
- VAN = −I₀ + Σ FC_t / (1 + k)^t, con k = tasa de descuento, normalmente el [WACC](wacc-coste-de-capital.md).
- **Regla:** VAN > 0 crea valor, se acepta · VAN < 0 destruye valor, se rechaza · VAN = 0 cubre el coste de capital sin crear valor, decide la empresa.
- Ejemplo del seminario: inversión de 500.000 con un WACC del 10 % → VAN = 86.125, se acepta.

## TIR (tasa interna de retorno)
- La tasa de descuento que hace el VAN = 0. Se calcula con Excel (TIR o IRR) o con una calculadora financiera.
- **Regla:** TIR > WACC se acepta · TIR < WACC se rechaza. En el ejemplo, TIR = 14,61 % > 10 %.

## ⭐ Si el VAN y la TIR no coinciden, manda el VAN
El proyecto A tiene VAN 2.000 y TIR 18 %; el B, VAN 5.000 y TIR 15 %. Se elige **B**: el VAN es dinero que se crea y la TIR es solo un porcentaje.

## Fuente
Seminario II de Finanzas Corporativas, 11 dic 2026 ([nota](../01-asignaturas/05-finanzas-corporativas/clases/2026-12-11-clase05-seminario2.md)). Se desarrolla en el Tema 5 del manual.
