# Comandos Finales: GitHub + PyPI

## 🚀 Resumen: 4 Pasos para Publicar

### Paso 1: Crear Repo en GitHub
```
https://github.com/new
- Nombre: prueba-python
- Descripción: Proyecto de ejemplo creado por el asistente
- Público
- NO inicializar con README
→ Copiar URL HTTPS (ej: https://github.com/TU_USUARIO/prueba-python.git)
```

### Paso 2: Conectar a GitHub (PowerShell)
```powershell
# Reemplaza TU_USUARIO y TU_URL
git remote add origin https://github.com/TU_USUARIO/prueba-python.git
git branch -M main
git push -u origin main
```

**Nota:** Si pide autenticación:
- Usuario: tu usuario de GitHub
- Contraseña: Tu Personal Access Token (NO tu contraseña)
  - Crear en: https://github.com/settings/tokens
  - Permisos: repo (full control)

### Paso 3: Configurar PyPI Token en GitHub Secrets

#### 3a) Crear Token en PyPI
```
https://pypi.org/manage/account/tokens/
→ Create token
→ Name: GitHub Actions
→ Scope: Entire account
→ Crear y COPIAR token (aparece una sola vez)
```

#### 3b) Añadir a GitHub Secrets
```
https://github.com/TU_USUARIO/prueba-python/settings/secrets/actions
→ New repository secret
→ Name: PYPI_API_TOKEN
→ Secret: [pega aquí el token de PyPI]
→ Add secret
```

### Paso 4: Crear Release
```powershell
# Crear tag local
git tag v0.1.0
git push origin v0.1.0
```

**Luego en GitHub:**
```
https://github.com/TU_USUARIO/prueba-python/releases
→ Draft a new release
→ Choose tag: v0.1.0
→ Title: Version 0.1.0
→ Publish release
```

**→ AUTOMÁTICO: GitHub Actions publica en PyPI en ~2-5 min**

---

## ✅ Verificar Publicación

```bash
# En 2-5 minutos, verifica:
https://pypi.org/project/prueba-python/

# Instala desde cualquier lugar:
pip install prueba-python

# Prueba:
python -c "from prueba_python import greet, welcome; print(welcome('PyPI'))"
```

---

## 📋 Checklist Rápido

- [ ] ✅ Código local está en Git (2 commits)
- [ ] Crear repositorio en GitHub
- [ ] Copiar URL HTTPS
- [ ] `git remote add origin <URL>`
- [ ] `git branch -M main`
- [ ] `git push -u origin main`
- [ ] Crear token en PyPI
- [ ] Añadir token a GitHub Secrets (PYPI_API_TOKEN)
- [ ] Crear tag: `git tag v0.1.0 && git push origin v0.1.0`
- [ ] Crear Release en GitHub UI
- [ ] Esperar 2-5 min y verificar en PyPI

---

## Troubleshooting

### Error: "fatal: 'origin' already exists"
```powershell
git remote remove origin
git remote add origin https://github.com/TU_USUARIO/prueba-python.git
```

### Error: "fatal: 'main' branch not found"
```powershell
git checkout -b main
git push -u origin main
```

### Error de Autenticación (GitHub)
```
Opción 1: Usar Personal Access Token como contraseña
  https://github.com/settings/tokens
  
Opción 2: Configurar SSH keys
  https://github.com/settings/keys
  
Opción 3: Usar GitHub Desktop (GUI)
  https://desktop.github.com/
```

### GitHub Actions Workflow falla
```
Acciones:
1. Verificar que PYPI_API_TOKEN existe en Secrets
2. Verificar que el token es válido
3. Ver logs del workflow en: Actions → último run

Comando para revisar:
https://github.com/TU_USUARIO/prueba-python/actions
```

### Paquete no aparece en PyPI
```
Esperar 5-10 minutos (caché de PyPI)
Verificar en: https://pypi.org/project/prueba-python/

Si sigue sin aparecer:
- Revisar workflow de GitHub Actions
- Verificar que el build fue exitoso
- Revisar PyPI Terms of Service
```

---

## 📚 Estado Actual del Proyecto

```
✅ Código completo en local (Git local)
✅ Tests: 4 passing
✅ Ejemplo: prueba_python -m ejecutable
✅ Documentación: README, QUICKSTART, PUBLISHING
✅ CI/CD: GitHub Actions workflows configurados
✅ Packaging: pyproject.toml, setup.py, build system

⏳ Pendiente:
   - [ ] Conectar a GitHub
   - [ ] Publicar en PyPI
```

---

## 🎯 Después de la Primera Publicación

### Para próximas versiones:

1. **Actualizar versión:**
   ```toml
   # pyproject.toml
   version = "0.2.0"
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
   # Luego: Draft release en GitHub UI
   ```

---

## 📞 Recursos

- Python Packaging: https://packaging.python.org/
- PyPI: https://pypi.org/
- GitHub Actions: https://docs.github.com/en/actions
- setuptools: https://setuptools.pypa.io/

---

¡Listo para publicar! 🚀
