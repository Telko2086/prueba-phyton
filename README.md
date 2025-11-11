# Prueba Python

[![Tests](https://github.com/tu-usuario/prueba-python/actions/workflows/tests.yml/badge.svg)](https://github.com/tu-usuario/prueba-python/actions/workflows/tests.yml)
[![PyPI version](https://badge.fury.io/py/prueba-python.svg)](https://badge.fury.io/py/prueba-python)

Proyecto de ejemplo creado por el asistente. Listo para desarrollar, testear y publicar en PyPI.

## Requisitos

- Python 3.8+
- pip

## Instalación

### Desde PyPI (una vez publicado)

```bash
pip install prueba-python
```

### Desde fuente (desarrollo)

```powershell
# Clonar repositorio
git clone https://github.com/tu-usuario/prueba-python.git
cd prueba-python

# Crear y activar entorno virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Instalar en modo desarrollo
pip install -e ".[dev]"
```

## Uso

### Desde línea de comandos

```bash
python -m prueba_python
# Salida: Hola, mundo!
```

### Como librería

```python
from prueba_python import greet

print(greet("Andrés"))
# Salida: Hola, Andrés!
```

## Desarrollo

### Ejecutar tests

```powershell
pytest -q
```

### Ejecutar linters y formateador

```powershell
# Formatear código
black src tests

# Organizar imports
isort src tests

# Verificar estilo
flake8 src tests

# Verificar tipos
mypy src
```

## CI/CD

Este proyecto usa **GitHub Actions**:

- **Tests** (`.github/workflows/tests.yml`): Ejecuta tests automáticamente en cada push y PR
- **Publish** (`.github/workflows/publish.yml`): Publica en PyPI al crear una release

## Publicación en PyPI

Lee [PUBLISHING.md](PUBLISHING.md) para instrucciones detalladas sobre cómo publicar nuevas versiones.

## Estructura del proyecto

```
prueba-python/
├── src/prueba_python/       # Código del paquete
│   ├── __init__.py
│   ├── greet.py
│   └── __main__.py
├── tests/                   # Tests
│   └── test_greet.py
├── .github/workflows/       # CI/CD
│   ├── tests.yml
│   └── publish.yml
├── README.md                # Este archivo
├── PUBLISHING.md            # Guía de publicación
├── LICENSE                  # Licencia MIT
├── pyproject.toml           # Metadata y build
├── setup.py                 # Compatibilidad setuptools
├── requirements.txt         # Dependencias base
└── .gitignore               # Ignorados en git
```

## Licencia

MIT — ver [LICENSE](LICENSE)
