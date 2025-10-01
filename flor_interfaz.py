# flor_interfaz.py
"""
Interfaz gráfica para generar y mostrar la "Flor de Amor y Amistad".
Requisitos: python3, matplotlib, numpy
Instalar: pip install matplotlib numpy
Ejecutar: python flor_interfaz.py
"""
import tkinter as tk
from tkinter import ttk, colorchooser, filedialog, messagebox
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import time

class FlorApp:
    def __init__(self, root):
        self.root = root
        root.title("Flor — Amor y Amistad")

        # Parámetros visuales (colores)
        self.petal_color = "#ff6fa3"
        self.center_color = "#f2c94c"
        self.center_edge = "#d18f00"
        self.left_heart = "#ff7b9c"
        self.left_heart_edge = "#b33a58"
        self.right_heart = "#6ee7b7"
        self.right_heart_edge = "#0a8b6b"
        self.text_color = "#2b2b2b"

        # Parámetro de animación
        self.animating = False
        self.anim_phase = 0.0

        # Matplotlib Figure
        self.fig, self.ax = plt.subplots(figsize=(6,6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=root)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.grid(row=0, column=0, columnspan=4, padx=8, pady=8)

        # Controles
        ttk.Button(root, text="Cambiar color pétalos", command=self.change_petal_color).grid(row=1, column=0, sticky="ew", padx=4, pady=4)
        ttk.Button(root, text="Cambiar corazón Izq", command=self.change_left_heart).grid(row=1, column=1, sticky="ew", padx=4, pady=4)
        ttk.Button(root, text="Cambiar corazón Der", command=self.change_right_heart).grid(row=1, column=2, sticky="ew", padx=4, pady=4)
        ttk.Button(root, text="Cambiar centro", command=self.change_center).grid(row=1, column=3, sticky="ew", padx=4, pady=4)

        self.anim_btn = ttk.Button(root, text="Iniciar animación", command=self.toggle_anim)
        self.anim_btn.grid(row=2, column=0, sticky="ew", padx=4, pady=4)

        ttk.Button(root, text="Guardar imagen", command=self.save_image).grid(row=2, column=1, sticky="ew", padx=4, pady=4)
        ttk.Button(root, text="Exportar SVG", command=lambda: self.save_image(svg=True)).grid(row=2, column=2, sticky="ew", padx=4, pady=4)
        ttk.Button(root, text="Salir", command=root.quit).grid(row=2, column=3, sticky="ew", padx=4, pady=4)

        # Dibujar inicialmente
        self.draw_flower()
        # Keep a reference to artists for faster redraw
        self.petal_artists = []
        self.center_artist = None
        self.heart_artists = []
        self.text_artist = None

    def draw_flower(self):
        """Dibuja la flor en el eje self.ax usando parámetros actuales."""
        self.ax.clear()
        theta = np.linspace(0, 2*np.pi, 900)
        # anim_scale hace 'latir' los pétalos
        anim_scale = 1.0 + 0.08 * np.sin(self.anim_phase)
        a = 1.6 * anim_scale
        k = 4
        n_petals = 8

        # Petals (relleno)
        for i in range(n_petals):
            r = a * np.cos(k*theta)
            angle = i * (2*np.pi/n_petals)
            x = r * np.cos(theta + angle)
            y = r * np.sin(theta + angle)
            # solo rellenar las partes con r>=0 para darle forma de pétalo
            self.ax.fill_between(x, y, 0, where=(r>=0), interpolate=True, alpha=0.95, color=self.petal_color, linewidth=0.8, zorder=2)

        # Centro
        center = Circle((0,0), 0.45 * (1 + 0.02*np.sin(self.anim_phase*1.5)),
                        facecolor=self.center_color, edgecolor=self.center_edge, linewidth=3, zorder=5)
        self.ax.add_patch(center)

        # Corazones
        t = np.linspace(0, 2*np.pi, 500)
        hx = (16 * np.sin(t)**3) / 32
        hy = (13 * np.cos(t) - 5*np.cos(2*t) - 2*np.cos(3*t) - np.cos(4*t)) / 32

        # pequeña oscilación vertical en animación
        y_offset = -1.15 + 0.05*np.sin(self.anim_phase*1.2)
        xh1 = 0.9 * hx - 0.7
        yh1 = 0.9 * hy + y_offset
        self.ax.fill(xh1, yh1, facecolor=self.left_heart, edgecolor=self.left_heart_edge, linewidth=2, alpha=0.95, zorder=6)

        xh2 = 0.9 * hx + 0.7
        yh2 = 0.9 * hy + y_offset
        self.ax.fill(xh2, yh2, facecolor=self.right_heart, edgecolor=self.right_heart_edge, linewidth=2, alpha=0.95, zorder=6)

        # Outline petals for contrast
        for i in range(n_petals):
            r = a * np.cos(k*theta)
            angle = i * (2*np.pi/n_petals)
            x = r * np.cos(theta + angle)
            y = r * np.sin(theta + angle)
            self.ax.plot(x, y, linewidth=0.9, color="#2b2b2b", alpha=0.85, zorder=3)

        # Texto
        self.ax.text(0, -1.6, "Amor y Amistad", fontsize=22, fontweight='bold',
                     ha='center', va='center', family='sans-serif', zorder=7, color=self.text_color)

        # Estilo
        self.ax.set_aspect('equal')
        self.ax.axis('off')
        self.ax.set_xlim(-2.2, 2.2)
        self.ax.set_ylim(-2.0, 2.0)

        # Actualizar canvas
        self.canvas.draw_idle()

    # ---------- controles de color ----------
    def change_petal_color(self):
        c = colorchooser.askcolor(title="Selecciona color de los pétalos", initialcolor=self.petal_color)
        if c and c[1]:
            self.petal_color = c[1]
            self.draw_flower()

    def change_left_heart(self):
        c = colorchooser.askcolor(title="Color - corazón izquierdo", initialcolor=self.left_heart)
        if c and c[1]:
            self.left_heart = c[1]
            # ask separately for edge color
            ce = colorchooser.askcolor(title="Color borde corazón izquierdo", initialcolor=self.left_heart_edge)
            if ce and ce[1]:
                self.left_heart_edge = ce[1]
            self.draw_flower()

    def change_right_heart(self):
        c = colorchooser.askcolor(title="Color - corazón derecho", initialcolor=self.right_heart)
        if c and c[1]:
            self.right_heart = c[1]
            ce = colorchooser.askcolor(title="Color borde corazón derecho", initialcolor=self.right_heart_edge)
            if ce and ce[1]:
                self.right_heart_edge = ce[1]
            self.draw_flower()

    def change_center(self):
        c = colorchooser.askcolor(title="Color del centro", initialcolor=self.center_color)
        if c and c[1]:
            self.center_color = c[1]
            ce = colorchooser.askcolor(title="Color borde del centro", initialcolor=self.center_edge)
            if ce and ce[1]:
                self.center_edge = ce[1]
            self.draw_flower()

    # ---------- animación ----------
    def toggle_anim(self):
        self.animating = not self.animating
        if self.animating:
            self.anim_btn.config(text="Detener animación")
            self._animate_loop()
        else:
            self.anim_btn.config(text="Iniciar animación")

    def _animate_loop(self):
        if not self.animating:
            return
        # actualizar fase y redibujar
        self.anim_phase += 0.25
        self.draw_flower()
        # llamar de nuevo dentro de 60 ms (~16 FPS)
        self.root.after(60, self._animate_loop)

    # ---------- guardar ----------
    def save_image(self, svg=False):
        # pedir ruta
        filetypes = [("PNG image", "*.png")] if not svg else [("SVG image", "*.svg")]
        default_ext = ".png" if not svg else ".svg"
        fname = filedialog.asksaveasfilename(defaultextension=default_ext, filetypes=filetypes, title="Guardar imagen")
        if not fname:
            return
        try:
            if svg:
                self.fig.savefig(fname, bbox_inches='tight', facecolor='white', format='svg')
            else:
                self.fig.savefig(fname, dpi=300, bbox_inches='tight', facecolor='white', format='png')
            messagebox.showinfo("Guardado", f"Imagen guardada en:\n{fname}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar:\n{e}")

def main():
    root = tk.Tk()
    app = FlorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
