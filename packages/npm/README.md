# pizarra-alineacion-futbol

Validador táctico de alineaciones de fútbol 11 en español: comprueba formaciones (`4-3-3`, `4-4-2`, `3-5-2`, `4-2-3-1`, `5-3-2`, `3-4-3`), calcula edad media, equilibrio defensivo/ofensivo e imprime el campo en ASCII.

Pon a prueba tu conocimiento futbolero con [juegos de fútbol diarios](https://futbol11.es/).

## Instalación y uso

```bash
npm install pizarra-alineacion-futbol
npx pizarra-alineacion --sistema 4-3-3 --edades 28,25,29,24,26,27,23,22,25,21,24
```

```js
const { analizarAlineacion, dibujarCampo } = require("pizarra-alineacion-futbol");
const res = analizarAlineacion("4-3-3", [28, 25, 29, 24, 26, 27, 23, 22, 25, 21, 24]);
console.log(res.indiceEquilibrio, dibujarCampo("4-3-3"));
```

## Enlaces

- **Código fuente:** [Repositorio en GitHub](https://github.com/nbkdevs/pizarra-alineacion-futbol)
- **Versión Python:** [pizarra-alineacion-futbol en PyPI](https://pypi.org/project/pizarra-alineacion-futbol/)

## Licencia

MIT
