import random
import os
import sys
import tempfile
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from gtts import gTTS
import playsound
import pyttsx3
import threading
import pygame

# ---------- Lista de cartas ----------
cartas = [
"El Gallo", "El Diablito", "La Dama", "El Catrín", "El Paraguas",
"La Sirena", "La Escalera", "La Botella", "El Barril", "El Árbol",
"El Melón", "El Valiente", "El Gorrito", "La Muerte", "La Pera",
"La Bandera", "El Bandolón", "El Violoncello", "La Garza", "El Pájaro",
"La Mano", "La Bota", "La Luna", "El Cotorro", "El Borracho",
"El Negrito", "El Corazón", "La Sandía", "El Tambor", "El Camarón",
"Las Jaras", "El Músico", "La Araña", "El Soldado", "La Estrella",
"El Cazo", "El Mundo", "El Apache", "El Nopal", "El Alacrán",
"La Rosa", "La Calavera", "La Campana", "El Cantarito", "El Venado", 
"El Sol", "La Corona", "La Chalupa", "El Pino", "El Pescado", 
"La Palma", "La Maceta", "El Arpa", "La Rana"
]

# ---------- Funciones para manejar recursos (PyInstaller compatible) ----------
def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    
    return os.path.join(base_path, relative_path)

# Rutas para recursos (PyInstaller compatible)
IMG_DIR = resource_path("images")
AUDIO_DIR = resource_path("sounds")

# Lista para rastrear cartas ya seleccionadas
cartas_usadas = []

CUT_SOUND = os.path.join(AUDIO_DIR, "cut.wav")
BG_MUSIC = os.path.join(AUDIO_DIR, "bg_loop.mp3")

# ---------- Configuración de Audio ----------
USE_ONLINE = True  # True = gTTS (requiere internet), False = pyttsx3 (offline)

# ---------- Audio Configuration ----------
USE_AUDIO_FILES = True  # True = usar archivo de audio, False = usar pyttsx3

# Configuración específica de voz
VOICE_CONFIG = {
    'rate': 150,        # Velocidad de habla (palabras por minuto)
    'volume': 1.0,      # Volumen (0.0 a 1.0)
    'force_spanish': True,  # Intentar forzar voz en español
    'fallback_to_online': True,  # Si no hay voz español offline, usar gTTS
}

