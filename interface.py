import tkinter as tk
from tkinter import ttk, scrolledtext
from helpers import REG_NAMES

# ---------- Tema simplificado ----------
class Theme:
    BACKGROUND = "#ffffff"
    WIDGET_BG = "#464646"
    TEXT = "#FFFFFF"
    MUTED = "#000000"
    ACCENT = "#000000"
    HIGHLIGHT_PC = "#b61c1c"
    HIGHLIGHT_MAR = "#b61c1c"
    HIGHLIGHT_SP = "#b61c1c"

    FONT_TITLE = ("Segoe UI", 11, "bold")
    FONT_BODY = ("Segoe UI", 10)
    FONT_CODE = ("Consolas", 11)
    FONT_VAL = ("Consolas", 12, "bold")

# ---------- Display de registrador ----------
class RegisterDisplay(ttk.Frame):
    def __init__(self, parent, reg_name, **kwargs):
        super().__init__(parent, padding=6, style='TFrame', **kwargs)
        self.config(borderwidth=1, relief="solid")

        self.name_label = ttk.Label(self, text=reg_name, font=Theme.FONT_TITLE, foreground=Theme.ACCENT)
        self.name_label.pack(fill="x")

        self.hex_val_label = ttk.Label(self, text="0x0000", font=Theme.FONT_VAL)
        self.hex_val_label.pack(pady=4, fill="x")

        self.dec_val_label = ttk.Label(self, text="(0)", font=Theme.FONT_BODY, foreground=Theme.MUTED)
        self.dec_val_label.pack(fill="x")

    def update(self, hex_val, dec_val):
        self.hex_val_label.config(text=hex_val)
        self.dec_val_label.config(text=f"({dec_val})")
        self.name_label.config(background=Theme.WIDGET_BG, foreground=Theme.ACCENT)
        self.hex_val_label.config(background=Theme.WIDGET_BG, foreground=Theme.TEXT)
        self.dec_val_label.config(background=Theme.WIDGET_BG, foreground=Theme.MUTED)

    def highlight_read(self):
        self.name_label.config(background=Theme.HIGHLIGHT_PC, foreground=Theme.WIDGET_BG)
        self.hex_val_label.config(background=Theme.HIGHLIGHT_PC, foreground=Theme.WIDGET_BG)
        self.dec_val_label.config(background=Theme.HIGHLIGHT_PC, foreground=Theme.WIDGET_BG)

    def highlight_write(self):
        self.name_label.config(background=Theme.HIGHLIGHT_MAR, foreground=Theme.WIDGET_BG)
        self.hex_val_label.config(background=Theme.HIGHLIGHT_MAR, foreground=Theme.WIDGET_BG)
        self.dec_val_label.config(background=Theme.HIGHLIGHT_MAR, foreground=Theme.WIDGET_BG)

# ---------- Estilos ----------
class AppStyle(ttk.Style):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        try:
            self.theme_use('clam')
        except Exception:
            pass
        self.configure('.', background=Theme.BACKGROUND, foreground=Theme.TEXT, font=Theme.FONT_BODY)
        self.configure('TFrame', background=Theme.BACKGROUND)
        self.configure('TLabel', background=Theme.WIDGET_BG, foreground=Theme.TEXT)
        self.configure('TNotebook', background=Theme.BACKGROUND)
        self.configure('TNotebook.Tab', background=Theme.WIDGET_BG, foreground=Theme.TEXT, padding=[8,4])
        self.configure('TButton', background=Theme.WIDGET_BG, foreground=Theme.TEXT)

