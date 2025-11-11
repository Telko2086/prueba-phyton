# Guía de Contribución

¡Gracias por tu interés en contribuir a `prueba-python`!

## Cómo contribuir

1. **Fork** el repositorio
2. Crea una rama para tu feature: `git checkout -b feature/mi-feature`
3. Instala dependencias: `pip install -e ".[dev]"`
4. Haz tus cambios
5. Ejecuta tests: `pytest -q`
6. Ejecuta linters: `black src tests && isort src tests && flake8 src tests`
7. Comitea tus cambios: `git commit -am "Añade mi-feature"`
8. Push a tu fork: `git push origin feature/mi-feature`
9. Abre un **Pull Request** describiendo tus cambios

## Estándares de código

- Usa **black** para formatear
- Usa **isort** para imports
- Sigue **PEP 8** (flake8)
- Añade **tests** para nuevas features
- Usa **type hints** (mypy)

## Reportar bugs

Abre un issue con:
- Versión de Python
- SO
- Pasos para reproducir
- Comportamiento esperado vs real

## Preguntas

Abre un issue o contacta a los mantenedores.
