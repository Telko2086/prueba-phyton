from typing import Any


def greet(name: str = "mundo") -> str:
    """Devuelve un saludo simple.

    Args:
        name: nombre a saludar.

    Returns:
        Saludo en español.
    """
    return f"Hola, {name}!"


def welcome(name: str = "Usuario") -> str:
    """Devuelve un mensaje de bienvenida completo.

    Args:
        name: nombre del usuario a saludar.

    Returns:
        Mensaje de bienvenida detallado.
    """
    greeting = greet(name)
    message = f"{greeting}\n🎉 Bienvenido a prueba-python v0.1.0"
    return message


def main() -> None:
    """Función principal que muestra bienvenida interactiva."""
    print("\n" + "=" * 50)
    print("  PRUEBA-PYTHON: Ejemplo de Bienvenida")
    print("=" * 50 + "\n")
    
    # Saludo por defecto
    print("📝 Saludo por defecto:")
    print(f"  {greet()}\n")
    
    # Ejemplos con nombres
    names = ["Andrés", "María", "GitHub"]
    for name in names:
        print(f"👋 Saludando a {name}:")
        print(f"  {greet(name)}")
    
    print()
    
    # Bienvenida completa
    print("🌟 Mensaje de bienvenida completo:")
    print(welcome("Desarrollador"))
    print()
    
    print("=" * 50)
    print("✅ ¡Ejemplo completado correctamente!")
    print("=" * 50 + "\n")
