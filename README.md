# MSCS633-ASSIGNMENT2-QR-CODE-GENERATOR


## Overview
This Python application generates a QR code from a URL input by the user. The QR code is saved as an image file and automatically opened for viewing.

---

## Features
- Generates QR codes from any URL.
- Saves the QR code image to an `output` folder.
- Automatically creates the `output` folder if it doesn't exist.
- Opens the generated QR code image automatically on Windows, macOS, and Linux.

---

## Requirements
- Python 3.11 or higher
- `qrcode` library
- `Pillow` library (for image generation)

---

## Installation

1. **Install Python** (if not already installed)  
   [Download Python](https://www.python.org/downloads/)

2. **Install dependencies**  
   Open a terminal/PowerShell and run:

   ```bash
   pip install qrcode[pil]
