# Manual de identidad de marca de Cenital

Guía de uso de la marca de Cenital para imprentas, otros medios, organizaciones aliadas y equipos propios: logo e isotipo, versiones de color, resguardo, tamaño mínimo, usos no permitidos, color, tipografía, voz y descargas.

La versión y la fecha vigentes figuran en `index.html`. Consultá el [historial de cambios](CHANGELOG.md).

Se publica en https://marca.cenital.com.

- `index.html` es la fuente: el manual para personas, en un único archivo sin dependencias externas.
- `descargas/` tiene el logo y el isotipo en SVG y PNG, y un ZIP con todo.
- `manual.md` es la misma información en texto, para agentes y otras herramientas. Se genera desde el HTML; no se edita a mano.

Cada cambio en `index.html` va en el mismo PR que su `manual.md` regenerado:

```bash
python3 build-md.py          # regenera manual.md
python3 build-md.py --check  # falla si manual.md quedó desactualizado
```
