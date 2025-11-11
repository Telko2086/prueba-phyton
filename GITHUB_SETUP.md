# Guía: Conectar a GitHub y Publicar en PyPI

## Parte 1: Crear y Conectar Repositorio en GitHub

### Opción A: Crear nuevo repositorio en GitHub

1. **En GitHub.com:**
   - Inicia sesión en https://github.com
   - Haz clic en **+** (arriba a la derecha) → **New repository**
   - Nombre: `prueba-python`
   - Descripción: "Proyecto de ejemplo creado por el asistente"
   - Selecciona: **Public** (para que sea visible)
   - **NO marques** "Initialize this repository with a README" (ya lo tenemos)
   - Haz clic en **Create repository**

2. **Copiar la URL HTTPS** que aparece (algo como: `https://github.com/tu-usuario/prueba-python.git`)

### Opción B: Ya tienes un repositorio

- Copia la URL HTTPS de tu repositorio existente

---

## Parte 2: Conectar el Repositorio Local a GitHub

En PowerShell, en la carpeta del proyecto:

```powershell
# Reemplaza 'tu-usuario' por tu usuario de GitHub
# Reemplaza 'REPO_URL' por la URL HTTPS copiada arriba

git remote add origin https://github.com/tu-usuario/prueba-python.git
git branch -M main
git push -u origin main
```

**Salida esperada:**
```
Enumerating objects: 15, done.
Counting objects: 100% (15/15), done.
...
To https://github.com/tu-usuario/prueba-python.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

Si pide contraseña: Usa un **Personal Access Token** de GitHub (no la contraseña).

---

## Parte 3: Configurar PyPI Token en GitHub Secrets

### 3.1 Crear Token en PyPI

1. Ve a https://pypi.org/manage/account/token/
2. Haz clic en **Create token**
3. **Nombre:** "GitHub Actions"
4. **Scope:** Selecciona "Entire account"
5. Haz clic en **Create token**
6. **Copia el token completo** (aparecerá una sola vez)

### 3.2 Añadir a GitHub Secrets

1. En tu repositorio en GitHub: **Settings** → **Secrets and variables** → **Actions**
2. Haz clic en **New repository secret**
3. **Name:** `PYPI_API_TOKEN`
4. **Secret:** Pega el token de PyPI
5. Haz clic en **Add secret**

---

## Parte 4: Crear Primera Release

### 4.1 Crear Tag Local

```powershell
git tag v0.1.0
git push origin v0.1.0
```

### 4.2 Crear Release en GitHub UI (opcional pero recomendado)

1. En GitHub: **Releases** → **Draft a new release**
2. **Choose a tag:** v0.1.0
3. **Title:** "Version 0.1.0"
4. **Description:**
   ```
   ## 🎉 Primera versión pública de prueba-python

   ### Características
   - ✅ Función `greet()` para saludos
   - ✅ Función `welcome()` para mensaje de bienvenida
   - ✅ Ejemplo interactivo con emojis
   - ✅ Tests completos (4 tests pasando)
   - ✅ Documentación completa
   - ✅ CI/CD con GitHub Actions

   ### Instalación
   ```bash
   pip install prueba-python
   ```

   ### Uso
   ```python
   from prueba_python import greet, welcome
   print(greet("María"))
   print(welcome("GitHub"))
   ```
   ```
5. Haz clic en **Publish release**

**→ GitHub Actions se ejecutará automáticamente y publicará en PyPI**

---

## Parte 5: Verificar Publicación en PyPI

Después de crear la release, en ~2-5 minutos:

1. Ve a https://pypi.org/project/prueba-python/
2. Verifica que aparece tu paquete
3. Prueba instalar:
   ```bash
   pip install prueba-python
   python -c "from prueba_python import greet; print(greet('PyPI'))"
   ```

---

## Troubleshooting

### "fatal: 'origin' already exists"
```powershell
git remote remove origin
git remote add origin https://github.com/tu-usuario/prueba-python.git
```

### "permission denied (publickey)" en SSH
- Usa HTTPS en lugar de SSH
- O configura tus claves SSH en GitHub: https://github.com/settings/keys

### El workflow de GitHub Actions falla
- Verifica que `PYPI_API_TOKEN` está configurado en Settings → Secrets
- Revisa los logs: **Actions** → último workflow → ver detalles

### El paquete no aparece en PyPI
- Espera 5-10 minutos (a veces tarda)
- Verifica el workflow en GitHub Actions: **Actions** → "Publish to PyPI"

---

## Próximos Pasos

### Después de la primera publicación:

1. **Realizar cambios:**
   ```bash
   # Edita src/prueba_python/greet.py
   # Añade tests en tests/test_greet.py
   git add .
   git commit -m "Añade nueva función saludar_formal()"
   git push origin main
   ```

2. **Publicar nueva versión:**
   - Edita `pyproject.toml` y cambia `version = "0.1.1"`
   - Haz commit
   - Crea nuevo tag: `git tag v0.1.1 && git push origin v0.1.1`
   - Crea release en GitHub
   - ¡Listo! PyPI se actualiza automáticamente

### Badges para el README:

Si quieres añadir badges de estado (después de publicar):

```markdown
[![Tests](https://github.com/tu-usuario/prueba-python/actions/workflows/tests.yml/badge.svg)](https://github.com/tu-usuario/prueba-python/actions/workflows/tests.yml)
[![PyPI version](https://badge.fury.io/py/prueba-python.svg)](https://pypi.org/project/prueba-python/)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
```

---

## Resumen de comandos rápidos

```powershell
# 1. Conectar a GitHub
git remote add origin https://github.com/tu-usuario/prueba-python.git
git branch -M main
git push -u origin main

# 2. Crear y publicar release
git tag v0.1.0
git push origin v0.1.0

# 3. (En GitHub UI) Crear Release y disparar GitHub Actions
# → Automáticamente publica en PyPI
```

¡Listo! Tu proyecto ahora estará:
- ✅ En GitHub (versionado y con CI/CD)
- ✅ En PyPI (instalable con `pip install prueba-python`)
- ✅ Con tests automáticos en cada push
- ✅ Publicación automática en cada release
