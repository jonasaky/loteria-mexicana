# FFMPEG Installation Guide for Windows
# Follow these steps to get MP3 support working with pydub

"""
## Method 1: Download ffmpeg manually (Recommended)

1. Go to: https://www.gyan.dev/ffmpeg/builds/
2. Download: "release builds" -> "ffmpeg-release-essentials.zip"
3. Extract the zip file to: C:\ffmpeg
4. Add to Windows PATH:
   - Open System Properties > Advanced > Environment Variables
   - Edit PATH variable
   - Add: C:\ffmpeg\bin
   - Restart VS Code/Terminal

## Method 2: Use this script to download ffmpeg automatically

Run this script with administrator privileges to download and setup ffmpeg:
"""

import os
import urllib.request
import zipfile
import subprocess

def download_ffmpeg():
    """Download and setup ffmpeg for Windows"""
    try:
        # Create ffmpeg directory
        ffmpeg_dir = "C:\\ffmpeg"
        if not os.path.exists(ffmpeg_dir):
            os.makedirs(ffmpeg_dir)
            print(f"Created directory: {ffmpeg_dir}")
        
        # Download URL (this is a stable release)
        url = "https://www.gyan.dev/ffmpeg/builds/packages/ffmpeg-6.0-essentials_build.zip"
        zip_path = os.path.join(ffmpeg_dir, "ffmpeg.zip")
        
        print("Downloading ffmpeg... this may take a few minutes...")
        urllib.request.urlretrieve(url, zip_path)
        print("Download completed!")
        
        # Extract zip
        print("Extracting files...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(ffmpeg_dir)
        
        # Find the extracted folder and move contents
        for item in os.listdir(ffmpeg_dir):
            if item.startswith("ffmpeg-") and os.path.isdir(os.path.join(ffmpeg_dir, item)):
                extracted_folder = os.path.join(ffmpeg_dir, item)
                # Move bin folder contents
                bin_source = os.path.join(extracted_folder, "bin")
                bin_dest = os.path.join(ffmpeg_dir, "bin")
                if os.path.exists(bin_source):
                    if not os.path.exists(bin_dest):
                        os.makedirs(bin_dest)
                    for file in os.listdir(bin_source):
                        src = os.path.join(bin_source, file)
                        dst = os.path.join(bin_dest, file)
                        if os.path.isfile(src):
                            os.rename(src, dst)
                break
        
        # Clean up
        os.remove(zip_path)
        print("ffmpeg installation completed!")
        print(f"ffmpeg installed at: {ffmpeg_dir}")
        print(f"Please add {os.path.join(ffmpeg_dir, 'bin')} to your system PATH")
        
        return True
        
    except Exception as e:
        print(f"Error downloading ffmpeg: {e}")
        return False

def check_ffmpeg():
    """Check if ffmpeg is available in PATH"""
    try:
        result = subprocess.run(["ffmpeg", "-version"], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ ffmpeg is available!")
            return True
        else:
            print("❌ ffmpeg not found in PATH")
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("❌ ffmpeg not found in PATH")
        return False

if __name__ == "__main__":
    print("FFMPEG Setup for pydub MP3 support")
    print("=" * 40)
    
    # Check if ffmpeg is already available
    if check_ffmpeg():
        print("ffmpeg is already installed and working!")
    else:
        print("ffmpeg not found. Choose installation method:")
        print("1. Manual download (recommended)")
        print("2. Automatic download (requires admin rights)")
        
        choice = input("Enter choice (1 or 2): ").strip()
        
        if choice == "2":
            if download_ffmpeg():
                print("\nInstallation completed! Please:")
                print("1. Restart VS Code")
                print("2. Add C:\\ffmpeg\\bin to your system PATH")
                print("3. Test again")
            else:
                print("Automatic installation failed. Please use manual method.")
        else:
            print("\nManual installation steps:")
            print("1. Go to: https://www.gyan.dev/ffmpeg/builds/")
            print("2. Download 'release builds' -> 'ffmpeg-release-essentials.zip'")
            print("3. Extract to C:\\ffmpeg")
            print("4. Add C:\\ffmpeg\\bin to Windows PATH")
            print("5. Restart VS Code")