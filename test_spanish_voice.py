#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test script para verificar y configurar voces en español con pyttsx3
"""

import pyttsx3

def list_all_voices():
    """Lista todas las voces disponibles en el sistema."""
    print("=== TODAS LAS VOCES DISPONIBLES ===")
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        
        for i, voice in enumerate(voices):
            name = getattr(voice, 'name', 'Sin nombre')
            voice_id = voice.id
            languages = getattr(voice, 'languages', ['Desconocido'])
            
            print(f"\n{i + 1}. {name}")
            print(f"   ID: {voice_id}")
            print(f"   Idiomas: {languages}")
            
            # Marcar si parece ser español
            voice_info = (name + ' ' + voice_id).lower()
            spanish_keywords = ['spanish', 'español', 'es-', 'mexico', 'spain', 'helena', 'sabina', 'raul']
            is_spanish = any(keyword in voice_info for keyword in spanish_keywords)
            if is_spanish:
                print("   *** POSIBLE VOZ EN ESPAÑOL ***")
        
        engine.stop()
        return voices
        
    except Exception as e:
        print(f"Error al listar voces: {e}")
        return []

def test_spanish_voice(voice_id, voice_name):
    """Prueba una voz específica."""
    print(f"\n=== PROBANDO: {voice_name} ===")
    try:
        engine = pyttsx3.init()
        engine.setProperty('voice', voice_id)
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 1.0)
        
        test_text = "¡Hola! Esta es una prueba de la voz en español. El Gallo, La Dama, El Catrín."
        print(f"Texto de prueba: {test_text}")
        
        engine.say(test_text)
        engine.runAndWait()
        engine.stop()
        
        return True
        
    except Exception as e:
        print(f"Error al probar voz: {e}")
        return False

def find_best_spanish_voice():
    """Encuentra la mejor voz en español disponible."""
    print("\n=== BUSCANDO VOCES EN ESPAÑOL ===")
    
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        
        # Criterios de búsqueda ordenados por prioridad
        spanish_patterns = [
            # Voces mexicanas (ideales para lotería)
            ['mexico', 'mexican', 'sabina', 'raul'],
            # Voces de España
            ['spain', 'helena', 'spanish'],
            # Voces generales en español
            ['es-', 'español', 'espanol']
        ]
        
        best_voices = []
        
        for priority, patterns in enumerate(spanish_patterns):
            for voice in voices:
                voice_info = (voice.id + ' ' + getattr(voice, 'name', '')).lower()
                
                for pattern in patterns:
                    if pattern in voice_info:
                        best_voices.append((priority, voice))
                        break
        
        engine.stop()
        
        # Ordenar por prioridad
        best_voices.sort(key=lambda x: x[0])
        
        if best_voices:
            print(f"\nEncontradas {len(best_voices)} voces en español:")
            for i, (priority, voice) in enumerate(best_voices):
                name = getattr(voice, 'name', 'Sin nombre')
                print(f"{i + 1}. {name} (ID: {voice.id})")
            
            return [voice for _, voice in best_voices]
        else:
            print("No se encontraron voces en español.")
            return []
            
    except Exception as e:
        print(f"Error al buscar voces: {e}")
        return []

def interactive_voice_test():
    """Permite al usuario probar diferentes voces interactivamente."""
    print("\n" + "="*50)
    print("CONFIGURACIÓN INTERACTIVA DE VOZ ESPAÑOLA")
    print("="*50)
    
    # Listar todas las voces
    voices = list_all_voices()
    
    if not voices:
        print("No se pudieron cargar las voces del sistema.")
        return
    
    # Buscar voces en español automáticamente
    spanish_voices = find_best_spanish_voice()
    
    if spanish_voices:
        print(f"\n¿Quieres probar la voz española recomendada?")
        recommended = spanish_voices[0]
        recommended_name = getattr(recommended, 'name', 'Sin nombre')
        print(f"Voz recomendada: {recommended_name}")
        
        choice = input("Presiona Enter para probar, o 'n' para ver todas las opciones: ").strip().lower()
        
        if choice != 'n':
            if test_spanish_voice(recommended.id, recommended_name):
                print(f"\n✅ Voz configurada correctamente!")
                print(f"Para usar esta voz en tu juego, asegúrate de que el código busque: {recommended.id}")
                return recommended.id
    
    # Opción manual
    print(f"\n=== SELECCIÓN MANUAL ===")
    print("Ingresa el número de la voz que quieres probar (1-{len(voices)}):")
    
    try:
        choice = input("Número de voz (o 'q' para salir): ").strip()
        if choice.lower() == 'q':
            return None
            
        voice_index = int(choice) - 1
        if 0 <= voice_index < len(voices):
            selected_voice = voices[voice_index]
            voice_name = getattr(selected_voice, 'name', 'Sin nombre')
            
            if test_spanish_voice(selected_voice.id, voice_name):
                print(f"\n✅ Voz seleccionada: {voice_name}")
                return selected_voice.id
        else:
            print("Número inválido.")
            
    except ValueError:
        print("Por favor ingresa un número válido.")
    
    return None

if __name__ == "__main__":
    print("🎙️  CONFIGURADOR DE VOZ EN ESPAÑOL PARA LOTERÍA")
    print("=" * 60)
    
    # Ejecutar configuración interactiva
    selected_voice_id = interactive_voice_test()
    
    if selected_voice_id:
        print(f"\n🎉 ¡Configuración completada!")
        print(f"ID de voz seleccionada: {selected_voice_id}")
        print(f"\nEsta voz será utilizada automáticamente por tu juego de lotería.")
    else:
        print(f"\n❌ No se seleccionó ninguna voz.")
        print("Tu juego usará la voz predeterminada del sistema.")
    
    input("\nPresiona Enter para salir...")