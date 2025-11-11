# 🔐 Guía de Autenticación PyPI - Sin Contraseña

## El Problema Viejo (Deprecado)

Antes, PyPI pedía:
- **Username:** Tu usuario de PyPI
- **Password:** Tu contraseña real

❌ **NO HAGAS ESTO** - Es inseguro y PyPI ya no permite autenticación con contraseña desde 2024.

---

## La Solución Nueva: Tokens de API ✅

### ¿Qué es un Token de API?

Es una **cadena de texto especial** que reemplaza tu contraseña. 

- Formato: `pypi-AgEIcHyQIJA...` (texto muy largo)
- **Solo para publicar**, no da acceso a tu cuenta
- Puedes crear varios (uno por proyecto, por CI/CD, etc.)
- Puedes revocar uno sin afectar los otros

### ¿Por qué usar tokens?

| Aspecto | Contraseña | Token |
|--------|-----------|-------|
| Seguridad | ❌ Total acceso | ✅ Acceso limitado |
| Revocación | ❌ Afecta todo | ✅ Solo ese token |
| Expiración | ❌ No expira | ✅ Puedes configurar |
| Riesgo | ❌ Alto si se filtra | ✅ Bajo si se filtra |

---

## Flujo Completo (Sin Contraseña)

### Paso 1: Crear Token en PyPI

```
1. Inicia sesión en https://pypi.org/
2. Tu perfil (arriba) → Account settings
3. API tokens → Add API token
4. Name: "GitHub Actions"
5. Scope: "Entire account"
6. Crear
7. COPIAR el token (aparece solo una vez)
```

**El token se ve así:**
```
pypi-AgEIcHyQIJA2d0...much_longer_text...AAAA
```

### Paso 2: Guardar Token en GitHub Secrets

```
1. Tu repo en GitHub
2. Settings → Secrets and variables → Actions
3. New repository secret
4. Name: PYPI_API_TOKEN
5. Secret: <pega el token de arriba>
6. Add secret
```

**Ahora GitHub tiene el token guardado.**

### Paso 3: GitHub Actions lo Usa Automáticamente

Cuando creas un Release:

```
1. GitHub Actions se ejecuta
2. Lee el token de PYPI_API_TOKEN
3. Lo usa para publicar (SIN PEDIR CONTRASEÑA)
4. Tu paquete aparece en PyPI
```

---

## 🚨 Seguridad: Puntos Clave

### ✅ HACE ESTO:

1. **Usa tokens**, nunca contraseña
2. **No compartas el token** (es como contraseña)
3. **Copia solo una vez** (aparece solo una vez)
4. **Revoca antiguos** si cambian de proyecto

### ❌ NO HAGAS ESTO:

1. ❌ Poner contraseña real en GitHub Secrets
2. ❌ Publicar el token en redes, foros, etc.
3. ❌ Guardar el token en archivos locales
4. ❌ Reutilizar tokens viejos innecesariamente

---

## Si Pierdes el Token

Si olvidaste copiar el token o se perdió:

1. En PyPI → Account settings → API tokens
2. Busca "GitHub Actions" en la lista
3. Haz clic en la papelera (🗑️) para eliminarlo
4. Crea uno nuevo
5. Copia el nuevo
6. Ve a GitHub y actualiza el Secret

---

## Verificar que Funciona

Después de crear el token y el Secret:

1. **Haz un tag y push:**
   ```powershell
   git tag v0.1.0
   git push origin v0.1.0
   ```

2. **Crea Release en GitHub**

3. **Ve a Actions** (en tu repo)
   - Debe haber un workflow "Publish to PyPI"
   - Debe estar en verde ✅

4. **Si ves error:**
   - Haz clic en el workflow
   - Lee los logs
   - Busca "PYPI_API_TOKEN" en el error
   - Si dice "not found" → el Secret no existe

---

## Resumen Rápido

| Pregunta | Respuesta |
|----------|-----------|
| ¿Qué contraseña pongo? | **Ninguna** - Usa el token en vez de contraseña |
| ¿Dónde pongo el token? | En GitHub Secrets como `PYPI_API_TOKEN` |
| ¿Necesito mi contraseña PyPI? | **No** - Solo el token |
| ¿Es seguro? | **Sí** - Los tokens son más seguros que contraseñas |
| ¿Qué si pierde el token? | Crea uno nuevo en PyPI |

---

## Comandos Rápidos

**Crear token en PyPI (manual):**
```
https://pypi.org/ → tu perfil → API tokens → Add
```

**Guardar en GitHub:**
```
Tu repo → Settings → Secrets → New secret
Name: PYPI_API_TOKEN
Value: <el token>
```

**Verificar que funciona:**
```powershell
git tag v0.1.0
git push origin v0.1.0
# Ir a GitHub → Releases → Draft → Publish
```

---

**¿Duda?** Lee la sección "Si pierdes el token" o pregunta. Los tokens son seguros, fáciles y la mejor práctica. 🚀
