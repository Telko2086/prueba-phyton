#!/usr/bin/env python3
"""
Script interactivo para conectar prueba-python a GitHub y publicar en PyPI
"""

import subprocess
import sys
from pathlib import Path


def run_cmd(cmd, description=""):
    """Ejecutar comando y mostrar resultado."""
    if description:
        print(f"\n📌 {description}")
    print(f"  $ {cmd}")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            if result.stdout:
                print(f"  ✅ {result.stdout.strip()}")
            return True
        else:
            print(f"  ❌ Error: {result.stderr.strip()}")
            return False
    except Exception as e:
        print(f"  ❌ Excepción: {e}")
        return False


def main():
    print("\n" + "=" * 60)
    print("  🚀 SETUP: Conectar GitHub + Publicar en PyPI")
    print("=" * 60)
    
    print("\n📖 Instrucciones paso a paso:\n")
    
    print("1️⃣  CREAR REPOSITORIO EN GITHUB")
    print("   a) Ve a https://github.com/new")
    print("   b) Nombre: prueba-python")
    print("   c) Descripción: Proyecto de ejemplo creado por el asistente")
    print("   d) Selecciona Public")
    print("   e) NO marques 'Initialize this repository with a README'")
    print("   f) Click en 'Create repository'")
    print("   g) Copia la URL HTTPS (ej: https://github.com/tu-usuario/prueba-python.git)")
    
    repo_url = input("\n📋 Pega aquí la URL HTTPS de tu repositorio (o presiona Enter para omitir): ").strip()
    
    if not repo_url:
        print("⏭️  Omitido. Puedes hacerlo después manualmente.")
        return
    
    print("\n2️⃣  CONECTANDO A GITHUB...")
    
    # Conectar remoto
    if run_cmd(f"git remote add origin {repo_url}", "Añadiendo remoto 'origin'"):
        run_cmd("git branch -M main", "Renombrando rama a 'main'")
        if run_cmd("git push -u origin main", "Subiendo código a GitHub"):
            print("\n✅ ¡Código subido a GitHub exitosamente!")
        else:
            print("\n⚠️  Error al subir. Verifica tus credenciales.")
            print("   Opción: Usa Personal Access Token en lugar de contraseña")
            print("   https://github.com/settings/tokens")
            return
    
    print("\n3️⃣  CONFIGURAR PyPI TOKEN EN GITHUB SECRETS")
    print("   a) Ve a https://pypi.org/manage/account/tokens/")
    print("   b) Haz clic en 'Create token'")
    print("   c) Nombre: 'GitHub Actions'")
    print("   d) Scope: 'Entire account'")
    print("   e) Copia el token (aparecerá una sola vez)")
    
    token_input = input("\n📋 ¿Ya tienes el token de PyPI? (s/n): ").strip().lower()
    
    if token_input == 's':
        print("   f) Ve a: https://github.com/tu-usuario/prueba-python/settings/secrets/actions")
        print("   g) Click en 'New repository secret'")
        print("   h) Name: PYPI_API_TOKEN")
        print("   i) Secret: Pega el token de PyPI")
        print("   j) Click en 'Add secret'")
        print("\n✅ Token configurado en GitHub Secrets")
    else:
        print("   ⏭️  Hazlo cuando estés listo.")
    
    print("\n4️⃣  CREAR PRIMERA RELEASE")
    print("   Opción A (Automático):")
    
    create_tag = input("   ¿Crear tag v0.1.0 y subir a GitHub? (s/n): ").strip().lower()
    
    if create_tag == 's':
        if run_cmd("git tag v0.1.0", "Creando tag v0.1.0"):
            if run_cmd("git push origin v0.1.0", "Subiendo tag a GitHub"):
                print("\n✅ Tag subido. Ahora crea la release en GitHub UI:")
                print("   https://github.com/tu-usuario/prueba-python/releases/new")
                print("   - Choose tag: v0.1.0")
                print("   - Title: Version 0.1.0")
                print("   - Publish release")
                print("\n🔄 GitHub Actions se ejecutará automáticamente")
                print("   → Publicará en PyPI en ~2-5 minutos")
            else:
                print("\n❌ Error al subir tag")
    
    print("\n" + "=" * 60)
    print("  ✅ SETUP COMPLETADO")
    print("=" * 60)
    print("\n📚 Lee GITHUB_SETUP.md para más detalles")
    print("🔗 Verificar publicación: https://pypi.org/project/prueba-python/")
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Cancelado por el usuario")
        sys.exit(1)