# ---------- Funciones auxiliares ----------
def verificar_recursos():
    """Verifica que los recursos necesarios estén disponibles"""
    print("🔍 VERIFICANDO RECURSOS...")
    print(f"🏠 Directorio base: {os.path.abspath('.')}")
    
    # Mostrar información de PyInstaller si está disponible
    if hasattr(sys, '_MEIPASS'):
        print(f"🔧 PyInstaller detectado - Directorio temporal: {sys._MEIPASS}")
    else:
        print("🔧 Ejecutándose en modo desarrollo")
    
    recursos_ok = True
    
    # Verificar directorio de imágenes
    print(f"\n📁 Directorio de imágenes: {IMG_DIR}")
    if os.path.exists(IMG_DIR):
        try:
            files = os.listdir(IMG_DIR)
            images = [f for f in files if f.endswith('.jpg')]
            print(f"✅ Directorio de imágenes existe con {len(images)} archivos .jpg")
            
            # Mostrar algunas imágenes encontradas
            if images:
                print(f"   Ejemplos: {', '.join(images[:3])}" + ("..." if len(images) > 3 else ""))
            else:
                print("⚠️ No se encontraron archivos .jpg en el directorio")
                recursos_ok = False
        except Exception as e:
            print(f"❌ Error accediendo al directorio de imágenes: {e}")
            recursos_ok = False
    else:
        print(f"❌ Directorio de imágenes NO existe")
        recursos_ok = False
    
    # Verificar directorio de sonidos
    print(f"\n🔊 Directorio de sonidos: {AUDIO_DIR}")
    if os.path.exists(AUDIO_DIR):
        try:
            files = os.listdir(AUDIO_DIR)
            sounds = [f for f in files if f.endswith(('.wav', '.mp3'))]
            print(f"✅ Directorio de sonidos existe con {len(sounds)} archivos de audio")
            
            # Verificar archivos específicos
            if os.path.exists(CUT_SOUND):
                print(f"✅ Archivo de sonido 'cut.wav' encontrado")
            else:
                print(f"⚠️ Archivo 'cut.wav' no encontrado en {CUT_SOUND}")
            
            if os.path.exists(BG_MUSIC):
                print(f"✅ Música de fondo 'bg_loop.mp3' encontrada")
            else:
                print(f"⚠️ Música de fondo 'bg_loop.mp3' no encontrada en {BG_MUSIC}")
                
        except Exception as e:
            print(f"❌ Error accediendo al directorio de sonidos: {e}")
            recursos_ok = False
    else:
        print(f"❌ Directorio de sonidos NO existe")
        recursos_ok = False
    
    # Verificar algunas imágenes específicas
    print(f"\n🖼️ Verificando imágenes específicas...")
    sample_cards = ["el_gallo", "la_dama", "el_catrin", "el_diablito", "la_sirena"]
    for card in sample_cards[:3]:  # Solo verificar las primeras 3
        img_path = os.path.join(IMG_DIR, f"{card}.jpg")
        if os.path.exists(img_path):
            print(f"✅ {card}.jpg encontrada")
        else:
            print(f"❌ {card}.jpg NO encontrada")
            recursos_ok = False
    
    print(f"\n{'✅ RECURSOS OK' if recursos_ok else '❌ FALTAN RECURSOS'}")
    return recursos_ok

def escoger_carta():
    """Devuelve una tupla (nombre, ruta_imagen_o_None) o None si ya se usaron todas."""
    # Verificar si ya se usaron todas las cartas
    if len(cartas_usadas) >= len(cartas):
        return None, None
    
    # Crear lista de cartas disponibles (no usadas)
    cartas_disponibles = [carta for carta in cartas if carta not in cartas_usadas]
    
    # Escoger una carta aleatoria de las disponibles
    nombre = random.choice(cartas_disponibles)
    
    # nombre = cartas_disponibles[19]  # Para pruebas    
    
    # Agregar a la lista de cartas usadas
    cartas_usadas.append(nombre)
    
    # Reemplazar vocales acentuadas por no acentuadas para el nombre de archivo
    reemplazos = {'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u', 'Á': 'A', 'É': 'E', 'Í': 'I', 'Ó': 'O', 'Ú': 'U'}
    nombre_without_accents = ''.join(reemplazos.get(c, c) for c in nombre.title())
    # Normalizamos el nombre para buscar la imagen (ej.: "El Gallo" → "el_gallo.jpg")
    filename = nombre_without_accents.replace(" ", "_") + ".jpg"
    path = os.path.join(IMG_DIR, filename)
    
    print(f"🔍 Buscando imagen: {filename}")
    print(f"📁 Ruta completa: {path}")
    
    if os.path.isfile(path):
        print(f"✅ Imagen encontrada: {filename}")
        return nombre, path
    else:
        print(f"❌ Imagen no encontrada: {filename}")
        print(f"📂 Directorio de imágenes: {IMG_DIR}")
        if os.path.exists(IMG_DIR):
            print(f"📂 Archivos en {IMG_DIR}:")
            for f in os.listdir(IMG_DIR):
                if f.endswith('.jpg'):
                    print(f"  - {f}")
        else:
            print(f"❌ Directorio de imágenes no existe: {IMG_DIR}")
        return nombre, None
    
