import blackwell_bridge
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import subprocess
import threading
import os
import ctypes
import json
import sys

# --- PROTOCOLO DE RUTA DINÁMICA BLACKWELL [DESPLIEGUE GITHUB] ---
APP_NAME = "tiktok_converter"
# Detecta automáticamente E:\github\tiktok_converter
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Define la salida directamente en la carpeta del proyecto
DEFAULT_PATH = os.path.join(BASE_DIR, "Salida")

# Mantiene compatibilidad con variables de entorno si existen
OUTPUT_BASE = os.environ.get("BLACKWELL_OUTPUT", DEFAULT_PATH)
CONFIG_PATH = os.path.join(OUTPUT_BASE, "config_sesion.json")

if not os.path.exists(OUTPUT_BASE): 
    os.makedirs(OUTPUT_BASE, exist_ok=True)

# Estética Blackwell: Ocultar consola (Sigilo)
kernel32 = ctypes.WinDLL('kernel32')
user32 = ctypes.WinDLL('user32')
hWnd = kernel32.GetConsoleWindow()
if hWnd: user32.ShowWindow(hWnd, 0)

def save_cfg(data):
    try:
        with open(CONFIG_PATH, 'w') as f: json.dump(data, f)
    except: pass

def load_cfg():
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, 'r') as f: return json.load(f)
        except: return {}
    return {}

