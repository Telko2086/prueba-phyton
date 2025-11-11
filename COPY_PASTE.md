# 🚀 INSTRUCCIONES COPY-PASTE: GitHub + PyPI

## Resumen Rápido

Tu proyecto `prueba-python` está **100% listo para publicar**. Solo necesitas 4 pasos finales.

---

## PASO 1️⃣ : Crear Repositorio en GitHub

**Manual (UI de GitHub):**

1. Abre: https://github.com/new
2. **Repository name:** `prueba-python`
3. **Description:** `Proyecto de ejemplo creado por el asistente`
4. Selecciona: **Public**
5. **❌ NO marques** "Initialize this repository with a README"
6. Haz clic en: **Create repository**

**Copiarás la URL HTTPS que aparecerá:**
```
https://github.com/TU_USUARIO/prueba-python.git
```

---

## PASO 2️⃣ : Push a GitHub

**En PowerShell, en la carpeta del proyecto:**

```powershell
# Reemplaza con tu URL
git remote add origin https://github.com/TU_USUARIO/prueba-python.git

# Normalizar a main
git branch -M main

# Subir código
git push -u origin main
```

**Salida esperada:**
```
Enumerating objects: 17, done.
...
To https://github.com/TU_USUARIO/prueba-python.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

**⚠️ Si pide "password":**
- **NO uses tu contraseña de GitHub**
- Usa un Personal Access Token (crea uno aquí: https://github.com/settings/tokens)
- Permisos mínimos: `repo` (full control)

---

## PASO 3️⃣ : Configurar PyPI Token en GitHub Secrets

### Parte A: Crear Token en PyPI

1. **Primero, inicia sesión en PyPI:**
   - Abre: https://pypi.org/
   - Haz clic en tu perfil (arriba a la derecha) → **Account settings**
   - O directo: https://pypi.org/account/

2. En tu cuenta, busca la sección **API tokens** o **Tokens**

3. Haz clic en: **Add API token**

4. **Name:** `GitHub Actions`

5. **Scope:** Selecciona `Entire account` (para poder publicar a cualquier paquete)

6. Haz clic en: **Create token**

7. **📌 COPIA EL TOKEN COMPLETO** (solo aparecerá una vez - no podrás verlo de nuevo)
   - Se parece a: `pypi-AgEIcHyQIJA...` (texto largo)

### Parte B: Añadir Token a GitHub Secrets

1. En tu repo: https://github.com/TU_USUARIO/prueba-python
2. Ve a: **Settings** → **Secrets and variables** → **Actions**
3. Haz clic en: **New repository secret**
4. **Name:** `PYPI_API_TOKEN`
5. **Secret:** Pega el token que copiaste de PyPI (la cadena que empieza con `pypi-`)
6. Haz clic en: **Add secret**

**⚠️ IMPORTANTE - Cómo funciona el token:**
- No necesitas contraseña de PyPI
- El token **reemplaza** la contraseña
- Cuando GitHub Actions publica, usa este token automáticamente
- Nunca pongas tu contraseña real de PyPI aquí

**✅ Listo. Ya puedes cerrar esa pestaña.**

---

## PASO 4️⃣ : Crear Release (Dispara Publicación Automática)

### Parte A: Crear Tag Local

**En PowerShell:**

```powershell
git tag v0.1.0
git push origin v0.1.0
```

**Salida esperada:**
```
Enumerating objects: 1, done.
...
To https://github.com/TU_USUARIO/prueba-python.git
 * [new tag]         v0.1.0 -> v0.1.0
