#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Interface de Gerenciamento de Usuários para Linux
Requer privilégios root ou execução via sudo
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import subprocess
import sys
import os
import pwd
import grp


class UserManagerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Gerenciador de Usuários - Linux")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Verificar privilégios
        if not self.check_privileges():
            messagebox.showerror(
                "Erro de Privilégios",
                "Este aplicativo requer privilégios de root.\n"
                "Execute com: sudo python3 user_manager.py"
            )
            sys.exit(1)
        
        self.create_widgets()
        self.refresh_user_list()
    
    def check_privileges(self):
        """Verifica se o usuário tem privilégios de root"""
        return os.geteuid() == 0
    
    def execute_command(self, command, capture_output=True):
        """Executa um comando do sistema e retorna o resultado"""
        try:
            if capture_output:
                result = subprocess.run(
                    command,
                    shell=True,
                    capture_output=True,
                    text=True,
                    check=True
                )
                return result.stdout.strip()
            else:
                subprocess.run(command, shell=True, check=True)
                return True
        except subprocess.CalledProcessError as e:
            messagebox.showerror("Erro", f"Erro ao executar comando:\n{e.stderr}")
            return None
    
    def create_widgets(self):
        """Cria os widgets da interface"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Título
        title_label = ttk.Label(
            main_frame,
            text="Gerenciador de Usuários do Sistema",
            font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Frame para lista de usuários
        list_frame = ttk.LabelFrame(main_frame, text="Usuários do Sistema", padding="10")
        list_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Treeview para lista de usuários
        columns = ("UID", "Nome", "Grupo Principal", "Home", "Shell")
        self.user_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)
        
        # Configurar colunas
        self.user_tree.heading("UID", text="UID")
        self.user_tree.heading("Nome", text="Nome de Usuário")
        self.user_tree.heading("Grupo Principal", text="Grupo Principal")
        self.user_tree.heading("Home", text="Diretório Home")
        self.user_tree.heading("Shell", text="Shell")
        
        self.user_tree.column("UID", width=80)
        self.user_tree.column("Nome", width=150)
        self.user_tree.column("Grupo Principal", width=120)
        self.user_tree.column("Home", width=200)
        self.user_tree.column("Shell", width=150)
        
        # Scrollbar para a lista
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.user_tree.yview)
        self.user_tree.configure(yscrollcommand=scrollbar.set)
        
        self.user_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Frame para operações
        operations_frame = ttk.LabelFrame(main_frame, text="Operações", padding="10")
        operations_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        # Botões de operação
        btn_frame = ttk.Frame(operations_frame)
        btn_frame.grid(row=0, column=0, columnspan=2)
        
        ttk.Button(btn_frame, text="Criar Usuário", command=self.create_user_dialog).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="Deletar Usuário", command=self.delete_user).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="Modificar Usuário", command=self.modify_user_dialog).grid(row=0, column=2, padx=5)
        ttk.Button(btn_frame, text="Alterar Senha", command=self.change_password_dialog).grid(row=0, column=3, padx=5)
        ttk.Button(btn_frame, text="Adicionar ao Grupo", command=self.add_to_group_dialog).grid(row=0, column=4, padx=5)
        ttk.Button(btn_frame, text="Atualizar Lista", command=self.refresh_user_list).grid(row=0, column=5, padx=5)
        
        # Frame para informações do usuário selecionado
        info_frame = ttk.LabelFrame(main_frame, text="Informações do Usuário Selecionado", padding="10")
        info_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        info_frame.columnconfigure(1, weight=1)
        
        self.info_text = scrolledtext.ScrolledText(info_frame, height=6, width=70, state=tk.DISABLED)
        self.info_text.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        # Bind para seleção na lista
        self.user_tree.bind("<<TreeviewSelect>>", self.on_user_select)
    
    def refresh_user_list(self):
        """Atualiza a lista de usuários"""
        # Limpar lista atual
        for item in self.user_tree.get_children():
            self.user_tree.delete(item)
        
        # Obter lista de usuários
        try:
            users = pwd.getpwall()
            for user in users:
                # Filtrar usuários do sistema (UID < 1000) - opcional, pode ser removido
                if user.pw_uid >= 1000 or user.pw_uid == 0:  # Incluir root também
                    try:
                        # Obter grupo principal
                        group = grp.getgrgid(user.pw_gid).gr_name
                    except:
                        group = "N/A"
                    
                    self.user_tree.insert(
                        "",
                        tk.END,
                        values=(
                            user.pw_uid,
                            user.pw_name,
                            group,
                            user.pw_dir,
                            user.pw_shell
                        )
                    )
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao listar usuários:\n{e}")
    
    def on_user_select(self, event):
        """Callback quando um usuário é selecionado"""
        selection = self.user_tree.selection()
        if not selection:
            return
        
        item = self.user_tree.item(selection[0])
        username = item['values'][1]
        
        # Obter informações detalhadas do usuário
        try:
            user_info = pwd.getpwnam(username)
            groups = self.execute_command(f"groups {username}")
            
            info = f"Usuário: {user_info.pw_name}\n"
            info += f"UID: {user_info.pw_uid}\n"
            info += f"GID: {user_info.pw_gid}\n"
            info += f"Home: {user_info.pw_dir}\n"
            info += f"Shell: {user_info.pw_shell}\n"
            info += f"Grupos: {groups if groups else 'N/A'}\n"
            
            self.info_text.config(state=tk.NORMAL)
            self.info_text.delete(1.0, tk.END)
            self.info_text.insert(1.0, info)
            self.info_text.config(state=tk.DISABLED)
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao obter informações:\n{e}")
    
    def create_user_dialog(self):
        """Diálogo para criar novo usuário"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Criar Novo Usuário")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        frame = ttk.Frame(dialog, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Nome de usuário
        ttk.Label(frame, text="Nome de Usuário:").grid(row=0, column=0, sticky=tk.W, pady=5)
        username_entry = ttk.Entry(frame, width=30)
        username_entry.grid(row=0, column=1, pady=5, padx=5)
        
        # Senha
        ttk.Label(frame, text="Senha:").grid(row=1, column=0, sticky=tk.W, pady=5)
        password_entry = ttk.Entry(frame, width=30, show="*")
        password_entry.grid(row=1, column=1, pady=5, padx=5)
        
        # Grupo principal
        ttk.Label(frame, text="Grupo Principal:").grid(row=2, column=0, sticky=tk.W, pady=5)
        group_entry = ttk.Entry(frame, width=30)
        group_entry.insert(0, "users")  # Padrão
        group_entry.grid(row=2, column=1, pady=5, padx=5)
        
        # Diretório home
        ttk.Label(frame, text="Diretório Home:").grid(row=3, column=0, sticky=tk.W, pady=5)
        home_entry = ttk.Entry(frame, width=30)
        home_entry.grid(row=3, column=1, pady=5, padx=5)
        
        # Shell
        ttk.Label(frame, text="Shell:").grid(row=4, column=0, sticky=tk.W, pady=5)
        shell_entry = ttk.Entry(frame, width=30)
        shell_entry.insert(0, "/bin/bash")  # Padrão
        shell_entry.grid(row=4, column=1, pady=5, padx=5)
        
        # Checkbox para criar diretório home
        create_home = tk.BooleanVar(value=True)
        ttk.Checkbutton(frame, text="Criar diretório home", variable=create_home).grid(
            row=5, column=0, columnspan=2, pady=5
        )
        
        def create():
            username = username_entry.get().strip()
            password = password_entry.get()
            group = group_entry.get().strip()
            home = home_entry.get().strip()
            shell = shell_entry.get().strip()
            
            if not username:
                messagebox.showerror("Erro", "Nome de usuário é obrigatório!")
                return
            
            # Construir comando useradd
            cmd = f"useradd"
            if create_home.get():
                cmd += " -m"
            if home:
                cmd += f" -d {home}"
            if shell:
                cmd += f" -s {shell}"
            if group:
                cmd += f" -g {group}"
            
            cmd += f" {username}"
            
            # Criar usuário
            result = self.execute_command(cmd, capture_output=False)
            if result is not False:
                # Definir senha
                if password:
                    self.set_password(username, password)
                messagebox.showinfo("Sucesso", f"Usuário '{username}' criado com sucesso!")
                self.refresh_user_list()
                dialog.destroy()
        
        # Botões
        btn_frame = ttk.Frame(frame)
        btn_frame.grid(row=6, column=0, columnspan=2, pady=20)
        
        ttk.Button(btn_frame, text="Criar", command=create).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancelar", command=dialog.destroy).pack(side=tk.LEFT, padx=5)
    
    def set_password(self, username, password):
        """Define a senha de um usuário usando chpasswd"""
        try:
            process = subprocess.Popen(
                ["chpasswd"],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            process.communicate(input=f"{username}:{password}\n")
            if process.returncode != 0:
                raise subprocess.CalledProcessError(process.returncode, "chpasswd")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao definir senha:\n{e}")
    
    def delete_user(self):
        """Deleta o usuário selecionado"""
        selection = self.user_tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione um usuário para deletar!")
            return
        
        item = self.user_tree.item(selection[0])
        username = item['values'][1]
        
        # Confirmar exclusão
        if not messagebox.askyesno("Confirmar", f"Tem certeza que deseja deletar o usuário '{username}'?"):
            return
        
        # Confirmar exclusão do diretório home
        remove_home = messagebox.askyesno(
            "Excluir Home",
            f"Deseja também excluir o diretório home de '{username}'?"
        )
        
        cmd = f"userdel"
        if remove_home:
            cmd += " -r"
        cmd += f" {username}"
        
        result = self.execute_command(cmd, capture_output=False)
        if result is not False:
            messagebox.showinfo("Sucesso", f"Usuário '{username}' deletado com sucesso!")
            self.refresh_user_list()
    
    def modify_user_dialog(self):
        """Diálogo para modificar usuário"""
        selection = self.user_tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione um usuário para modificar!")
            return
        
        item = self.user_tree.item(selection[0])
        username = item['values'][1]
        
        try:
            user_info = pwd.getpwnam(username)
        except:
            messagebox.showerror("Erro", f"Usuário '{username}' não encontrado!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Modificar Usuário: {username}")
        dialog.geometry("400x250")
        dialog.transient(self.root)
        dialog.grab_set()
        
        frame = ttk.Frame(dialog, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Grupo principal
        ttk.Label(frame, text="Novo Grupo Principal:").grid(row=0, column=0, sticky=tk.W, pady=5)
        group_entry = ttk.Entry(frame, width=30)
        group_entry.grid(row=0, column=1, pady=5, padx=5)
        
        # Diretório home
        ttk.Label(frame, text="Novo Diretório Home:").grid(row=1, column=0, sticky=tk.W, pady=5)
        home_entry = ttk.Entry(frame, width=30)
        home_entry.insert(0, user_info.pw_dir)
        home_entry.grid(row=1, column=1, pady=5, padx=5)
        
        # Shell
        ttk.Label(frame, text="Novo Shell:").grid(row=2, column=0, sticky=tk.W, pady=5)
        shell_entry = ttk.Entry(frame, width=30)
        shell_entry.insert(0, user_info.pw_shell)
        shell_entry.grid(row=2, column=1, pady=5, padx=5)
        
        # Checkbox para mover home
        move_home = tk.BooleanVar(value=False)
        ttk.Checkbutton(frame, text="Mover conteúdo do diretório home", variable=move_home).grid(
            row=3, column=0, columnspan=2, pady=5
        )
        
        def modify():
            group = group_entry.get().strip()
            home = home_entry.get().strip()
            shell = shell_entry.get().strip()
            
            cmd = f"usermod"
            if group:
                cmd += f" -g {group}"
            if home:
                if move_home.get():
                    cmd += f" -m -d {home}"
                else:
                    cmd += f" -d {home}"
            if shell:
                cmd += f" -s {shell}"
            
            cmd += f" {username}"
            
            result = self.execute_command(cmd, capture_output=False)
            if result is not False:
                messagebox.showinfo("Sucesso", f"Usuário '{username}' modificado com sucesso!")
                self.refresh_user_list()
                dialog.destroy()
        
        # Botões
        btn_frame = ttk.Frame(frame)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=20)
        
        ttk.Button(btn_frame, text="Modificar", command=modify).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancelar", command=dialog.destroy).pack(side=tk.LEFT, padx=5)
    
    def change_password_dialog(self):
        """Diálogo para alterar senha"""
        selection = self.user_tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione um usuário para alterar a senha!")
            return
        
        item = self.user_tree.item(selection[0])
        username = item['values'][1]
        
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Alterar Senha: {username}")
        dialog.geometry("350x150")
        dialog.transient(self.root)
        dialog.grab_set()
        
        frame = ttk.Frame(dialog, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Nova Senha:").grid(row=0, column=0, sticky=tk.W, pady=5)
        password_entry = ttk.Entry(frame, width=30, show="*")
        password_entry.grid(row=0, column=1, pady=5, padx=5)
        
        ttk.Label(frame, text="Confirmar Senha:").grid(row=1, column=0, sticky=tk.W, pady=5)
        confirm_entry = ttk.Entry(frame, width=30, show="*")
        confirm_entry.grid(row=1, column=1, pady=5, padx=5)
        
        def change():
            password = password_entry.get()
            confirm = confirm_entry.get()
            
            if not password:
                messagebox.showerror("Erro", "Senha não pode estar vazia!")
                return
            
            if password != confirm:
                messagebox.showerror("Erro", "As senhas não coincidem!")
                return
            
            self.set_password(username, password)
            messagebox.showinfo("Sucesso", f"Senha do usuário '{username}' alterada com sucesso!")
            dialog.destroy()
        
        # Botões
        btn_frame = ttk.Frame(frame)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=20)
        
        ttk.Button(btn_frame, text="Alterar", command=change).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancelar", command=dialog.destroy).pack(side=tk.LEFT, padx=5)
    
    def add_to_group_dialog(self):
        """Diálogo para adicionar usuário a um grupo"""
        selection = self.user_tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione um usuário para adicionar a um grupo!")
            return
        
        item = self.user_tree.item(selection[0])
        username = item['values'][1]
        
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Adicionar {username} a Grupo")
        dialog.geometry("350x100")
        dialog.transient(self.root)
        dialog.grab_set()
        
        frame = ttk.Frame(dialog, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Nome do Grupo:").grid(row=0, column=0, sticky=tk.W, pady=5)
        group_entry = ttk.Entry(frame, width=30)
        group_entry.grid(row=0, column=1, pady=5, padx=5)
        
        def add():
            group = group_entry.get().strip()
            if not group:
                messagebox.showerror("Erro", "Nome do grupo é obrigatório!")
                return
            
            result = self.execute_command(f"usermod -a -G {group} {username}", capture_output=False)
            if result is not False:
                messagebox.showinfo("Sucesso", f"Usuário '{username}' adicionado ao grupo '{group}'!")
                dialog.destroy()
        
        # Botões
        btn_frame = ttk.Frame(frame)
        btn_frame.grid(row=1, column=0, columnspan=2, pady=20)
        
        ttk.Button(btn_frame, text="Adicionar", command=add).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancelar", command=dialog.destroy).pack(side=tk.LEFT, padx=5)


def main():
    root = tk.Tk()
    app = UserManagerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

