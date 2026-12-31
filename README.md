# Pizarra de Alineación de Fútbol 11

Herramienta y librería en español para validar, analizar y visualizar alineaciones tácticas de fútbol 11 (4-3-3, 4-4-2, 3-5-2, 4-2-3-1, 5-3-2 y 3-4-3). Calcula el equilibrio por líneas, la edad media del once inicial, el índice de balance táctico (0–100) y genera un esquema ASCII del campo.

> *English summary:* Spanish-language tactical Football 11 lineup validator, balance scorer, and ASCII pitch renderer (Node.js CLI/library & Python package).

Explora más retos tácticos y [juegos de fútbol diarios](https://futbol11.es/) en español.

## Características

- Validación estricta de 11 jugadores (1 portero + 10 jugadores de campo).
- Soporte para 6 sistemas tácticos: `4-3-3`, `4-4-2`, `3-5-2`, `4-2-3-1`, `5-3-2` y `3-4-3`.
- Cálculo de edad media, proporción de veteranos/jóvenes e índice de equilibrio táctico (0–100).
- Diagrama táctico en formato ASCII listo para consola o documentación.
- Funciona 100 % sin conexión.

## Uso rápido (Node.js / npm)

```bash
npx pizarra-alineacion-futbol --sistema 4-3-3 --edades 28,25,29,24,26,27,23,22,25,21,24
```

## Uso rápido (Python / PyPI)

```bash
pip install pizarra-alineacion-futbol
pizarra-alineacion --sistema 4-2-3-1 --edades 30,26,28,25,24,27,26,23,22,24,25
```

## Paquetes y herramientas relacionadas

- **npm:** [pizarra-alineacion-futbol en npm](https://www.npmjs.com/package/pizarra-alineacion-futbol)
- **PyPI:** [pizarra-alineacion-futbol en PyPI](https://pypi.org/project/pizarra-alineacion-futbol/)
- **Tabla de liga:** [calculadora-tabla-liga](https://github.com/nbkdevs/calculadora-tabla-liga)
- **Cuadrícula 3×3:** [planificador-cuadricula-futbol](https://github.com/nbkdevs/planificador-cuadricula-futbol)
- **Estadísticas por 90 min:** [analizador-estadisticas-futbol](https://github.com/nbkdevs/analizador-estadisticas-futbol)
- **Asistente de trivia:** [asistente-trivia-futbol](https://github.com/nbkdevs/asistente-trivia-futbol)

## Licencia

MIT