```

### Parte B: Crear Release en GitHub UI

1. En tu repo: https://github.com/TU_USUARIO/prueba-python
2. Haz clic en: **Releases** (en la columna derecha)
3. Haz clic en: **Draft a new release**
4. **Choose a tag:** Selecciona `v0.1.0`
5. **Release title:** `Version 0.1.0`
6. **Describe this release** (opcional):
   ```
   🎉 Primera versión pública de prueba-python
   
   ✅ Función greet() para saludos
   ✅ Función welcome() para mensajes
   ✅ 4 tests pasando
   ✅ Documentación completa
   ✅ CI/CD con GitHub Actions
   
   ## Instalación
   ```bash
   pip install prueba-python
   ```
   ```
7. Haz clic en: **Publish release**

**✅ LISTO. GitHub Actions se dispara automáticamente.**

---

## ✨ Verificar Publicación (2-5 minutos después)

### Ver que GitHub Actions se ejecutó:

1. En tu repo: https://github.com/TU_USUARIO/prueba-python
2. Haz clic en: **Actions**
3. Deberías ver un workflow: **Publish to PyPI** ✅ (en verde)

### Ver en PyPI:

1. Abre: https://pypi.org/project/prueba-python/
2. **Si aparece**, ¡está publicado! 🎉

### Probar instalación:

```powershell
pip install prueba-python
python -c "from prueba_python import welcome; print(welcome('PyPI'))"
```

**Salida esperada:**
```
Hola, PyPI!
🎉 Bienvenido a prueba-python v0.1.0
```

---

## 🔍 Troubleshooting

### "fatal: 'origin' already exists"
```powershell
git remote remove origin
# Luego intenta de nuevo desde PASO 2
```

### "fatal: 'main' branch not found"
```powershell
git checkout -b main
git push -u origin main
```

### Error de autenticación en Git

Opción 1: Usar Personal Access Token
```
https://github.com/settings/tokens → crear token
Usar token como contraseña en git push
```

Opción 2: Usar GitHub CLI
```powershell
choco install gh  # o descarga desde https://cli.github.com/
gh auth login
git push origin main  # Luego intenta
```

### "GitHub Actions workflow falla"

1. Ve a: **Actions** → último workflow
2. Busca el error en los logs
3. Causas comunes:
   - PYPI_API_TOKEN no existe en Secrets
   - Token expirado o inválido
   - Formato de token incorrecto
   - **Token con formato incorrecto:** Debe empezar con `pypi-`

### Paquete no aparece en PyPI

- Espera 5-10 minutos (caché)
- Si sigue sin aparecer, revisar workflow en GitHub Actions
- Verificar que el build fue exitoso

---

## 📊 Estado Actual

```
✅ Código local en Git (4 commits)
✅ Tests: 4 pasando
✅ Documentación: README, QUICKSTART, PUBLISHING
✅ CI/CD workflows: listos
✅ Build system: pyproject.toml, setup.py

⏳ GitHub conectado: NO (PASO 2)
⏳ PyPI token en Secrets: NO (PASO 3)
⏳ Release publicado: NO (PASO 4)
⏳ Disponible en PyPI: NO (después de PASO 4)
```

---

## 🎯 Próximas Versiones

Una vez publicada la v0.1.0, para publicar v0.1.1 o v0.2.0:

1. **Actualizar versión:**
   ```toml
   # pyproject.toml
   version = "0.2.0"  # cambiar aquí
   ```

2. **Commit y push:**
   ```powershell
   git add .
   git commit -m "Bump version to 0.2.0"
   git push origin main
   ```

3. **Crear release:**
   ```powershell
   git tag v0.2.0
   git push origin v0.2.0
   ```

4. **En GitHub UI:**
   - Releases → Draft a new release
   - Tag: v0.2.0
   - Publish

**¡Automático! Se publica en PyPI nuevamente.**

---

## ✅ CHECKLIST FINAL

Marca conforme completes cada paso:

- [ ] ✅ Crear repositorio en GitHub
- [ ] ✅ Copiar URL HTTPS
- [ ] ✅ `git remote add origin <URL>`
- [ ] ✅ `git branch -M main`
- [ ] ✅ `git push -u origin main`
- [ ] ✅ Crear token en PyPI
- [ ] ✅ Añadir PYPI_API_TOKEN a GitHub Secrets
- [ ] ✅ `git tag v0.1.0`
- [ ] ✅ `git push origin v0.1.0`
- [ ] ✅ Crear Release en GitHub UI
- [ ] ✅ Esperar 2-5 min
- [ ] ✅ Verificar en PyPI

**Si completaste todos los pasos:** 🎉 ¡Tu proyecto está publicado!

---

## 📚 Documentos en el Proyecto

- **DEPLOY_STEPS.md** — versión larga de esto
- **GITHUB_SETUP.md** — guía detallada paso a paso
- **AUTENTICACION_PYPI.md** — ¿Qué es un token? ¿Cómo funciona? Explicación completa
- **README.md** — descripción del proyecto
- **QUICKSTART.md** — ejemplos de uso
- **PUBLISHING.md** — guía para publicar nuevas versiones

---

## 🎉 ¡LISTO!

Tu proyecto `prueba-python` está listo para el mundo. Solo sigue los 4 pasos.

**¿Preguntas?** Lee DEPLOY_STEPS.md o GITHUB_SETUP.md para más detalles.

**¡Éxito! 🚀**
