# Guía de Publicación en PyPI

Este documento explica cómo publicar `prueba-python` en PyPI.

## Opción 1: Publicación Manual

### 1. Configurar credenciales PyPI

Crea un token en https://pypi.org/manage/account/token/

En tu máquina, crea o edita `~/.pypirc`:

```ini
[distutils]
index-servers = pypi

[pypi]
repository = https://upload.pypi.org/legacy/
username = __token__
password = pypi-AgEIcHlwaS5vcmc...  (tu token)
```

### 2. Construir el paquete

```bash
pip install build
python -m build
```

Genera `dist/prueba-python-0.1.0.tar.gz` y `dist/prueba-python-0.1.0-py3-none-any.whl`.

### 3. Subir a PyPI

```bash
pip install twine
twine upload dist/*
```

## Opción 2: Publicación Automática con GitHub Actions

### 1. Configurar PyPI token en GitHub

1. Crea un token en https://pypi.org/manage/account/token/
2. Ve a tu repo en GitHub → Settings → Secrets and variables → Actions
3. Nuevo secreto: `PYPI_API_TOKEN` con el valor del token

### 2. Crear una Release

```bash
# Localmente
git tag v0.1.0
git push origin v0.1.0
```

O en GitHub UI: Releases → Draft a new release → Tag: v0.1.0 → Publish

El workflow `.github/workflows/publish.yml` se ejecutará automáticamente y publicará en PyPI.

## Versionado

Actualiza `version` en `pyproject.toml` antes de crear una release:

```toml
[project]
version = "0.2.0"  # Actualizar aquí
```

## Test PyPI (Recomendado primero)

Para probar antes de subir a PyPI oficial:

1. Crea cuenta en https://test.pypi.org
2. Edita `~/.pypirc`:

```ini
[distutils]
index-servers =
    testpypi
    pypi

[testpypi]
repository = https://test.pypi.org/legacy/
username = __token__
password = pypi-AgEI...  (token de test)

[pypi]
repository = https://upload.pypi.org/legacy/
username = __token__
password = pypi-AgEI...  (token de prod)
```

3. Sube a test:

```bash
twine upload --repository testpypi dist/*
```

4. Verifica: https://test.pypi.org/project/prueba-python/

## Instalar tu paquete desde PyPI

Una vez publicado:

```bash
pip install prueba-python
python -c "from prueba_python import greet; print(greet('PyPI'))"
```

## Próximas versiones

Incrementa versión, haz cambios, comitea, y repite el proceso de release.
