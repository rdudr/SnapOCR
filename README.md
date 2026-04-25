<div align="center">
  <img src="logo.png" alt="SnapOCR Logo" width="200" height="200"/>
  <h1>SnapOCR</h1>
  <p><b>A blazing-fast, background OCR snippet tool inspired by PowerToys Text Extractor.</b></p>
  
  [![Download SnapOCR](https://img.shields.io/badge/Download-SnapOCR_Setup.exe-blue?style=for-the-badge&logo=windows)](https://github.com/rdudr/SnapOCR/raw/master/dist/SnapOCR-Setup.exe)
</div>

---

## ⚡ Overview

SnapOCR is a highly-optimized, lightweight Windows utility that runs silently in the background and allows you to instantly extract text from any image, video, or document on your screen. It features full multi-monitor support and requires zero cloud connectivity.

## ✨ Features

- **Global Hotkey:** Press `Alt + Shift + T` (configurable) from anywhere in Windows to freeze the screen and start sniping.
- **Multi-Monitor Support:** Seamlessly captures regions spanning across any number of monitors.
- **PowerToys Experience:** Dims the background and highlights your selection dynamically, just like the official PowerToys tool.
- **100% Offline OCR:** Powered entirely by Tesseract OCR—no data is ever sent to the cloud.

## 🚀 Installation (Compiled Executable)

1. **[Download SnapOCR-Setup.exe](https://github.com/rdudr/SnapOCR/raw/master/dist/SnapOCR-Setup.exe)** directly from this repository.
2. Run the installer and configure your preferred shortcut key during setup.
3. The app will automatically run in the background. Press your hotkey to start capturing!

*(Note: SnapOCR requires the **Tesseract OCR Engine**. The app will notify you with download instructions if it is missing from your system).*

## 🛠️ Building from Source

To compile the executable and the commercial installer yourself, you'll need Python and Inno Setup.

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Build the Executable:**
   Use PyInstaller to create the standalone executable.
   ```bash
   pyinstaller --noconsole --onefile --icon=icon.ico --name SnapOCR main.py
   ```
3. **Build the Installer:**
   Open `setup.iss` in **Inno Setup** and compile it to generate the final setup wizard in the `dist/` folder.

## 📜 License
MIT License.
