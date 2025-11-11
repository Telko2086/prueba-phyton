import sys
from pathlib import Path

# Añadir src al path para que pytest encuentre el paquete cuando se ejecuta desde la raíz del proyecto
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from prueba_python.greet import greet, welcome


def test_greet_default():
    assert greet() == "Hola, mundo!"


def test_greet_name():
    assert greet("Andrés") == "Hola, Andrés!"


def test_welcome_default():
    result = welcome()
    assert "Hola, Usuario!" in result
    assert "🎉 Bienvenido a prueba-python v0.1.0" in result


def test_welcome_name():
    result = welcome("GitHub")
    assert "Hola, GitHub!" in result
    assert "🎉 Bienvenido a prueba-python v0.1.0" in result
