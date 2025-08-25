import pydicom
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from pydicom.tag import Tag

def log_all_tags(ds):
    """ نمایش تمام تگ‌ها در لاگ کنسول """
    print("\n🔎 All DICOM Tags:\n")
    for elem in ds.iterall():
        try:
            print(f"{elem.tag} - {elem.name} - {elem.VR} - {str(elem.value)[:100]}")
        except Exception as e:
            print(f"{elem.tag} - [Unreadable] - Error: {e}")

def try_extract_audio(ds, dicom_path, output_folder="."):
    if "EncapsulatedDocument" in ds:
        mime_type = ds.get("MIMETypeOfEncapsulatedDocument", "unknown")
        audio_data = ds.EncapsulatedDocument

        # تعیین پسوند خروجی
        extension = {
            "audio/wav": ".wav",
            "audio/x-wav": ".wav",
            "audio/mpeg": ".mp3",
            "audio/mp3": ".mp3",
            "audio/x-m4a": ".m4a",
        }.get(mime_type.lower(), ".bin")

        # ساخت مسیر فایل خروجی
        filename = os.path.basename(dicom_path)
        base = os.path.splitext(filename)[0]
        output_path = os.path.join(output_folder, base + extension)

        # ذخیره فایل صوتی
        with open(output_path, "wb") as f:
            f.write(audio_data)

        messagebox.showinfo("✅ Audio Extracted",
                            f"Sound found!\nMIME: {mime_type}\nSaved to:\n{output_path}")
        return True

    return False

def analyze_dicom_file(file_path):
    try:
        ds = pydicom.dcmread(file_path)

        log_all_tags(ds)

        found = try_extract_audio(ds, file_path)

        if not found:
            # چک کردن تگ‌های مشکوک به صدا
            has_waveform = Tag(0x5400, 0x0100) in ds
            private_audio_tags = [elem for elem in ds.iterall() if "audio" in str(elem.name).lower()]

            msg = "❌ No standard EncapsulatedDocument (0042,0011) found.\n"

            if has_waveform:
                msg += "\n⚠️ However, WaveformSequence (5400,0100) is present. This may contain audio-like data."

            if private_audio_tags:
                msg += f"\n⚠️ Found possible audio-related private tags: {len(private_audio_tags)}"
                for ptag in private_audio_tags[:3]:
                    msg += f"\n- {ptag.tag} : {ptag.name}"

            messagebox.showwarning("No Standard Audio Found", msg)

    except Exception as e:
        messagebox.showerror("⛔ Error Reading File", f"Error:\n{e}")


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    dicom_path = filedialog.askopenfilename(
        title="Select a DICOM File",
        filetypes=[("DICOM files", "*.dcm"), ("All files", "*.*")]
    )

    if dicom_path:
        analyze_dicom_file(dicom_path)
    else:
        messagebox.showinfo("Cancelled", "❌ No file selected.")
