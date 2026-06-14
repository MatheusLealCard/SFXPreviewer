import os
import tkinter as tk
from tkinter import filedialog, ttk
import subprocess
import pygame

class SFXPreviewer:
    def __init__(self, root):
        self.root = root
        self.root.title("Sfx")
        self.root.geometry("900x550")
        
        self.bg_color = "#2d2d2d"
        self.root.configure(bg=self.bg_color)
        
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure("Treeview", background="#252526", fieldbackground="#252526", foreground="#d4d4d4", borderwidth=0)
        style.map("Treeview", background=[('selected', '#094771')])
        style.configure("TFrame", background=self.bg_color)
        style.configure("TButton", background="#3d3d3d", foreground="#d4d4d4")
        
        pygame.mixer.init()
        
        self.pastas_raizes = []
        self.pasta_selecionada_atual = ""
        self.formatos_suportados = (".wav", ".mp3", ".ogg")
        self.todos_os_audios_do_sistema = {}
        self.lista_arquivos_filtrada = []
        
        self.painel_principal = ttk.PanedWindow(root, orient=tk.HORIZONTAL)
        self.painel_principal.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.frame_esquerdo = ttk.Frame(self.painel_principal)
        self.painel_principal.add(self.frame_esquerdo, weight=1)
        ttk.Button(self.frame_esquerdo, text="Adicionar Pasta", command=self.adicionar_pasta).pack(fill=tk.X)
        self.tree_pastas = ttk.Treeview(self.frame_esquerdo, show="tree")
        self.tree_pastas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.tree_pastas.bind("<<TreeviewSelect>>", self.ao_selecionar_pasta)
        
        self.frame_direito = ttk.Frame(self.painel_principal)
        self.painel_principal.add(self.frame_direito, weight=2)
        
        # Barra de Busca
        self.busca_var = tk.StringVar()
        self.campo_busca = tk.Entry(self.frame_direito, textvariable=self.busca_var, bg="#3c3c3c", fg="#d4d4d4", insertbackground="white", relief=tk.FLAT)
        self.campo_busca.pack(fill=tk.X, padx=5, pady=5)
        self.busca_var.trace("w", self.filtrar_lista)
        
        self.lista_audios = tk.Listbox(self.frame_direito, font=("Segoe UI", 11), bg="#252526", fg="#d4d4d4", selectbackground="#094771", relief=tk.FLAT, borderwidth=0)
        self.lista_audios.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.barra_progresso = ttk.Progressbar(self.frame_direito, orient=tk.HORIZONTAL, mode='determinate')
        self.barra_progresso.pack(fill=tk.X, padx=5, pady=(0, 5))
        
        self.lista_audios.bind("<<ListboxSelect>>", self.reproduzir_preview)
        self.lista_audios.bind("<Double-1>", self.revelar_no_explorer)
        
        self.atualizar_progresso()

    def filtrar_lista(self, *args):
        termo = self.busca_var.get().lower()
        self.lista_audios.delete(0, tk.END)
        for item in self.lista_arquivos_filtrada:
            if termo in item.lower():
                self.lista_audios.insert(tk.END, item)

    def atualizar_progresso(self):
        if pygame.mixer.music.get_busy():
            self.barra_progresso.step(1)
            if self.barra_progresso['value'] >= 100: self.barra_progresso['value'] = 0
        else: self.barra_progresso['value'] = 0
        self.root.after(100, self.atualizar_progresso)

    def adicionar_pasta(self):
        pasta = filedialog.askdirectory()
        if pasta and pasta not in self.pastas_raizes:
            self.pastas_raizes.append(pasta)
            no = self.tree_pastas.insert("", "end", text=f" {os.path.basename(pasta)}", values=(pasta,))
            self.indexar(pasta, no)

    def indexar(self, caminho, no_pai):
        try:
            for item in sorted(os.listdir(caminho)):
                full = os.path.join(caminho, item)
                if os.path.isdir(full):
                    sub = self.tree_pastas.insert(no_pai, "end", text=f" {item}", values=(full,))
                    self.indexar(full, sub)
                elif item.lower().endswith(self.formatos_suportados):
                    self.todos_os_audios_do_sistema[item] = full
        except: pass

    def ao_selecionar_pasta(self, e):
        sel = self.tree_pastas.selection()
        if not sel: return
        self.pasta_selecionada_atual = self.tree_pastas.item(sel[0], "values")[0]
        self.lista_arquivos_filtrada = [item for item in sorted(os.listdir(self.pasta_selecionada_atual)) if item.lower().endswith(self.formatos_suportados)]
        self.filtrar_lista()

    def reproduzir_preview(self, e=None):
        sel = self.lista_audios.curselection()
        if not sel: return
        nome = self.lista_audios.get(sel[0])
        caminho = self.todos_os_audios_do_sistema.get(nome) or os.path.join(self.pasta_selecionada_atual, nome)
        self.barra_progresso['value'] = 0
        pygame.mixer.music.stop()
        try:
            pygame.mixer.music.load(caminho)
            pygame.mixer.music.play()
        except: pass

    def revelar_no_explorer(self, e=None):
        sel = self.lista_audios.curselection()
        if not sel: return
        nome = self.lista_audios.get(sel[0])
        caminho = os.path.normpath(os.path.abspath(self.todos_os_audios_do_sistema.get(nome) or os.path.join(self.pasta_selecionada_atual, nome)))
        subprocess.Popen(f'explorer.exe /select,"{caminho}"')

if __name__ == "__main__":
    root = tk.Tk()
    app = SFXPreviewer(root)
    root.mainloop()