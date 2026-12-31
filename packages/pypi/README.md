# pizarra-alineacion-futbol

Librería y herramienta CLI en Python para validar sistemas tácticos de fútbol 11 (`4-3-3`, `4-4-2`, `3-5-2`, `4-2-3-1`, `5-3-2`, `3-4-3`), calcular edad media, índice de equilibrio táctico y dibujar la pizarra en consola.

Descubre retos diarios y [juegos de fútbol diarios](https://futbol11.es/) en español.

## Instalación y uso

```bash
pip install pizarra-alineacion-futbol
pizarra-alineacion --sistema 4-3-3 --edades 28,25,29,24,26,27,23,22,25,21,24
```

```python
from pizarra_alineacion_futbol import analizar_alineacion, dibujar_campo
res = analizar_alineacion("4-4-2", [30, 26, 28, 25, 24, 27, 26, 23, 22, 24, 25])
print(res["indice_equilibrio"], dibujar_campo("4-4-2"))
```

## Enlaces

- **Código fuente:** [Repositorio en GitHub](https://github.com/nbkdevs/pizarra-alineacion-futbol)
- **Versión Node.js:** [pizarra-alineacion-futbol en npm](https://www.npmjs.com/package/pizarra-alineacion-futbol)

## Licencia

MIT
