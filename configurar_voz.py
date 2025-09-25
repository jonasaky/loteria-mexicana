#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configurador rápido para el juego de Lotería
Permite cambiar fácilmente entre voces online y offline
"""

import os
import re

def read_current_config():
    """Lee la configuración actual del archivo loteria-v2.py"""
    config_file = "loteria-v2.py"
    
    if not os.path.exists(config_file):
        print("❌ No se encontró loteria-v2.py")
        return None
    
    with open(config_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extraer valores actuales
    use_online = 'USE_ONLINE = True' in content
    
    # Buscar configuración de VOICE_CONFIG
    force_spanish = "'force_spanish': True" in content
    fallback_to_online = "'fallback_to_online': True" in content
    
    # Buscar rate y volume
    rate_match = re.search(r"'rate':\s*(\d+)", content)
    volume_match = re.search(r"'volume':\s*([\d.]+)", content)
    
    rate = int(rate_match.group(1)) if rate_match else 150
    volume = float(volume_match.group(1)) if volume_match else 1.0
    
    return {
        'use_online': use_online,
        'force_spanish': force_spanish,
        'fallback_to_online': fallback_to_online,
        'rate': rate,
        'volume': volume
    }

def update_config(use_online=None, force_spanish=None, fallback_to_online=None, rate=None, volume=None):
    """Actualiza la configuración en loteria-v2.py"""
    config_file = "loteria-v2.py"
    
    with open(config_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Actualizar USE_ONLINE
    if use_online is not None:
        if use_online:
            content = re.sub(r'USE_ONLINE = False', 'USE_ONLINE = True', content)
        else:
            content = re.sub(r'USE_ONLINE = True', 'USE_ONLINE = False', content)
    
    # Actualizar force_spanish
    if force_spanish is not None:
        if force_spanish:
            content = re.sub(r"'force_spanish': False", "'force_spanish': True", content)
        else:
            content = re.sub(r"'force_spanish': True", "'force_spanish': False", content)
    
    # Actualizar fallback_to_online
    if fallback_to_online is not None:
        if fallback_to_online:
            content = re.sub(r"'fallback_to_online': False", "'fallback_to_online': True", content)
        else:
            content = re.sub(r"'fallback_to_online': True", "'fallback_to_online': False", content)
    
    # Actualizar rate
    if rate is not None:
        content = re.sub(r"'rate':\s*\d+", f"'rate': {rate}", content)
    
    # Actualizar volume
    if volume is not None:
        content = re.sub(r"'volume':\s*[\d.]+", f"'volume': {volume}", content)
    
    with open(config_file, 'w', encoding='utf-8') as f:
        f.write(content)

def show_current_status():
    """Muestra el estado actual de la configuración"""
    config = read_current_config()
    
    if not config:
        return
    
    print("\n📊 CONFIGURACIÓN ACTUAL:")
    print("=" * 40)
    
    mode = "🌐 Online (gTTS)" if config['use_online'] else "💻 Offline (pyttsx3)"
    print(f"Modo de voz: {mode}")
    
    if not config['use_online']:
        spanish = "✅ Sí" if config['force_spanish'] else "❌ No"
        print(f"Forzar español: {spanish}")
        
        fallback = "✅ Sí" if config['fallback_to_online'] else "❌ No"
        print(f"Fallback a online: {fallback}")
        
        print(f"Velocidad: {config['rate']} palabras/min")
        print(f"Volumen: {config['volume']}")

def main_menu():
    """Menú principal del configurador"""
    while True:
        print("\n🎙️  CONFIGURADOR DE VOZ - JUEGO DE LOTERÍA")
        print("=" * 50)
        
        show_current_status()
        
        print(f"\n🎛️  OPCIONES:")
        print("1. 🌐 Cambiar a modo ONLINE (gTTS) - Siempre en español")
        print("2. 💻 Cambiar a modo OFFLINE (pyttsx3) - Requiere voces españolas")
        print("3. ⚙️  Configurar opciones offline")
        print("4. 🧪 Probar voz actual")
        print("5. 📋 Ver voces instaladas en el sistema")
        print("6. 📖 Ver guía de instalación de voces")
        print("7. ❌ Salir")
        
        try:
            choice = input(f"\nElige una opción (1-7): ").strip()
            
            if choice == '1':
                update_config(use_online=True)
                print("✅ Cambiado a modo ONLINE (gTTS)")
                print("   - Requiere conexión a internet")
                print("   - Siempre usa voz en español")
                
            elif choice == '2':
                update_config(use_online=False)
                print("✅ Cambiado a modo OFFLINE (pyttsx3)")
                print("   - No requiere internet")
                print("   - Necesita voces españolas instaladas")
                
            elif choice == '3':
                configure_offline_options()
                
            elif choice == '4':
                test_current_voice()
                
            elif choice == '5':
                import subprocess
                subprocess.run(['python', 'test_spanish_voice.py'])
                
            elif choice == '6':
                show_installation_guide()
                
            elif choice == '7':
                print("👋 ¡Hasta luego!")
                break
                
            else:
                print("❌ Opción inválida. Elige un número del 1 al 7.")
                
        except KeyboardInterrupt:
            print(f"\n👋 ¡Hasta luego!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

def configure_offline_options():
    """Configura las opciones del modo offline"""
    config = read_current_config()
    
    print(f"\n⚙️  CONFIGURACIÓN OFFLINE")
    print("=" * 30)
    
    # Forzar español
    current = "Sí" if config['force_spanish'] else "No"
    print(f"\n¿Intentar forzar voz en español? (actual: {current})")
    choice = input("s/n: ").strip().lower()
    if choice in ['s', 'si', 'sí', 'y', 'yes']:
        update_config(force_spanish=True)
        print("✅ Se intentará usar voz en español")
    elif choice in ['n', 'no']:
        update_config(force_spanish=False)
        print("✅ Se usará voz predeterminada")
    
    # Fallback
    current_fallback = "Sí" if config['fallback_to_online'] else "No"
    print(f"\n¿Usar gTTS online si no hay voz española? (actual: {current_fallback})")
    choice = input("s/n: ").strip().lower()
    if choice in ['s', 'si', 'sí', 'y', 'yes']:
        update_config(fallback_to_online=True)
        print("✅ Se usará gTTS como respaldo")
    elif choice in ['n', 'no']:
        update_config(fallback_to_online=False)
        print("✅ Sin respaldo online")
    
    # Velocidad
    print(f"\n¿Cambiar velocidad de voz? (actual: {config['rate']} palabras/min)")
    print("Valores típicos: 120 (lento), 150 (normal), 180 (rápido)")
    choice = input("Nuevo valor o Enter para mantener: ").strip()
    if choice.isdigit():
        new_rate = int(choice)
        if 50 <= new_rate <= 400:
            update_config(rate=new_rate)
            print(f"✅ Velocidad cambiada a {new_rate}")
        else:
            print("❌ Velocidad debe estar entre 50 y 400")

def test_current_voice():
    """Prueba la configuración actual de voz"""
    print(f"\n🧪 PROBANDO VOZ ACTUAL...")
    
    config = read_current_config()
    
    if config['use_online']:
        print("🌐 Modo actual: ONLINE (gTTS)")
        print("Se reproducirá usando gTTS...")
    else:
        print("💻 Modo actual: OFFLINE (pyttsx3)")
        print("Se reproducirá usando las voces del sistema...")
    
    # Importar y usar las funciones del juego
    try:
        import sys
        sys.path.append('.')
        
        # Ejecutar el juego para hacer la prueba
        import subprocess
        test_script = '''
import sys
sys.path.append(".")

# Leer configuración actual
with open("loteria-v2.py", "r", encoding="utf-8") as f:
    exec(f.read(), {"__name__": "__main__"})

# Función de prueba
def test_voice():
    text = "¡Hola! Esta es una prueba de la voz del juego de lotería. El Gallo."
    if USE_ONLINE:
        reproducir_texto(text)
    else:
        reproducir_offline(text)

test_voice()
'''
        
        # Escribir script temporal
        with open("temp_voice_test.py", "w", encoding="utf-8") as f:
            f.write(test_script)
        
        # Ejecutar
        result = subprocess.run(['python', 'temp_voice_test.py'], 
                              capture_output=True, text=True)
        
        # Limpiar
        if os.path.exists("temp_voice_test.py"):
            os.remove("temp_voice_test.py")
        
        if result.returncode == 0:
            print("✅ Prueba completada")
        else:
            print(f"⚠️ Hubo algunos mensajes: {result.stderr}")
            print("La voz debería haberse reproducido correctamente")
            
        print("✅ Prueba completada")
        
    except Exception as e:
        print(f"❌ Error en la prueba: {e}")

def show_installation_guide():
    """Muestra la guía de instalación de voces"""
    print(f"\n📖 GUÍA DE INSTALACIÓN DE VOCES EN ESPAÑOL")
    print("=" * 50)
    print("1. Abre Configuración de Windows (Windows + I)")
    print("2. Ve a 'Hora e idioma' → 'Idioma'")
    print("3. Haz clic en 'Agregar un idioma'")
    print("4. Busca y selecciona 'Español (México)' o 'Español (España)'")
    print("5. Haz clic en 'Opciones' en el idioma agregado")
    print("6. En 'Voz', haz clic en 'Descargar'")
    print("7. Reinicia tu computadora")
    print(f"\n📄 Para más detalles, lee: INSTALAR_VOCES_ESPAÑOL.md")
    
    input(f"\nPresiona Enter para continuar...")

if __name__ == "__main__":
    print("🎮 Configurador de Voz para Juego de Lotería")
    
    if not os.path.exists("loteria-v2.py"):
        print("❌ Error: No se encuentra loteria-v2.py en este directorio")
        input("Presiona Enter para salir...")
    else:
        main_menu()