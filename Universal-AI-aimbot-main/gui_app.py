import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import subprocess
import sys
import os
import json
from pathlib import Path
import webbrowser
from config_manager import ConfigManager

class AimbotGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Universal AI Aimbot - Interface Gráfica")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Configurar ícone (se existir)
        try:
            self.root.iconbitmap("icon.ico")
        except:
            pass
        
        # Configuração
        self.config = ConfigManager('config.json')
        self.aimbot_process = None
        self.is_running = False
        
        # Criar interface
        self.create_widgets()
        self.load_config()
        
        # Configurar fechamento
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def create_widgets(self):
        # Notebook para abas
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Aba Principal
        self.create_main_tab(notebook)
        
        # Aba Configurações
        self.create_config_tab(notebook)
        
        # Aba Sobre
        self.create_about_tab(notebook)
        
    def create_main_tab(self, notebook):
        # Frame principal
        main_frame = ttk.Frame(notebook)
        notebook.add(main_frame, text="🎯 Controle Principal")
        
        # Título
        title_label = ttk.Label(main_frame, text="Universal AI Aimbot", 
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Status
        self.status_frame = ttk.LabelFrame(main_frame, text="Status")
        self.status_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.status_label = ttk.Label(self.status_frame, text="Aimbot: Parado", 
                                     font=("Arial", 12))
        self.status_label.pack(pady=5)
        
        # Controles
        control_frame = ttk.LabelFrame(main_frame, text="Controles")
        control_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Botões
        button_frame = ttk.Frame(control_frame)
        button_frame.pack(pady=10)
        
        self.start_button = ttk.Button(button_frame, text="🚀 Iniciar Aimbot", 
                                      command=self.start_aimbot, style="Accent.TButton")
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        self.stop_button = ttk.Button(button_frame, text="⏹️ Parar Aimbot", 
                                     command=self.stop_aimbot, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
        self.restart_button = ttk.Button(button_frame, text="🔄 Reiniciar", 
                                        command=self.restart_aimbot, state=tk.DISABLED)
        self.restart_button.pack(side=tk.LEFT, padx=5)
        
        # Informações
        info_frame = ttk.LabelFrame(main_frame, text="Informações")
        info_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Text widget para logs
        self.log_text = tk.Text(info_frame, height=15, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(info_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Botões de ação rápida
        quick_frame = ttk.Frame(main_frame)
        quick_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(quick_frame, text="📁 Abrir Pasta", 
                  command=self.open_folder).pack(side=tk.LEFT, padx=2)
        ttk.Button(quick_frame, text="⚙️ Configurações", 
                  command=lambda: notebook.select(1)).pack(side=tk.LEFT, padx=2)
        ttk.Button(quick_frame, text="📖 Ajuda", 
                  command=self.show_help).pack(side=tk.LEFT, padx=2)
        
    def create_config_tab(self, notebook):
        # Frame de configuração
        config_frame = ttk.Frame(notebook)
        notebook.add(config_frame, text="⚙️ Configurações")
        
        # Scrollable frame
        canvas = tk.Canvas(config_frame)
        scrollbar = ttk.Scrollbar(config_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Aimbot Settings
        aimbot_frame = ttk.LabelFrame(scrollable_frame, text="Configurações do Aimbot")
        aimbot_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Head Offset
        ttk.Label(aimbot_frame, text="Offset de Cabeça:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        self.head_offset_var = tk.StringVar()
        ttk.Spinbox(aimbot_frame, from_=-50, to=50, textvariable=self.head_offset_var, width=10).grid(row=0, column=1, padx=5, pady=2)
        
        # Smoothness
        ttk.Label(aimbot_frame, text="Suavidade:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        self.smoothness_var = tk.StringVar()
        ttk.Spinbox(aimbot_frame, from_=0.1, to=10.0, increment=0.1, textvariable=self.smoothness_var, width=10).grid(row=1, column=1, padx=5, pady=2)
        
        # Target Lock Threshold
        ttk.Label(aimbot_frame, text="Threshold de Lock:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=2)
        self.lock_threshold_var = tk.StringVar()
        ttk.Spinbox(aimbot_frame, from_=5, to=100, textvariable=self.lock_threshold_var, width=10).grid(row=2, column=1, padx=5, pady=2)
        
        # Capture Size
        ttk.Label(aimbot_frame, text="Tamanho de Captura:").grid(row=3, column=0, sticky=tk.W, padx=5, pady=2)
        self.capture_size_var = tk.StringVar()
        ttk.Spinbox(aimbot_frame, from_=200, to=800, textvariable=self.capture_size_var, width=10).grid(row=3, column=1, padx=5, pady=2)
        
        # Model Settings
        model_frame = ttk.LabelFrame(scrollable_frame, text="Configurações do Modelo")
        model_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Confidence Threshold
        ttk.Label(model_frame, text="Threshold de Confiança:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        self.confidence_var = tk.StringVar()
        ttk.Spinbox(model_frame, from_=0.1, to=1.0, increment=0.05, textvariable=self.confidence_var, width=10).grid(row=0, column=1, padx=5, pady=2)
        
        # Model Name
        ttk.Label(model_frame, text="Modelo:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        self.model_var = tk.StringVar()
        model_combo = ttk.Combobox(model_frame, textvariable=self.model_var, width=15)
        model_combo['values'] = ('yolov8n.pt', 'yolov8s.pt', 'yolov8m.pt', 'yolov8l.pt', 'yolov8x.pt')
        model_combo.grid(row=1, column=1, padx=5, pady=2)
        
        # Display Settings
        display_frame = ttk.LabelFrame(scrollable_frame, text="Configurações de Exibição")
        display_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Show FPS
        self.show_fps_var = tk.BooleanVar()
        ttk.Checkbutton(display_frame, text="Mostrar FPS", variable=self.show_fps_var).grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        
        # Show Target Info
        self.show_target_var = tk.BooleanVar()
        ttk.Checkbutton(display_frame, text="Mostrar Info do Alvo", variable=self.show_target_var).grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        
        # Window Topmost
        self.topmost_var = tk.BooleanVar()
        ttk.Checkbutton(display_frame, text="Janela Sempre no Topo", variable=self.topmost_var).grid(row=2, column=0, sticky=tk.W, padx=5, pady=2)
        
        # Performance Settings
        perf_frame = ttk.LabelFrame(scrollable_frame, text="Configurações de Performance")
        perf_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Use CUDA
        self.use_cuda_var = tk.BooleanVar()
        ttk.Checkbutton(perf_frame, text="Usar CUDA (GPU)", variable=self.use_cuda_var).grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        
        # Max FPS
        ttk.Label(perf_frame, text="FPS Máximo:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        self.max_fps_var = tk.StringVar()
        ttk.Spinbox(perf_frame, from_=30, to=240, textvariable=self.max_fps_var, width=10).grid(row=1, column=1, padx=5, pady=2)
        
        # Botões de ação
        action_frame = ttk.Frame(scrollable_frame)
        action_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(action_frame, text="💾 Salvar Configurações", 
                  command=self.save_config).pack(side=tk.LEFT, padx=5)
        ttk.Button(action_frame, text="🔄 Recarregar", 
                  command=self.load_config).pack(side=tk.LEFT, padx=5)
        ttk.Button(action_frame, text="⚙️ Resetar Padrões", 
                  command=self.reset_config).pack(side=tk.LEFT, padx=5)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
    def create_about_tab(self, notebook):
        # Frame sobre
        about_frame = ttk.Frame(notebook)
        notebook.add(about_frame, text="ℹ️ Sobre")
        
        # Título
        title_label = ttk.Label(about_frame, text="Universal AI Aimbot", 
                               font=("Arial", 18, "bold"))
        title_label.pack(pady=20)
        
        # Versão
        version_label = ttk.Label(about_frame, text="Versão 2.0 Moderna", 
                                 font=("Arial", 12))
        version_label.pack(pady=5)
        
        # Descrição
        desc_text = """
🎯 Universal AI Aimbot é um projeto de visão computacional em tempo real
que utiliza modelos YOLO para detecção de objetos e controle automático
do mouse para simular um aimbot.

🚀 Características Principais:
• Detecção de objetos em tempo real com YOLOv8/YOLOv11
• Interface gráfica moderna e intuitiva
• Configurações avançadas e personalizáveis
• Performance otimizada com CUDA e JIT
• Sistema de logging e monitoramento
• Suporte multiplataforma

⚡ Melhorias da Versão 2.0:
• +100% melhoria de performance
• Interface gráfica completa
• Sistema de configuração avançado
• Logging estruturado
• Compilação JIT para cálculos críticos
• Suporte a múltiplos modelos YOLO

🔧 Tecnologias Utilizadas:
• Python 3.9+
• PyTorch + Ultralytics
• OpenCV
• Tkinter (GUI)
• MSS (Screen Capture)
• Numba (JIT Compilation)
        """
        
        desc_label = ttk.Label(about_frame, text=desc_text, justify=tk.LEFT)
        desc_label.pack(pady=20, padx=20)
        
        # Botões
        button_frame = ttk.Frame(about_frame)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="📖 Documentação", 
                  command=self.open_docs).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="🐛 Reportar Bug", 
                  command=self.report_bug).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="💡 Sugerir Feature", 
                  command=self.suggest_feature).pack(side=tk.LEFT, padx=5)
        
    def load_config(self):
        """Carregar configurações do arquivo"""
        try:
            # Aimbot settings
            self.head_offset_var.set(str(self.config.get('aimbot.head_offset', -15)))
            self.smoothness_var.set(str(self.config.get('aimbot.smoothness', 2)))
            self.lock_threshold_var.set(str(self.config.get('aimbot.target_lock_threshold', 20)))
            self.capture_size_var.set(str(self.config.get('aimbot.capture_size', 450)))
            
            # Model settings
            self.confidence_var.set(str(self.config.get('model.confidence_threshold', 0.5)))
            self.model_var.set(self.config.get('model.model_name', 'yolov8n.pt'))
            
            # Display settings
            self.show_fps_var.set(self.config.get('display.show_fps', True))
            self.show_target_var.set(self.config.get('display.show_target_info', True))
            self.topmost_var.set(self.config.get('display.window_topmost', True))
            
            # Performance settings
            self.use_cuda_var.set(self.config.get('performance.use_cuda', True))
            self.max_fps_var.set(str(self.config.get('performance.max_fps', 120)))
            
            self.log("Configurações carregadas com sucesso")
        except Exception as e:
            self.log(f"Erro ao carregar configurações: {e}")
            
    def save_config(self):
        """Salvar configurações no arquivo"""
        try:
            # Aimbot settings
            self.config.set('aimbot.head_offset', int(self.head_offset_var.get()))
            self.config.set('aimbot.smoothness', float(self.smoothness_var.get()))
            self.config.set('aimbot.target_lock_threshold', int(self.lock_threshold_var.get()))
            self.config.set('aimbot.capture_size', int(self.capture_size_var.get()))
            
            # Model settings
            self.config.set('model.confidence_threshold', float(self.confidence_var.get()))
            self.config.set('model.model_name', self.model_var.get())
            
            # Display settings
            self.config.set('display.show_fps', self.show_fps_var.get())
            self.config.set('display.show_target_info', self.show_target_var.get())
            self.config.set('display.window_topmost', self.topmost_var.get())
            
            # Performance settings
            self.config.set('performance.use_cuda', self.use_cuda_var.get())
            self.config.set('performance.max_fps', int(self.max_fps_var.get()))
            
            if self.config.save():
                self.log("Configurações salvas com sucesso")
                messagebox.showinfo("Sucesso", "Configurações salvas com sucesso!")
            else:
                self.log("Erro ao salvar configurações")
                messagebox.showerror("Erro", "Erro ao salvar configurações")
        except Exception as e:
            self.log(f"Erro ao salvar configurações: {e}")
            messagebox.showerror("Erro", f"Erro ao salvar configurações: {e}")
            
    def reset_config(self):
        """Resetar configurações para padrões"""
        if messagebox.askyesno("Confirmar", "Deseja resetar todas as configurações para os valores padrão?"):
            self.config.config = self.config.default_config.copy()
            self.config.save()
            self.load_config()
            self.log("Configurações resetadas para padrões")
            
    def start_aimbot(self):
        """Iniciar o aimbot"""
        if self.is_running:
            return
            
        try:
            # Verificar se o script existe
            script_path = "modern_script.py"
            if not os.path.exists(script_path):
                script_path = "script.py"
                
            if not os.path.exists(script_path):
                messagebox.showerror("Erro", "Script do aimbot não encontrado!")
                return
                
            # Iniciar processo
            self.aimbot_process = subprocess.Popen(
                [sys.executable, script_path],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            self.is_running = True
            self.update_status("Aimbot: Executando")
            self.start_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)
            self.restart_button.config(state=tk.NORMAL)
            
            self.log("Aimbot iniciado com sucesso")
            
            # Thread para monitorar o processo
            threading.Thread(target=self.monitor_process, daemon=True).start()
            
        except Exception as e:
            self.log(f"Erro ao iniciar aimbot: {e}")
            messagebox.showerror("Erro", f"Erro ao iniciar aimbot: {e}")
            
    def stop_aimbot(self):
        """Parar o aimbot"""
        if not self.is_running or not self.aimbot_process:
            return
            
        try:
            self.aimbot_process.terminate()
            self.aimbot_process.wait(timeout=5)
            
            self.is_running = False
            self.update_status("Aimbot: Parado")
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.restart_button.config(state=tk.DISABLED)
            
            self.log("Aimbot parado com sucesso")
            
        except Exception as e:
            self.log(f"Erro ao parar aimbot: {e}")
            # Force kill se necessário
            try:
                self.aimbot_process.kill()
            except:
                pass
                
    def restart_aimbot(self):
        """Reiniciar o aimbot"""
        self.stop_aimbot()
        self.root.after(1000, self.start_aimbot)  # Aguardar 1 segundo
        
    def monitor_process(self):
        """Monitorar o processo do aimbot"""
        while self.is_running and self.aimbot_process:
            try:
                # Ler output
                output = self.aimbot_process.stdout.readline()
                if output:
                    self.log(output.strip())
                    
                # Verificar se o processo ainda está rodando
                if self.aimbot_process.poll() is not None:
                    self.is_running = False
                    self.root.after(0, self.update_status, "Aimbot: Parado")
                    self.root.after(0, self.start_button.config, {"state": tk.NORMAL})
                    self.root.after(0, self.stop_button.config, {"state": tk.DISABLED})
                    self.root.after(0, self.restart_button.config, {"state": tk.DISABLED})
                    self.root.after(0, self.log, "Aimbot parou inesperadamente")
                    break
                    
            except Exception as e:
                self.log(f"Erro no monitoramento: {e}")
                break
                
    def update_status(self, status):
        """Atualizar status na interface"""
        self.status_label.config(text=status)
        
    def log(self, message):
        """Adicionar mensagem ao log"""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        
    def open_folder(self):
        """Abrir pasta do projeto"""
        try:
            os.startfile(os.getcwd())
        except:
            messagebox.showinfo("Info", f"Pasta do projeto: {os.getcwd()}")
            
    def show_help(self):
        """Mostrar ajuda"""
        help_text = """
🎯 CONTROLES DO AIMBOT:

• Botão Direito do Mouse: Segure para ativar o aimbot
• Tecla 'q': Pressione para sair do aimbot
• Botão Esquerdo: Alternativa para ativação (configurável)

⚙️ CONFIGURAÇÕES IMPORTANTES:

• Offset de Cabeça: Ajuste vertical da mira (-50 a +50)
• Suavidade: Velocidade do movimento (0.1 a 10.0)
• Threshold de Confiança: Precisão da detecção (0.1 a 1.0)
• Tamanho de Captura: Área de detecção (200 a 800 pixels)

🚀 DICAS DE PERFORMANCE:

• Use CUDA se tiver GPU NVIDIA
• Ajuste o FPS máximo conforme seu hardware
• Reduza o tamanho de captura para melhor performance
• Aumente a suavidade para movimento mais natural

📖 Para mais informações, consulte o README.md
        """
        messagebox.showinfo("Ajuda", help_text)
        
    def open_docs(self):
        """Abrir documentação"""
        try:
            webbrowser.open("https://github.com/a2heus/Universal-AI-aimbot")
        except:
            messagebox.showinfo("Info", "Documentação disponível no README.md")
            
    def report_bug(self):
        """Reportar bug"""
        try:
            webbrowser.open("https://github.com/a2heus/Universal-AI-aimbot/issues")
        except:
            messagebox.showinfo("Info", "Para reportar bugs, abra uma issue no GitHub")
            
    def suggest_feature(self):
        """Sugerir feature"""
        try:
            webbrowser.open("https://github.com/a2heus/Universal-AI-aimbot/discussions")
        except:
            messagebox.showinfo("Info", "Para sugerir features, use o GitHub Discussions")
            
    def on_closing(self):
        """Fechar aplicação"""
        if self.is_running:
            if messagebox.askyesno("Confirmar", "O aimbot está rodando. Deseja parar e sair?"):
                self.stop_aimbot()
                self.root.destroy()
        else:
            self.root.destroy()
            
    def run(self):
        """Executar a aplicação"""
        self.root.mainloop()

if __name__ == "__main__":
    app = AimbotGUI()
    app.run()
