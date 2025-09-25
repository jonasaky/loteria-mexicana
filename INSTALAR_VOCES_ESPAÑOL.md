# Guía para Instalar Voces en Español en Windows

## 🎯 PROBLEMA IDENTIFICADO
Tu sistema Windows solo tiene voces en inglés:
- Microsoft David Desktop - English (United States)
- Microsoft Zira Desktop - English (United States)

## 🛠️ SOLUCIÓN: Instalar Voces en Español

### Método 1: Windows Settings (Recomendado)

1. **Abrir Configuración de Windows:**
   - Presiona `Windows + I`
   - O busca "Configuración" en el menú Inicio

2. **Navegar a Idioma:**
   - Haz clic en "Hora e idioma" (Time & Language)
   - Selecciona "Idioma" (Language) en el menú izquierdo

3. **Agregar Español:**
   - Haz clic en "Agregar un idioma" (Add a language)
   - Busca "Español" o "Spanish"
   - Selecciona la variante que prefieras:
     - **Español (México)** - Recomendado para lotería mexicana
     - **Español (España)**
     - **Español (Argentina, Colombia, etc.)**

4. **Instalar Funciones de Voz:**
   - Después de agregar el idioma, haz clic en él
   - Selecciona "Opciones" (Options)
   - En "Voz" (Speech), haz clic en "Descargar" (Download)

5. **Reiniciar:**
   - Reinicia tu computadora para que las voces se activen

### Método 2: Panel de Control Clásico

1. **Abrir Panel de Control:**
   - Presiona `Windows + R`
   - Escribe `control` y presiona Enter

2. **Buscar "Voz":**
   - En la barra de búsqueda, escribe "voz" o "speech"
   - Haz clic en "Voz" (Speech)

3. **Pestaña Síntesis de Voz:**
   - Selecciona la pestaña "Text to Speech"
   - Si hay voces en español, aparecerán en la lista

### Método 3: Microsoft Store (Alternativo)

1. Abre Microsoft Store
2. Busca "Spanish voice" o "voz española"
3. Instala paquetes adicionales de voz si están disponibles

## 🧪 VERIFICAR INSTALACIÓN

Después de instalar voces en español, ejecuta:
```bash
python test_spanish_voice.py
```

## 🔧 CONFIGURACIÓN TEMPORAL (Mientras instalas voces)

Si necesitas una solución inmediata, puedes usar gTTS (online) que ya tienes configurado:

1. En tu juego, cambia la variable `USE_ONLINE` a `True`
2. O modifica la función para usar gTTS en lugar de pyttsx3

## 📝 VOCES COMUNES EN ESPAÑOL QUE SE PUEDEN INSTALAR:

- **Microsoft Helena Desktop** (Español - España)
- **Microsoft Sabina Desktop** (Español - México)
- **Microsoft Raul Desktop** (Español - México)
- **Microsoft Pablo Desktop** (Español - España)

## ⚠️ NOTA IMPORTANTE:

Las voces disponibles dependen de:
- Tu versión de Windows (Windows 10/11 tienen más opciones)
- Tu región configurada
- Los paquetes de idioma instalados

## 🚀 SIGUIENTE PASO:

1. Instala las voces en español usando uno de los métodos anteriores
2. Reinicia tu computadora
3. Ejecuta `python test_spanish_voice.py` para verificar
4. Tu juego automáticamente detectará y usará la voz en español