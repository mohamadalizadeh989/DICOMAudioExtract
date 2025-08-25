# DICOMAudioExtract

A lightweight Python tool to extract and convert audio from DICOM files that contain either:
- Encapsulated audio (e.g. `audio/wav`, `audio/mpeg`)
- WaveformSequence data (e.g. from ultrasound, endoscopy, or patient monitors)

The tool automatically detects the audio format, decodes the binary waveform data (even when standard tags are missing), and saves it as a playable `.wav` file.

> Built for radiology, endoscopy, and medical dictation use cases where audio is embedded inside DICOM datasets.

---

## 🛠 Features

- ✅ Detects both `EncapsulatedDocument` and `WaveformSequence`
- ✅ Extracts raw PCM audio and saves as `.wav`
- ✅ Supports multi-channel and variable sample rates
- ✅ Gracefully handles missing DICOM metadata
- ✅ Simple GUI file picker (no command line needed)
- ✅ Can be compiled as a standalone `.exe` for Windows

---

## 📦 Requirements

- Python 3.8 or higher
- [`pydicom`](https://pydicom.github.io/)
- [`numpy`](https://numpy.org/)

Install dependencies:

```bash
pip install pydicom numpy


▶️ Usage
Run the script:
python extract_waveform_audio.py

Then:

1. A GUI file picker will open.
2. Select your .dcm DICOM file.
3. If the file contains valid audio, a .wav file will be extracted and saved next to the original.

▶️ Build as Standalone .exe (Optional)
To create a Windows executable using PyInstaller:

pip install pyinstaller
pyinstaller --onefile --windowed extract_waveform_audio.py

This will generate an .exe file inside the dist/ folder.

📁 Output

If audio is found, output will be saved as:

<original_filename>_waveform.wav


Example:

sample.dcm → sample_waveform.wav

📜 License

MIT License — feel free to use, modify, and contribute.

👤 Author

Mohammad Alizadeh
GitHub: @mohamadalizadeh989
