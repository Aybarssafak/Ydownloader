import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import yt_dlp
import os

def indir():
    url = url_entry.get()
    klasor = path_label.cget("text")
    format_secimi = format_var.get()

    if not url:
        messagebox.showerror("Hata", "Lütfen bir YouTube URL'si girin!")
        return
    if klasor == "Klasör seçilmedi":
        messagebox.showerror("Hata", "Lütfen indirilecek klasörü seçin!")
        return

    try:
        status_label.config(text="İşlem başlatıldı, lütfen bekleyin...", foreground="blue")
        root.update()

        # yt-dlp ayarları
        kalite = quality_var.get()
        if format_secimi == "MP4 (Video)":
            # Video için kalite ayarı
            if kalite == "En iyi":
                fmt = 'best'
            else:
                # Ör: "720p" -> 720
                try:
                    h = int(kalite.replace('p',''))
                    fmt = f'bestvideo[height<={h}] +bestaudio/best[height<={h}]'
                except:
                    fmt = 'best'
            ydl_opts = {
                'format': fmt,
                'outtmpl': f'{klasor}/%(title)s.%(ext)s',
            }
        else: # MP3 (Ses)
            # Ses için bitrate tercih
            pref_quality = kalite.split()[0] if kalite else '192'
            ydl_opts = {
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': str(pref_quality),
                }],
                'outtmpl': f'{klasor}/%(title)s.%(ext)s',
            }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        status_label.config(text="Tamamlandı!", foreground="green")
        messagebox.showinfo("Başarılı", "İndirme işlemi başarıyla bitti!")
    
    except Exception as e:
        status_label.config(text="Hata oluştu!", foreground="red")
        messagebox.showerror("Hata", f"Bir sorun oluştu:\n{e}")

def klasor_sec():
    secilen_dizin = filedialog.askdirectory()
    if secilen_dizin:
        path_label.config(text=secilen_dizin)

# Arayüz Ayarları
root = tk.Tk()
root.title("YDownloader")
root.geometry("500x400")
root.resizable(False, False)

# Padding ve Stil
style = ttk.Style()
style.configure("TButton", padding=6)

# URL Girişi
ttk.Label(root, text="YouTube Video URL:", font=("Arial", 10, "bold")).pack(pady=(20, 5))
url_entry = ttk.Entry(root, width=50)
url_entry.pack(pady=5)

# Format Seçimi
ttk.Label(root, text="Format Seçin:", font=("Arial", 10, "bold")).pack(pady=(15, 5))
format_var = tk.StringVar(value="MP4 (Video)")
format_menu = ttk.Combobox(root, textvariable=format_var, values=["MP4 (Video)", "MP3 (Ses)"], state="readonly")
format_menu.pack(pady=5)

# Kalite Seçimi
ttk.Label(root, text="Kalite Seçin:", font=("Arial", 10, "bold")).pack(pady=(15, 5))
quality_var = tk.StringVar()
quality_menu = ttk.Combobox(root, textvariable=quality_var, state="readonly")
quality_menu.pack(pady=5)

def update_quality_options(event=None):
    fmt = format_var.get()
    if fmt == "MP4 (Video)":
        options = ["En iyi", "1080p", "720p", "480p", "360p"]
        default = "En iyi"
    else:
        options = ["320 kbps", "192 kbps", "128 kbps"]
        default = "192 kbps"
    quality_menu['values'] = options
    quality_var.set(default)

# İlk ayar
update_quality_options()
format_menu.bind("<<ComboboxSelected>>", update_quality_options)

# Klasör Seçimi
ttk.Label(root, text="Kayıt Yeri:", font=("Arial", 10, "bold")).pack(pady=(15, 5))
path_label = ttk.Label(root, text="Klasör seçilmedi", foreground="gray")
path_label.pack()
ttk.Button(root, text="Klasör Seç", command=klasor_sec).pack(pady=5)

# İndirme Butonu
ttk.Separator(root, orient='horizontal').pack(fill='x', pady=15, padx=20)
download_btn = ttk.Button(root, text="İNDİRMEYİ BAŞLAT", command=indir)
download_btn.pack(pady=5)

# Durum Mesajı
status_label = ttk.Label(root, text="")
status_label.pack(pady=5)

root.mainloop()