# QuickStart: Prueba Python

¡Bienvenido! Aquí te muestro cómo empezar rápidamente.

## 📦 Instalación

### Opción 1: Desde el repositorio (Desarrollo)

```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/prueba-python.git
cd prueba-python

# Crear entorno virtual y activar
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate

# Instalar en modo desarrollo
pip install -e ".[dev]"
```

### Opción 2: Desde PyPI (Una vez publicado)

```bash
pip install prueba-python
```

## 🚀 Uso Rápido

### 1. Ejemplo Interactivo

```bash
python -m prueba_python
```

Verás:
```
==================================================
  PRUEBA-PYTHON: Ejemplo de Bienvenida
==================================================

📝 Saludo por defecto:
  Hola, mundo!

👋 Saludando a Andrés:
  Hola, Andrés!
...
```

### 2. Como Librería en Python

```python
from prueba_python import greet, welcome

# Función básica
print(greet("María"))
# Salida: Hola, María!

# Mensaje de bienvenida
print(welcome("GitHub"))
# Salida:
# Hola, GitHub!
# 🎉 Bienvenido a prueba-python v0.1.0
```

### 3. Desde línea de comandos

```bash
python -c "from prueba_python import greet; print(greet('Mundo'))"
# Salida: Hola, Mundo!
```

## 🧪 Ejecutar Tests

```bash
# Tests básicos
pytest -q

# Con más detalle
pytest -v

# Con cobertura
pytest --cov=src/prueba_python tests/
```

Esperado:
```
4 passed in 0.04s
```

## 🔧 Desarrollo

### Formatear código

```bash
black src tests
isort src tests
```

### Verificar estilo

```bash
flake8 src tests
mypy src
```

### Ejecutar todo (format + lint + tests)

```bash
black src tests && isort src tests && flake8 src tests && mypy src && pytest -q
```

## 📝 Estructura del Proyecto

```
prueba-python/
├── src/prueba_python/        ← Código principal
│   ├── __init__.py           ← Exports: greet, welcome
│   ├── greet.py              ← Lógica
│   └── __main__.py           ← Entry point (python -m prueba_python)
├── tests/                    ← Tests (4 tests con pytest)
│   └── test_greet.py
├── .github/
│   ├── workflows/
│   │   ├── tests.yml         ← CI automático
│   │   └── publish.yml       ← Publicar a PyPI
│   └── CONTRIBUTING.md       ← Cómo contribuir
├── README.md                 ← Documentación principal
├── QUICKSTART.md             ← Este archivo
├── PUBLISHING.md             ← Cómo publicar
├── pyproject.toml            ← Metadata + build
├── LICENSE                   ← MIT
└── .gitignore
```

## 🎯 Próximos Pasos

1. **Edita `src/prueba_python/greet.py`** para añadir tu lógica
2. **Añade tests** en `tests/test_greet.py`
3. **Comitea**: `git add . && git commit -m "Tu mensaje"`
4. **Publica** (ver `PUBLISHING.md`)

## ❓ Preguntas

- **¿Cómo publico en PyPI?** → Mira `PUBLISHING.md`
- **¿Cómo contribuyo?** → Mira `.github/CONTRIBUTING.md`
- **¿Cómo agrego dependencias?** → Edita `requirements.txt` y `.pyproject.toml`

## 📚 Recursos

- [Python Packaging Guide](https://packaging.python.org/)
- [PyPI Documentation](https://pypi.org/)
- [pytest Documentation](https://docs.pytest.org/)
- [GitHub Actions](https://docs.github.com/en/actions)

¡Que disfrutes programando! 🚀
