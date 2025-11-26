# -*- coding: utf-8 -*-
import sys
import os
import subprocess

def instalar_pacote(pacote):
    subprocess.check_call([sys.executable, "-m", "pip", "install", pacote])

try:
    import customtkinter as ctk
    from tkinter import messagebox
except ImportError:
    print("Instalando customtkinter...")
    instalar_pacote("customtkinter")
    os.execl(sys.executable, sys.executable, *sys.argv)

import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class BancaCompartilhada:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("BANCA COMPARTILHADA")
        self.root.geometry("1180x720")
        self.root.minsize(1000, 650)

        self.valor_por_pessoa = 500.0
        self.membros = []
        self.meta_multiplicador = 3.0

        self.criar_interface()
        self.carregar_membros_padrao()
        self.atualizar_todo_interface()

    def criar_interface(self):
        # Título menor e mais compacto
        titulo = ctk.CTkLabel(self.root, text="BANCA DO COMPARTILHADA", 
                              font=ctk.CTkFont(size=32, weight="bold"), text_color="#00C853")
        titulo.pack(pady=(15, 5))

        subtitulo = ctk.CTkLabel(self.root, text="Controle de Banca Compartilhada", 
                                 font=ctk.CTkFont(size=14), text_color="#aaaaaa")
        subtitulo.pack(pady=(0, 10))

        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(pady=8, padx=20, fill="both", expand=True)

        # === ESQUERDA - CONTROLES ===
        left = ctk.CTkFrame(main_frame, width=340)
        left.pack(side="left", fill="y", padx=(0, 15))
        left.pack_propagate(False)

        # Valor por pessoa
        ctk.CTkLabel(left, text="Valor por Pessoa (R$)", font=ctk.CTkFont(size=14, weight="bold")).pack(pady=(15, 4))
        self.entry_valor_pessoa = ctk.CTkEntry(left, font=ctk.CTkFont(size=18), height=40)
        self.entry_valor_pessoa.insert(0, "500.00")
        self.entry_valor_pessoa.pack(pady=6, padx=25, fill="x")
        self.entry_valor_pessoa.bind("<KeyRelease>", lambda e: self.root.after(300, self.atualizar_valor_pessoa))

        # VALOR TOTAL ALCANÇADO
        ctk.CTkLabel(left, text="VALOR TOTAL ALCANÇADO (R$)", 
                     font=ctk.CTkFont(size=15, weight="bold"), text_color="#00ff00").pack(pady=(20, 4))
        self.entry_total_alcancado = ctk.CTkEntry(left, font=ctk.CTkFont(size=24, weight="bold"), 
                                                  height=56, fg_color="#001100", text_color="#00ff88")
        self.entry_total_alcancado.insert(0, "0.00")
        self.entry_total_alcancado.pack(pady=8, padx=20, fill="x")
        self.entry_total_alcancado.bind("<KeyRelease>", lambda e: self.root.after(200, self.atualizar_todo_interface))

        # Meta
        ctk.CTkLabel(left, text="Meta", font=ctk.CTkFont(size=14, weight="bold")).pack(pady=(18, 4))
        meta_f = ctk.CTkFrame(left)
        meta_f.pack(pady=6, padx=25, fill="x")
        self.meta_var = ctk.StringVar(value="3x")
        ctk.CTkComboBox(meta_f, values=["2x", "3x", "5x", "10x", "Personalizado"], 
                        variable=self.meta_var, width=180, command=self.mudar_meta).pack(side="left", fill="x", expand=True)
        self.entry_meta_custom = ctk.CTkEntry(meta_f, width=70, placeholder_text="x")
        self.entry_meta_custom.pack(side="right", padx=(5,0))
        self.entry_meta_custom.bind("<Return>", lambda e: self.aplicar_meta_custom())

        # Resultados
        self.label_resultados = ctk.CTkLabel(left, text="", font=ctk.CTkFont(size=12), justify="left")
        self.label_resultados.pack(pady=12, padx=25, fill="both", expand=True)

        # Barra de progresso
        self.progress = ctk.CTkProgressBar(left, height=20)
        self.progress.pack(pady=(10, 20), padx=30, fill="x")
        self.progress.set(0)

        # === DIREITA - MEMBROS ===
        right = ctk.CTkFrame(main_frame)
        right.pack(side="right", fill="both", expand=True)

        ctk.CTkLabel(right, text="Membros da Banca", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=(10, 8))

        add_frame = ctk.CTkFrame(right)
        add_frame.pack(pady=8, fill="x", padx=30)
        self.entry_nome = ctk.CTkEntry(add_frame, placeholder_text="Nome + ENTER", height=40, font=ctk.CTkFont(size=15))
        self.entry_nome.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.entry_nome.bind("<Return>", lambda e: self.adicionar_membro())
        ctk.CTkButton(add_frame, text="+ Add", width=100, height=40, fg_color="#1f6aa5",
                      command=self.adicionar_membro).pack(side="right")

        self.frame_membros = ctk.CTkScrollableFrame(right)
        self.frame_membros.pack(pady=10, padx=30, fill="both", expand=True)

        # Rodapé
        footer = ctk.CTkLabel(self.root, text="Banca Compartilhada", 
                              text_color="#555555", font=ctk.CTkFont(size=10))
        footer.pack(side="bottom", pady=8)

    def carregar_membros_padrao(self):
        for nome in []:
            self.membros.append({"nome": nome, "confirmado": False})

    def adicionar_membro(self):
        nome = self.entry_nome.get().strip().title()
        if not nome: return
        if any(m["nome"].lower() == nome.lower() for m in self.membros):
            messagebox.showwarning("Ops", f"{nome} já está na lista!")
            return
        self.membros.append({"nome": nome, "confirmado": False})
        self.entry_nome.delete(0, "end")
        self.atualizar_todo_interface()

    def toggle_confirmacao(self, i):
        self.membros[i]["confirmado"] = not self.membros[i]["confirmado"]
        self.atualizar_todo_interface()

    def remover_membro(self, i):
        if messagebox.askyesno("Remover", f"Remover {self.membros[i]['nome']} ?"):
            self.membros.pop(i)
            self.atualizar_todo_interface()

    def mudar_meta(self, v):
        if v != "Personalizado":
            self.meta_multiplicador = float(v.replace("x", ""))
            self.entry_meta_custom.delete(0, "end")
        self.atualizar_todo_interface()

    def aplicar_meta_custom(self):
        try:
            val = float(self.entry_meta_custom.get().replace("x", ""))
            if val > 0:
                self.meta_multiplicador = val
                self.meta_var.set("Personalizado")
        except: pass
        self.atualizar_todo_interface()

    def atualizar_valor_pessoa(self):
        try:
            v = float(self.entry_valor_pessoa.get().replace(",", "."))
            if v > 0: self.valor_por_pessoa = v
        except: pass
        self.atualizar_todo_interface()

    def atualizar_todo_interface(self):
        for w in self.frame_membros.winfo_children():
            w.destroy()

        confirmados = [m for m in self.membros if m["confirmado"]]
        n_conf = len(confirmados)
        banca = n_conf * self.valor_por_pessoa

        try:
            total_alc = float(self.entry_total_alcancado.get().replace(",", "."))
        except:
            total_alc = 0.0

        media = total_alc / n_conf if n_conf > 0 else 0
        meta_total = banca * self.meta_multiplicador
        progresso = min(total_alc / meta_total if meta_total > 0 else 0, 2.0)

        self.progress.set(progresso)
        self.progress.configure(progress_color="#00ff00" if progresso >= 1 else "#ffaa00" if progresso >= 0.8 else "#ff6600")

        meta_txt = f"{int(self.meta_multiplicador)}x" if self.meta_multiplicador == int(self.meta_multiplicador) else f"{self.meta_multiplicador:.1f}x"
        texto = f"""
Banca Inicial:        R$ {banca:,.2f}
Total Alcançado:      R$ {total_alc:,.2f}
Média por Pessoa:     R$ {media:,.2f}
Meta {meta_txt} Total:        R$ {meta_total:,.2f}
Confirmados:          {n_conf} / {len(self.membros)}
        """.strip()
        self.label_resultados.configure(text=texto)

        for i, m in enumerate(self.membros):
            f = ctk.CTkFrame(self.frame_membros, height=48)
            f.pack(fill="x", pady=2, padx=8)

            ctk.CTkLabel(f, text=m["nome"], font=ctk.CTkFont(size=15, weight="bold"), width=140).pack(side="left", padx=12, pady=8)

            status = "CONFIRMADO" if m["confirmado"] else "PENDENTE"
            cor = "#00ff00" if m["confirmado"] else "#ff8800"
            ctk.CTkLabel(f, text=status, text_color=cor, font=ctk.CTkFont(size=12, weight="bold")).pack(side="right", padx=20)

            btn_cor = "#006400" if m["confirmado"] else "#00C853"
            ctk.CTkButton(f, text="Confirmado" if m["confirmado"] else "Confirmar", width=110, height=36,
                          fg_color=btn_cor, command=lambda x=i: self.toggle_confirmacao(x)).pack(side="right", padx=8)

            ctk.CTkButton(f, text="X", width=36, height=36, fg_color="transparent", text_color="#ff4444",
                          command=lambda x=i: self.remover_membro(x)).pack(side="right", padx=5)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = BancaCompartilhada()
    app.run()