# ---------- Painel de controle e editor ----------
class CodeControlPanel(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, style='TFrame', **kwargs)
        self._create_widgets()

    def _create_widgets(self):
        code_frame = ttk.LabelFrame(self, text="1. Código Assembly")
        code_frame.pack(fill="both", expand=True, pady=6)
        self.code_area = scrolledtext.ScrolledText(code_frame, height=14, font=Theme.FONT_CODE, wrap=tk.WORD,
                                                   bg="#222222", fg=Theme.TEXT, insertbackground="white")
        self.code_area.pack(fill="both", expand=True, pady=5, padx=5)

        asm_buttons = ttk.Frame(code_frame, style='TFrame')
        asm_buttons.pack(fill="x", pady=6, padx=5)
        self.load_button = ttk.Button(asm_buttons, text="Carregar Arquivo")
        self.load_button.pack(side=tk.LEFT, expand=True, fill="x", padx=(0, 4))
        self.assemble_button = ttk.Button(asm_buttons, text="Montar e Carregar")
        self.assemble_button.pack(side=tk.LEFT, expand=True, fill="x", padx=(4, 0))

        control_frame = ttk.LabelFrame(self, text="2. Controle da Execução")
        control_frame.pack(fill="x", pady=6)
        self.step_micro_button = ttk.Button(control_frame, text="Step Micro")
        self.step_micro_button.pack(fill="x", pady=3, padx=6)
        self.step_macro_button = ttk.Button(control_frame, text="Step Macro")
        self.step_macro_button.pack(fill="x", pady=3, padx=6)
        self.run_button = ttk.Button(control_frame, text="Executar (Run)")
        self.run_button.pack(fill="x", pady=3, padx=6)

        speed_frame = ttk.Frame(control_frame, style='TFrame')
        speed_frame.pack(fill="x", pady=6, padx=8)
        ttk.Label(speed_frame, text="Velocidade (ms):").pack(side=tk.LEFT)
        self.speed_scale = ttk.Scale(speed_frame, from_=1, to=500, orient=tk.HORIZONTAL)
        self.speed_scale.set(50)
        self.speed_scale.pack(side=tk.LEFT, fill="x", expand=True, padx=6)

        self.reset_button = ttk.Button(control_frame, text="Resetar", style="TButton")
        self.reset_button.pack(fill="x", pady=6, padx=6)

# ---------- UI principal (simplificada) ----------
class SimulatorUI:
    def __init__(self, root):
        self.root = root
        AppStyle(self.root)
        self._create_main_layout()
        self._create_widgets()

    def _create_main_layout(self):
        self.main_pane = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        self.main_pane.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

        self.left_panel = ttk.Frame(self.main_pane, style='TFrame')
        self.main_pane.add(self.left_panel, weight=2)

        self.center_notebook = ttk.Notebook(self.main_pane)
        self.main_pane.add(self.center_notebook, weight=5)

        self.status_var = tk.StringVar(value="Interface pronta")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor='w', padding=4,
                               font=("Consolas", 9))
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def _create_widgets(self):
        # Painel de código e controles
        self.code_control_panel = CodeControlPanel(self.left_panel)
        self.code_control_panel.pack(fill="both", expand=True)

        # Aba Registradores
        regs_tab = ttk.Frame(self.center_notebook, style='TFrame')
        regs_frame = ttk.Frame(regs_tab, padding=12)
        regs_frame.pack(fill="both", expand=True)

        main_regs = ["PC", "AC", "SP", "IR", "MAR", "MBR"]
        self.register_displays = {name: RegisterDisplay(regs_frame, name) for name in main_regs}

        for i, (name, display) in enumerate(self.register_displays.items()):
            col, row = i % 3, i // 3
            display.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")
            regs_frame.grid_columnconfigure(col, weight=1)
            regs_frame.grid_rowconfigure(row, weight=1)

        self.center_notebook.add(regs_tab, text=" Registradores ")

        # Aba Memória (RAM)
        ram_tab = ttk.Frame(self.center_notebook, style='TFrame')
        self.ram_text = scrolledtext.ScrolledText(ram_tab, font=Theme.FONT_CODE, wrap=tk.NONE, bg="#222222",
                                                  fg=Theme.TEXT, insertbackground="white")
        self.ram_text.pack(fill="both", expand=True, padx=6, pady=6)
        self.ram_text.tag_config("pc", background=Theme.HIGHLIGHT_PC, foreground="black")
        self.ram_text.tag_config("mar", background=Theme.HIGHLIGHT_MAR, foreground="black")
        self.ram_text.tag_config("sp", background=Theme.HIGHLIGHT_SP, foreground="black")
        self.center_notebook.add(ram_tab, text=" Memória Principal (RAM) ")