def reproducir_corte():
    """Reproduce el sonido de corte de carta."""
    try:
        if os.path.isfile(CUT_SOUND):
            playsound.playsound(CUT_SOUND, True)
            print(f"✅ Sonido reproducido: {CUT_SOUND}")
        else:
            print(f"❌ Archivo de sonido no encontrado: {CUT_SOUND}")
            print(f"📁 Buscando en directorio: {AUDIO_DIR}")
            if os.path.exists(AUDIO_DIR):
                print(f"📂 Archivos en {AUDIO_DIR}:")
                for f in os.listdir(AUDIO_DIR):
                    print(f"  - {f}")
            else:
                print(f"❌ Directorio de audio no existe: {AUDIO_DIR}")
    except Exception as e:
        print(f"❌ Error al reproducir sonido de corte: {e}")

def get_spanish_voice():
    """Encuentra y devuelve una voz en español disponible en el sistema."""
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        
        # Lista de identificadores comunes para voces en español
        spanish_identifiers = [
            'spanish', 'español', 'es-', 'mexico', 'mexican', 'spain', 
            'helena', 'sabina', 'raul', 'pablo sabina', 'microsoft helena',
            'microsoft sabina', 'vocalizer expressive'
        ]
        
        # Buscar voces que contengan identificadores en español
        spanish_voices = []
        for voice in voices:
            voice_id = voice.id.lower()
            voice_name = voice.name.lower() if hasattr(voice, 'name') else ''
            
            for identifier in spanish_identifiers:
                if identifier in voice_id or identifier in voice_name:
                    spanish_voices.append(voice)
                    break
        
        engine.stop()
        
        if spanish_voices:
            # Preferir voces mexicanas o de España
            for voice in spanish_voices:
                voice_info = (voice.id + ' ' + getattr(voice, 'name', '')).lower()
                if any(country in voice_info for country in ['mexico', 'mexican', 'spain', 'helena', 'sabina']):
                    print(f"Usando voz en español: {voice.name if hasattr(voice, 'name') else voice.id}")
                    return voice.id
            
            # Si no hay preferida, usar la primera voz española encontrada
            print(f"Usando voz en español: {spanish_voices[0].name if hasattr(spanish_voices[0], 'name') else spanish_voices[0].id}")
            return spanish_voices[0].id
        
        # Si no se encuentra voz española, mostrar voces disponibles
        print("No se encontró voz en español. Voces disponibles:")
        for i, voice in enumerate(voices):
            print(f"{i}: {voice.name if hasattr(voice, 'name') else 'Sin nombre'} - ID: {voice.id}")
        
        return None
        
    except Exception as e:
        print(f"Error al buscar voces: {e}")
        return None

def reproducir_offline(texto):
    """Reproduce el texto usando pyttsx3 (offline) con voz en español."""    
    try:
        local_engine = pyttsx3.init()
        
        # Configurar voz en español
        spanish_voice_id = get_spanish_voice()
        
        if spanish_voice_id and VOICE_CONFIG['force_spanish']:
            local_engine.setProperty('voice', spanish_voice_id)
            print(f"✅ Usando voz en español")
        else:
            if VOICE_CONFIG['force_spanish']:
                print("⚠️ No se encontró voz en español en el sistema")
                
                # Si está configurado el fallback y no hay voz española, usar gTTS
                if VOICE_CONFIG['fallback_to_online']:
                    print("🌐 Cambiando a gTTS (online) para obtener voz en español...")
                    local_engine.stop()
                    # Llamar a la función de gTTS
                    reproducir_texto(texto, idioma="es")
                    return
                else:
                    print("⚠️ Continuando con voz en inglés (para cambiar a español online, modifica VOICE_CONFIG)")
        
        # Configurar velocidad y volumen desde la configuración
        local_engine.setProperty("rate", VOICE_CONFIG['rate'])
        local_engine.setProperty("volume", VOICE_CONFIG['volume'])
        
        # Reproducir texto
        local_engine.say(texto)
        local_engine.runAndWait()
        local_engine.stop()
        
    except Exception as e:
        print(f"❌ Error en reproducción offline: {e}")
        
        # Fallback inteligente
        if VOICE_CONFIG['fallback_to_online']:
            print("🌐 Intentando fallback a gTTS...")
            try:
                reproducir_texto(texto, idioma="es")
            except Exception as fallback_error:
                print(f"❌ Fallback también falló: {fallback_error}")
                print(f"📝 Texto: {texto}")
        else:
            print(f"📝 Texto a reproducir: {texto}")