class TikTokBrandDynamic:
    def __init__(self, root):
        self.root = root
        self.root.title("TIKTOK BRAND-DYNAMIC v16.7 - ZOOM CONTROL")
        self.root.geometry("600x980") # Ligero ajuste de altura para el nuevo slider
        self.root.configure(bg="#0a0a1a")
        
        self.m = load_cfg()
        
        self.input_file = tk.StringVar(value=self.m.get("input", ""))
        self.logo_file = tk.StringVar(value=self.m.get("logo", ""))
        self.promo_file = tk.StringVar(value=self.m.get("promo", ""))
        self.enable_branding = tk.BooleanVar(value=True)
        
        # Parámetros de Zoom: Base 900, pasos de 100, Máx 1920 (Formato Celular)
        self.zoom_val = tk.IntVar(value=self.m.get("zoom", 900))
        self.opacity = tk.DoubleVar(value=self.m.get("opacity", 60.0))
        self.logo_size = tk.IntVar(value=self.m.get("l_size", 250))
        self.logo_start = tk.DoubleVar(value=self.m.get("l_st", 0.0))
        self.logo_duration = tk.DoubleVar(value=self.m.get("l_du", 60.0))
        self.promo_start = tk.DoubleVar(value=self.m.get("p_st", 5.0))
        self.promo_duration = tk.DoubleVar(value=self.m.get("p_du", 3.0))
        
        self.create_widgets()
        self.update_checks()

    def create_widgets(self):
        container = tk.Frame(self.root, bg="#0a0a1a", padx=20, pady=20)
        container.pack(fill=tk.BOTH, expand=True)
        tk.Label(container, text="BRAND-DYNAMIC v16.7", font=("Impact", 28), bg="#0a0a1a", fg="#00ffff").pack(pady=5)

        self.add_btn(container, "1. VIDEO AMV", self.input_file, "v_lbl")
        self.add_btn(container, "2. LOGO ABAJO (PNG)", self.logo_file, "l_lbl")
        self.add_btn(container, "3. PROMO ARRIBA (PNG)", self.promo_file, "p_lbl")

        panel = tk.LabelFrame(container, text=" CONTROLES DE MARCA ", bg="#0a0a1a", fg="#00ffff", font=("Consolas", 10), padx=10, pady=10)
        panel.pack(fill=tk.BOTH, expand=True, pady=10)

        tk.Checkbutton(panel, text="ACTIVAR MARCAS DE AGUA", variable=self.enable_branding, bg="#0a0a1a", fg="#00ff00", selectcolor="#0a0a1a").pack(anchor=tk.W)
        
        # --- NUEVO SLIDER DE ZOOM INDUSTRIAL ---
        tk.Label(panel, text="TAMAÑO ZOOM (PASOS 100):", bg="#0a0a1a", fg="#00ffff").pack(anchor=tk.W, pady=(5,0))
        tk.Scale(panel, from_=400, to=1920, variable=self.zoom_val, resolution=100, 
                 orient="horizontal", bg="#0a0a1a", fg="#00f2ff", troughcolor="#001a1a").pack(fill=tk.X)
        
        tk.Label(panel, text="OPACIDAD GENERAL (%):", bg="#0a0a1a", fg="#00ffff").pack(anchor=tk.W, pady=(5,0))
        tk.Scale(panel, from_=10, to=100, variable=self.opacity, orient="horizontal", bg="#0a0a1a", fg="#ff00ff").pack(fill=tk.X)
        
        tk.Label(panel, text="TAMAÑO LOGOS (ANCHO):", bg="#0a0a1a", fg="#00ffff").pack(anchor=tk.W, pady=(5,0))
        tk.Scale(panel, from_=100, to=600, variable=self.logo_size, orient="horizontal", bg="#0a0a1a", fg="#ff00ff").pack(fill=tk.X)

        tk.Label(panel, text="TIEMPO LOGO (ABAJO):", bg="#0a0a1a", fg="#ff00ff", font=("Consolas", 10, "bold")).pack(anchor=tk.W, pady=(10,0))
        l_frame = tk.Frame(panel, bg="#0a0a1a")
        l_frame.pack(fill=tk.X)
        tk.Entry(l_frame, textvariable=self.logo_start, width=10).grid(row=0, column=0, padx=5)
        tk.Entry(l_frame, textvariable=self.logo_duration, width=10).grid(row=0, column=1, padx=5)

        tk.Label(panel, text="TIEMPO PROMO (ARRIBA):", bg="#0a0a1a", fg="#00ffff", font=("Consolas", 10, "bold")).pack(anchor=tk.W, pady=(10,0))
        t_frame = tk.Frame(panel, bg="#0a0a1a")
        t_frame.pack(fill=tk.X)
        tk.Entry(t_frame, textvariable=self.promo_start, width=10).grid(row=0, column=0, padx=5)
        tk.Entry(t_frame, textvariable=self.promo_duration, width=10).grid(row=0, column=1, padx=5)

        self.progress_bar = ttk.Progressbar(container, mode='indeterminate')
        self.progress_bar.pack(fill=tk.X, pady=10)

        self.btn_run = tk.Button(container, text="GENERAR VIDEO FINAL ✓", command=self.start_conversion,
                                 font=("Consolas", 12, "bold"), bg="#0056b3", fg="white", relief="flat")
        self.btn_run.pack(fill=tk.X, pady=10)

    def add_btn(self, parent, txt, var, lbl_name):
        tk.Button(parent, text=txt, command=lambda: self.pick(var), bg="#1a1a1a", fg="#00ffff", relief="flat").pack(fill=tk.X, pady=2)
        lbl = tk.Label(parent, text="Pendiente...", bg="#0a0a1a", fg="#ff00ff", font=("Consolas", 8, "bold"))
        lbl.pack()
        setattr(self, lbl_name, lbl)

    def pick(self, var):
        p = filedialog.askopenfilename()
        if p: var.set(p)
        self.update_checks()

    def update_checks(self):
        for var, lbl in [(self.input_file, self.v_lbl), (self.logo_file, self.l_lbl), (self.promo_file, self.p_lbl)]:
            if var.get() and os.path.exists(var.get()):
                lbl.config(text=f"✓ {os.path.basename(var.get())[:30]}", fg="#00ff00")
            else:
                lbl.config(text="✕ No seleccionado", fg="#ff00ff")

    def start_conversion(self):
        if not self.input_file.get(): return
        data = {
            "input": self.input_file.get(), "logo": self.logo_file.get(), "promo": self.promo_file.get(),
            "zoom": self.zoom_val.get(), "opacity": self.opacity.get(), "l_size": self.logo_size.get(),
            "l_st": self.logo_start.get(), "l_du": self.logo_duration.get(),
            "p_st": self.promo_start.get(), "p_du": self.promo_duration.get()
        }
        save_cfg(data)
        self.btn_run.config(state=tk.DISABLED, text="PROCESANDO NVENC (RTX 5070)...")
        self.progress_bar.start(10)
        threading.Thread(target=self.process_video, daemon=True).start()

    def process_video(self):
        """Motor v16.7: Aplicación de Zoom Dinámico"""
        in_p = self.input_file.get()
        lg_p = self.logo_file.get()
        pr_p = self.promo_file.get()
        
        out_p = os.path.join(OUTPUT_BASE, f"Branded_{os.path.basename(in_p)}")
        
        # Extracción de valores del slider calibrado
        z = self.zoom_val.get()
        alpha, l_size = self.opacity.get() / 100.0, self.logo_size.get()
        l_st, l_en = self.logo_start.get(), self.logo_start.get() + self.logo_duration.get()
        p_st, p_en = self.promo_start.get(), self.promo_start.get() + self.promo_duration.get()

        inputs = [f'-i "{in_p}"']
        if self.enable_branding.get():
            if lg_p: inputs.append(f'-i "{lg_p}"')
            if pr_p: inputs.append(f'-i "{pr_p}"')

        v_filter = f'[0:v]split=2[bg_p][fg_p]; [bg_p]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:10,eq=brightness=-0.1[bg_base];'
        curr_bg = "[bg_base]"
        if self.enable_branding.get():
            idx = 1
            if lg_p:
                v_filter += f'[{idx}:v]scale={l_size}:-1,format=rgba,colorchannelmixer=aa={alpha}[logo]; {curr_bg}[logo]overlay=(W-w)/2:H-h-120:enable=\'between(t,{l_st},{l_en})\'[bg_l];'
                curr_bg, idx = "[bg_l]", idx + 1
            if pr_p:
                v_filter += f'[{idx}:v]scale={l_size}:-1,format=rgba,colorchannelmixer=aa={alpha}[promo]; {curr_bg}[promo]overlay=(W-w)/2:120:enable=\'between(t,{p_st},{p_en})\'[bg_lp];'
                curr_bg = "[bg_lp]"

        # El valor 'z' ahora controla la altura del video frontal escalado
        v_filter += f'[fg_p]scale=-2:{z},pad=iw+4:ih+4:2:2:color=black[fg]; {curr_bg}[fg]overlay=(W-w)/2:(H-h)/2'
        
        # Ejecución con aceleración por hardware RTX 5070
        cmd = f'ffmpeg {" ".join(inputs)} -filter_complex "{v_filter}" -c:v h264_nvenc -preset p6 -b:v 10M -c:a copy -y "{out_p}"'
        
        try:
            subprocess.run(cmd, shell=True, creationflags=0x08000000)
            self.root.after(0, lambda: self.on_complete(out_p))
        except: self.root.after(0, self.reset_ui)

    def on_complete(self, path):
        self.progress_bar.stop()
        self.btn_run.config(state=tk.NORMAL, text="GENERAR VIDEO FINAL ✓")
        messagebox.showinfo("ÉXITO ✓", f"Video Finalizado.\nUbicación: {path}")
        os.startfile(os.path.dirname(path))

    def reset_ui(self):
        self.progress_bar.stop(); self.btn_run.config(state=tk.NORMAL)

if __name__ == "__main__":
    root = tk.Tk(); app = TikTokBrandDynamic(root); root.mainloop()