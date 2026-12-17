# Manual de identidad de marca de Cenital

Guía de uso de la marca de Cenital: logo, color, tipografía, botones, íconos, voz, modo oscuro, otras marcas y accesibilidad.

Versión 1.0 · 17 de diciembre de 2026.

Se publica en https://marca.cenital.com.

- `index.html` es la fuente: el manual para personas, en un único archivo sin dependencias externas.
- `manual.md` es la misma información en texto, para agentes y otras herramientas. Se genera desde el HTML; no se edita a mano.

Cada cambio en `index.html` va en el mismo PR que su `manual.md` regenerado:

```bash
python3 build-md.py          # regenera manual.md
python3 build-md.py --check  # falla si manual.md quedó desactualizado
```