def reproducir_texto(texto, idioma="es"):
    """Crea un MP3 temporal y lo reproduce con velocidad controlada."""
    if USE_AUDIO_FILES:
        # Aquí podrías implementar la lógica para usar un archivo de audio pregrabado
        reemplazos = {'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u', 'Á': 'A', 'É': 'E', 'Í': 'I', 'Ó': 'O', 'Ú': 'U', 'ñ': 'n'}
        nombre_without_accents = ''.join(reemplazos.get(c, c) for c in texto.title())
        filename = nombre_without_accents.replace(" ", "_") + ".mp3"
        path = os.path.join(AUDIO_DIR, filename)
        reproducir_mp3(path)
    else:
        # Usar gTTS con parámetro slow=False para velocidad más rápida
        tts = gTTS(text=texto, lang=idioma, slow=False)
        tmp_file = "tmp_carta.mp3"
        tts.save(tmp_file)
        playsound.playsound(tmp_file, False) # no bloqueante
        os.remove(tmp_file)

def reproducir_mp3(ruta_archivo):
    """Reproduce un archivo MP3 dado."""
    playsound.playsound(ruta_archivo, False)  # no bloqueante

def reproducir_texto_con_pydub(texto, idioma="es", velocidad=1.5):
    """Versión alternativa con pydub para control avanzado de velocidad.
    Requiere: pip install pydub y ffmpeg
    velocidad: 1.0 = normal, 1.5 = 50% más rápido, 2.0 = doble velocidad"""
    try:
        from pydub import AudioSegment
        from pydub.playback import play
        import tempfile

        # AudioSegment.converter = 'C:\\ffmpeg'
        
        # Generar audio con gTTS
        tts = gTTS(text=texto, lang=idioma, slow=False)
        
        # Use temporary file with unique name to avoid conflicts
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp_file:
            tmp_filename = tmp_file.name
        
        tts.save(tmp_filename)
        
        try:
            # Cargar y acelerar el audio
            audio = AudioSegment.from_mp3(tmp_filename)
            audio_rapido = audio.speedup(playback_speed=velocidad)
            
            # Reproducir
            play(audio_rapido)
            print(f"Audio reproducido con pydub a velocidad {velocidad}x")
            
        except Exception as pydub_error:
            print(f"pydub falló (probablemente falta ffmpeg): {pydub_error}")
            print("Usando reproducción simple...")
            # Fallback to simple playsound
            playsound.playsound(tmp_filename, False)
        
        # Limpiar archivo temporal
        try:
            os.remove(tmp_filename)
        except:
            pass  # Ignore cleanup errors
            
    except ImportError:
        print("pydub no está instalado. Usando reproducir_texto normal.")
        reproducir_texto(texto, idioma)
    except Exception as e:
        print(f"Error en reproducir_texto_con_pydub: {e}")
        print("Usando reproducción simple...")
        reproducir_texto(texto, idioma)

def reproducir_fondo():
    """Reproduce música de fondo en bucle."""
    pygame.init()
    pygame.mixer.init()

    bg_sound = pygame.mixer.Sound(BG_MUSIC)
    bg_sound.set_volume(0.01)  # Sets volume to 1%

    if os.path.isfile(BG_MUSIC):
        def play_loop():
            while True:
                bg_sound.play()  # Bloqueante para repetir
        
        thread = threading.Thread(target=play_loop, daemon=True)
        thread.start()
    else:
        print("Archivo de música de fondo no encontrado.")

