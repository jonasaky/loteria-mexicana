# Improved audio functions for Loteria game
# This version provides multiple fallback options

import os
import tempfile
from gtts import gTTS
import playsound

def reproducir_texto_simple(texto, idioma="es"):
    """Simple version using gTTS + playsound (always works)"""
    try:
        tts = gTTS(text=texto, lang=idioma, slow=False)
        tmp_file = "tmp_carta.mp3"
        tts.save(tmp_file)
        playsound.playsound(tmp_file, True)
        os.remove(tmp_file)
        return True
    except Exception as e:
        print(f"Error in simple playback: {e}")
        return False

def reproducir_texto_con_pydub_fallback(texto, idioma="es", velocidad=1.5):
    """Version with pydub if available, fallback to simple version"""
    try:
        # Try pydub first
        from pydub import AudioSegment
        from pydub.playback import play
        
        # Create temporary file
        tts = gTTS(text=texto, lang=idioma, slow=False)
        tmp_file = "tmp_carta.mp3"
        tts.save(tmp_file)
        
        # Try to load with pydub (requires ffmpeg)
        try:
            audio = AudioSegment.from_mp3(tmp_file)
            audio_rapido = audio.speedup(playback_speed=velocidad)
            play(audio_rapido)
            os.remove(tmp_file)
            print(f"Played with pydub at {velocidad}x speed")
            return True
            
        except Exception as pydub_error:
            # Fallback to simple playsound if pydub fails
            print(f"pydub failed (likely missing ffmpeg): {pydub_error}")
            print("Falling back to simple playback...")
            playsound.playsound(tmp_file, True)
            os.remove(tmp_file)
            return True
            
    except ImportError:
        # Fallback if pydub not available
        print("pydub not available, using simple playback...")
        return reproducir_texto_simple(texto, idioma)
    except Exception as e:
        print(f"Error in advanced playback: {e}")
        return False

def reproducir_texto_con_pygame(texto, idioma="es", velocidad=1.5):
    """Alternative using pygame for playback"""
    try:
        import pygame
        from pydub import AudioSegment
        
        # Initialize pygame mixer
        pygame.mixer.init()
        
        # Create MP3 with gTTS
        tts = gTTS(text=texto, lang=idioma, slow=False)
        tmp_file = "tmp_carta.mp3"
        tts.save(tmp_file)
        
        # Try to modify speed with pydub and convert to WAV
        try:
            audio = AudioSegment.from_mp3(tmp_file)
            audio_rapido = audio.speedup(playback_speed=velocidad)
            wav_file = "tmp_carta.wav"
            audio_rapido.export(wav_file, format="wav")
            
            # Play with pygame
            pygame.mixer.music.load(wav_file)
            pygame.mixer.music.play()
            
            # Wait for playback to finish
            while pygame.mixer.music.get_busy():
                pygame.time.wait(100)
            
            # Clean up
            os.remove(tmp_file)
            os.remove(wav_file)
            print(f"Played with pygame at {velocidad}x speed")
            return True
            
        except Exception as convert_error:
            # Fallback to original MP3 with pygame
            print(f"Speed conversion failed: {convert_error}")
            pygame.mixer.music.load(tmp_file)
            pygame.mixer.music.play()
            
            while pygame.mixer.music.get_busy():
                pygame.time.wait(100)
                
            os.remove(tmp_file)
            print("Played original speed with pygame")
            return True
            
    except Exception as e:
        print(f"Pygame playback failed: {e}")
        return reproducir_texto_simple(texto, idioma)

# Test all methods
if __name__ == "__main__":
    test_text = "El Gallo"
    
    print("Testing simple playback...")
    reproducir_texto_simple(test_text)
    
    print("\nTesting pydub with fallback...")
    reproducir_texto_con_pydub_fallback(test_text, velocidad=1.5)
    
    print("\nTesting pygame method...")
    reproducir_texto_con_pygame(test_text, velocidad=1.5)
    
    print("All tests completed!")