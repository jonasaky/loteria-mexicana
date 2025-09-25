#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para generar ejecutable de Lotería con PyInstaller
Incluye todas las dependencias y recursos necesarios
"""

import os
import subprocess
import sys

def build_executable():
    """Construye el ejecutable usando PyInstaller con configuración optimizada"""
    
    print("🔨 CONSTRUYENDO EJECUTABLE DE LOTERÍA...")
    print("=" * 50)
    
    # Verificar que los directorios de recursos existen
    if not os.path.exists("images"):
        print("❌ ERROR: Directorio 'images' no encontrado")
        return False
    
    if not os.path.exists("sounds"):
        print("❌ ERROR: Directorio 'sounds' no encontrado")
        return False
    
    # Contar recursos
    images = [f for f in os.listdir("images") if f.endswith('.jpg')]
    sounds = [f for f in os.listdir("sounds") if f.endswith(('.wav', '.mp3'))]
    
    print(f"📁 Imágenes encontradas: {len(images)}")
    print(f"🔊 Sonidos encontrados: {len(sounds)}")
    
    # Comando PyInstaller mejorado - usar ruta completa
    pyinstaller_path = r'C:/Users/Jonas.Garcia/Documents/loteria/.venv/Scripts/pyinstaller.exe'
    cmd = [
        pyinstaller_path,
        '--onefile',                    # Un solo archivo ejecutable
        '--windowed',                   # Sin ventana de consola
        '--add-data', 'images;images',  # Incluir directorio de imágenes
        '--add-data', 'sounds;sounds',  # Incluir directorio de sonidos
        '--hidden-import', 'playsound', # Importación oculta para playsound
        '--hidden-import', 'pyttsx3',   # Importación oculta para pyttsx3
        '--hidden-import', 'gtts',      # Importación oculta para gTTS
        '--hidden-import', 'PIL',       # Importación oculta para PIL
        '--hidden-import', 'PIL.Image', # Específico para PIL.Image
        '--hidden-import', 'PIL.ImageTk', # Específico para PIL.ImageTk
        '--clean',                      # Limpiar cache antes de construir
        '--name', 'Loteria_Mexicana',   # Nombre del ejecutable
        'loteria-v2.py'                 # Archivo principal
    ]
    
    print("🚀 Ejecutando PyInstaller...")
    print("Comando:", ' '.join(cmd))
    print("-" * 50)
    
    try:
        # Ejecutar PyInstaller
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ ¡CONSTRUCCIÓN EXITOSA!")
            print("📦 Ejecutable generado en: dist/Loteria_Mexicana.exe")
            
            # Verificar que el archivo fue creado
            exe_path = "dist/Loteria_Mexicana.exe"
            if os.path.exists(exe_path):
                size_mb = os.path.getsize(exe_path) / (1024 * 1024)
                print(f"📊 Tamaño del ejecutable: {size_mb:.2f} MB")
            
            print("\n🎯 INSTRUCCIONES:")
            print("1. El ejecutable está en la carpeta 'dist'")
            print("2. Puedes mover 'Loteria_Mexicana.exe' a cualquier carpeta")
            print("3. No necesita instalación, solo ejecutar")
            
            return True
            
        else:
            print("❌ ERROR EN LA CONSTRUCCIÓN:")
            print("STDOUT:", result.stdout)
            print("STDERR:", result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Error ejecutando PyInstaller: {e}")
        return False

def verify_dependencies():
    """Verifica que todas las dependencias estén instaladas"""
    print("🔍 VERIFICANDO DEPENDENCIAS...")
    
    # Paquetes con nombres de import diferentes al nombre de instalación
    import_packages = [
        ('PyInstaller', 'pyinstaller'),
        ('PIL', 'pillow'),
        ('playsound', 'playsound'), 
        ('pyttsx3', 'pyttsx3'),
        ('gtts', 'gtts')
    ]
    
    missing = []
    
    for import_name, install_name in import_packages:
        try:
            __import__(import_name)
            print(f"✅ {install_name}")
        except ImportError:
            print(f"❌ {install_name} - FALTANTE")
            missing.append(install_name)
    
    if missing:
        print(f"\n⚠️ DEPENDENCIAS FALTANTES: {', '.join(missing)}")
        print("Instala con: pip install " + ' '.join(missing))
        return False
    
    print("✅ Todas las dependencias están instaladas")
    return True

def main():
    """Función principal"""
    print("🎮 GENERADOR DE EJECUTABLE - LOTERÍA MEXICANA")
    print("=" * 60)
    
    # Verificar dependencias
    if not verify_dependencies():
        return
    
    print()
    
    # Construir ejecutable
    if build_executable():
        print("\n🎉 ¡PROCESO COMPLETADO EXITOSAMENTE!")
        
        # Preguntar si quiere ejecutar el resultado
        try:
            response = input("\n¿Quieres probar el ejecutable ahora? (s/n): ").lower()
            if response in ['s', 'si', 'sí', 'y', 'yes']:
                print("🚀 Ejecutando...")
                subprocess.run(["dist/Loteria_Mexicana.exe"])
        except KeyboardInterrupt:
            print("\n👋 ¡Hasta luego!")
    else:
        print("\n💥 Hubo errores en la construcción")
        print("Revisa los mensajes de error arriba")

if __name__ == "__main__":
    main()