import pydicom
import os
import tkinter as tk
from tkinter import filedialog, messagebox
import numpy as np
import wave

def extract_waveform_to_wav(ds, file_path):
    try:
        waveform = ds.WaveformSequence[0]  # Only the first item

        # Try to get values directly
        bits = getattr(waveform, "BitsAllocated", None)
        freq = getattr(waveform, "SamplingFrequency", None)
        channels = getattr(waveform, "NumberOfWaveformChannels", None)

        # If missing, get from ChannelDefinitionSequence
        if not all([bits, freq, channels]):
            ch_seq = waveform.get("ChannelDefinitionSequence", None)
            if ch_seq and len(ch_seq) > 0:
                item = ch_seq[0]
                bits = bits or item.get("WaveformBitsAllocated", None)
                freq = freq or item.get("SamplingFrequency", None)
                channels = channels or len(ch_seq)

        # If still missing, use defaults
        if not bits:
            bits = 16
        if not freq:
            freq = 16000  # Hz
        if not channels:
            channels = 1

        # Extract data
        waveform_data = waveform.WaveformData

        # Convert
        dtype = np.int16 if bits == 16 else np.int8
        data = np.frombuffer(waveform_data, dtype=dtype)
        if channels > 1:
            data = data.reshape((-1, channels))

        # Save to WAV
        base = os.path.splitext(os.path.basename(file_path))[0]
        output_path = os.path.join(os.path.dirname(file_path), base + "_waveform.wav")

        with wave.open(output_path, 'wb') as wf:
            wf.setnchannels(channels)
            wf.setsampwidth(bits // 8)
            wf.setframerate(int(freq))
            wf.writeframes(data.tobytes())

        messagebox.showinfo("✅ Success", f"Waveform audio extracted:\n{output_path}")

    except Exception as e:
        messagebox.showerror("⛔ Error", f"Waveform extraction failed:\n{e}")

def select_and_process():
    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(
        title="Select DICOM File",
        filetypes=[("DICOM files", "*.dcm"), ("All files", "*.*")]
    )

    if not file_path:
        messagebox.showinfo("Cancelled", "❌ No file selected.")
        return

    try:
        ds = pydicom.dcmread(file_path)

        if "WaveformSequence" in ds:
            extract_waveform_to_wav(ds, file_path)
        else:
            messagebox.showwarning("Not Found", "❌ No WaveformSequence found in this DICOM file.")

    except Exception as e:
        messagebox.showerror("⛔ Error", f"Failed to read DICOM:\n{e}")


if __name__ == "__main__":
    select_and_process()