# ---------- Interfaz Tkinter ----------
class LotteryApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Lotería – Sacar carta con audio")
        self.geometry("400x700")
        self.resizable(False, False)

        # Estilo ttk
        style = ttk.Style(self)
        style.theme_use('clam')
        style.configure("TLabel", font=("Helvetica", 18, "bold"), foreground="#333", padding=5, background="#f0f0f0")
        style.configure("TButton", font=("Helvetica", 14), padding=5, foreground="#ffffff", background="pink")
        style.configure("TFrame", background="#f0f0f0")
        style.configure("TCombobox", font=("Helvetica", 12), padding=5)
        style.map("TButton",
                  foreground=[('pressed', 'orange'), ('active', 'gold')],
                  background=[('pressed', '!disabled', 'black'), ('active', 'gray')])

        # Contenedor para la imagen
        # self.img_label = ttk.Label(self)
        # self.img_label.pack(pady=5)
        self.canvas = tk.Canvas(self, width=250, height=400, bg="#f0f0f0", highlightthickness=0)
        self.canvas.pack(pady=10)
        self.card_image_id = None

        # Texto de la carta
        self.text_var = tk.StringVar(value="Pulsa «Sacar carta» o inicia modo automático")
        # self.carta_label = ttk.Label(self, textvariable=self.text_var,
        #                             font=("Helvetica", 18, "bold"))
        # self.carta_label.pack(pady=10)

        # Contador de cartas
        self.contador_var = tk.StringVar(value=f"Cartas restantes: {len(cartas)}")
        self.contador_label = ttk.Label(self, textvariable=self.contador_var,
                                      font=("Helvetica", 12))
        self.contador_label.pack(pady=0)

        # Frame para controles de velocidad
        self.speed_frame = ttk.Frame(self)
        self.speed_frame.pack(pady=10)
        
        # Control de velocidad de audio
        self.speed_var = tk.StringVar(value="normal")
        ttk.Label(self.speed_frame, text="Velocidad de audio:").pack(side=tk.LEFT)
        self.speed_combo = ttk.Combobox(self.speed_frame, textvariable=self.speed_var,
                                       values=["normal", "rápido", "muy rápido"],
                                       state="readonly", width=12, height=100)
        self.speed_combo.pack(side=tk.LEFT, padx=5)

        # Frame para controles automáticos
        self.auto_frame = ttk.Frame(self)
        self.auto_frame.pack(pady=10)
        
        # Control de intervalo automático
        ttk.Label(self.auto_frame, text="Intervalo (segundos):").pack(side=tk.LEFT)
        self.interval_var = tk.StringVar(value="2")
        self.interval_combo = ttk.Combobox(self.auto_frame, textvariable=self.interval_var,
                                          values=["2", "3", "4", "5", "6", "8", "10", "15"],
                                          state="readonly", width=5)
        self.interval_combo.pack(side=tk.LEFT, padx=5)

        # Variables para modo automático
        self.auto_mode = False
        self.auto_timer_id = None
        
        # Botones de control
        self.btn_frame = ttk.Frame(self)
        self.btn_frame.pack(pady=5)
        
        # Botón para sacar carta manual
        self.btn_manual = ttk.Button(self.btn_frame, text="Sacar carta", command=self.nueva_carta)
        self.btn_manual.pack(side=tk.LEFT, padx=5)
        
        # Botón para modo automático
        self.btn_auto = ttk.Button(self.btn_frame, text="🎲 Iniciar Auto", command=self.toggle_auto_mode)
        self.btn_auto.pack(side=tk.LEFT, padx=5)

        # Botón para reiniciar el juego
        self.btn_reset = ttk.Button(self, text="Reiniciar juego", command=self.reiniciar_juego)
        self.btn_reset.pack(pady=5)

        # Imagen cargada (mantener referencia)
        self.current_img = None

    def nueva_carta(self):
        result = escoger_carta()
        
        # Verificar si ya se terminaron todas las cartas
        if result[0] is None:
            self.text_var.set("¡LOTERIA!")
            self.contador_var.set("¡Todas las cartas han sido seleccionadas!")
            
            # Detener modo automático si está activo
            if self.auto_mode:
                self.stop_auto_mode()
            
            # Limpiar imagen del canvas
            if self.card_image_id:
                self.canvas.delete(self.card_image_id)
                self.card_image_id = None
            self.current_img = None
            
            # Deshabilitar botones
            self.btn_manual.config(state='disabled')
            self.btn_auto.config(state='disabled')
            
            # Reproducir mensaje de lotería
            self.after(100, lambda: self.reproducir_con_velocidad("¡LOTERIA! ¡Todas las cartas han sido seleccionadas!"))
            
            # Mostrar mensaje de finalización
            self.after(2000, lambda: messagebox.showinfo("¡LOTERIA!", 
                                                        "¡Felicidades! Has completado toda la baraja.\n" +
                                                        "Haz clic en 'Reiniciar juego' para volver a jugar."))
            return
        
        nombre, img_path = result
        # print(f"Imagen seleccionada: {img_path}")
        self.text_var.set(nombre)
        
        # Actualizar contador
        cartas_restantes = len(cartas) - len(cartas_usadas)
        self.contador_var.set(f"Cartas restantes: {cartas_restantes}")

        # Mostrar imagen (si existe)
        if img_path:
            pil_img = Image.open(img_path).resize((250, 400))
            self.animar_carta(pil_img)
            # self.current_img = ImageTk.PhotoImage(pil_img)
            # self.img_label.configure(image=self.current_img)
        else:
            # Sin imagen: borrar cualquier foto anterior
            # self.img_label.configure(image='')
            self.canvas.delete(self.card_image_id)
            self.card_image_id = None
            self.current_img = None

        if USE_ONLINE:
            # Reproducir corte
            reproducir_corte()
            # Reproducir audio (en segundo plano para no bloquear UI)
            self.after(100, lambda: self.reproducir_con_velocidad(nombre))
        else:
            # Reproducir corte
            reproducir_corte()
            self.after(100, lambda: reproducir_offline(nombre))

    def reiniciar_juego(self):
        """Reinicia el juego limpiando la lista de cartas usadas."""
        global cartas_usadas
        cartas_usadas = []
        
        # Detener modo automático si está activo
        if hasattr(self, 'auto_mode') and self.auto_mode:
            self.stop_auto_mode()
        
        # Reiniciar interfaz
        self.text_var.set("Pulsa «Sacar carta» o inicia modo automático")
        self.contador_var.set(f"Cartas restantes: {len(cartas)}")
        # Limpiar canvas
        if hasattr(self, 'card_image_id') and self.card_image_id:
            self.canvas.delete(self.card_image_id)
            self.card_image_id = None
        self.current_img = None
        
        # Habilitar botones
        if hasattr(self, 'btn_manual'):
            self.btn_manual.config(state='normal')
        if hasattr(self, 'btn_auto'):
            self.btn_auto.config(state='normal')
    
    def toggle_auto_mode(self):
        """Alterna entre modo automático y manual."""
        if self.auto_mode:
            self.stop_auto_mode()
        else:
            self.start_auto_mode()
    
    def start_auto_mode(self):
        """Inicia el modo automático de selección de cartas."""
        self.auto_mode = True
        self.btn_auto.config(text="⏹️ Detener Auto")
        self.btn_manual.config(state='disabled')
        
        # Actualizar texto de estado
        interval = int(self.interval_var.get())
        self.text_var.set(f"🎲 Modo automático activo (cada {interval}s)")
        
        # Sacar primera carta inmediatamente
        self.nueva_carta()
        
        # Programar próxima carta
        self.schedule_next_card()
        
        print(f"🎲 Modo automático iniciado (intervalo: {interval} segundos)")
    
    def stop_auto_mode(self):
        """Detiene el modo automático."""
        self.auto_mode = False
        
        # Cancelar timer pendiente
        if self.auto_timer_id:
            self.after_cancel(self.auto_timer_id)
            self.auto_timer_id = None
        
        # Restaurar interfaz
        self.btn_auto.config(text="🎲 Iniciar Auto")
        self.btn_manual.config(state='normal')
        self.text_var.set("Modo automático detenido")
        
        print("⏹️ Modo automático detenido")
    
    def schedule_next_card(self):
        """Programa la siguiente carta automática."""
        if not self.auto_mode:
            return
        
        # Verificar si quedan cartas
        if len(cartas_usadas) >= len(cartas):
            self.stop_auto_mode()
            return
        
        interval = int(self.interval_var.get()) * 1000  # Convertir a milisegundos
        self.auto_timer_id = self.after(interval, self.auto_nueva_carta)
    
    def auto_nueva_carta(self):
        """Versión automática de nueva_carta que programa la siguiente."""
        if not self.auto_mode:
            return
        
        # Sacar carta
        self.nueva_carta()
        
        # Programar siguiente carta si el juego no terminó
        if len(cartas_usadas) < len(cartas):
            self.schedule_next_card()
        else:
            # El juego terminó
            self.stop_auto_mode()
    
    def reproducir_con_velocidad(self, texto):
        """Reproduce el texto con la velocidad seleccionada en la UI."""
        speed_setting = self.speed_var.get()
        
        # Verificar si pydub está disponible para velocidades avanzadas
        try:
            from pydub import AudioSegment
            pydub_available = True
        except ImportError:
            pydub_available = False
        
        if speed_setting == "normal":
            reproducir_texto(texto)
        elif speed_setting == "rápido":
            if pydub_available:
                reproducir_texto_con_pydub(texto, velocidad=1.5)
            else:
                reproducir_texto(texto)
        elif speed_setting == "muy rápido":
            if pydub_available:
                reproducir_texto_con_pydub(texto, velocidad=2.5)
            else:
                reproducir_texto(texto)

    def animar_carta(self, pil_img):
        # Animar la carta en el canvas
        photo = ImageTk.PhotoImage(pil_img)
        if self.card_image_id:
            self.canvas.delete(self.card_image_id)
        
        # Posiciones de inicio y fin
        start_y = -355  # Arriba del canvas (fuera de vista)
        end_y = 200     # Centro del canvas (altura 400 / 2)
        canvas_center_x = 125  # Centro horizontal del canvas (ancho 250 / 2)
        
        self.current_img = photo
        self.card_image_id = self.canvas.create_image(canvas_center_x, start_y, image=photo)

        # Parámetros de animación
        steps = 40
        total_distance = end_y - start_y
        delta_per_step = total_distance / steps
        delay = 10  # milisegundos entre frames

        def animar_paso(step=0):
            if step >= steps:
                # Asegurar que termina en la posición exacta
                current_y = self.canvas.coords(self.card_image_id)[1]
                final_adjustment = end_y - current_y
                if abs(final_adjustment) > 1:  # Solo ajustar si hay diferencia notable
                    self.canvas.move(self.card_image_id, 0, final_adjustment)
                return
            
            # Mover la carta hacia abajo
            self.canvas.move(self.card_image_id, 0, delta_per_step)
            
            # Programar el siguiente paso
            self.after(delay, lambda s=step+1: animar_paso(s))

        # Iniciar animación
        animar_paso()

# ---------- Ejecutar ----------
if __name__ == "__main__":
    try:
        # Verificar recursos (especialmente importante para PyInstaller)
        verificar_recursos()
        
        # Iniciar música de fondo
        reproducir_fondo()
        app = LotteryApp()
        app.mainloop()
    except Exception as e:
        print(f"❌ Error crítico: {e}")
        import traceback
        traceback.print_exc()
        messagebox.showerror("Error", f"Ocurrió un problema:\n{e}")