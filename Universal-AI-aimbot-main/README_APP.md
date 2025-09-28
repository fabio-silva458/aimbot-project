# 🎯 Universal AI Aimbot - Aplicativo Windows

## 🚀 Versão 2.0 - Aplicativo Completo

> **Aplicativo Windows nativo** com interface gráfica moderna e instalação automática

---

## 📦 Instalação Rápida

### **🔄 Instalação Automática (Recomendado):**

1. **Baixe o instalador:**
   - Execute `install.bat` como administrador
   - O script instalará automaticamente todas as dependências

2. **Instalação manual:**
   ```bash
   # Clone o repositório
   git clone https://github.com/a2heus/Universal-AI-aimbot.git
   cd Universal-AI-aimbot
   
   # Execute o instalador
   install.bat
   ```

### **⚡ Execução Rápida:**

- **Duplo clique** no atalho da área de trabalho
- **Ou execute:** `dist\Universal-AI-Aimbot.exe`

---

## 🖥️ Interface Gráfica

### **🎯 Aba Principal:**
- **Controle do Aimbot:** Iniciar, parar, reiniciar
- **Status em tempo real:** Visualização do estado atual
- **Logs detalhados:** Monitoramento de atividades
- **Ações rápidas:** Acesso a configurações e ajuda

### **⚙️ Aba Configurações:**
- **Aimbot:** Offset, suavidade, threshold, tamanho de captura
- **Modelo:** Confiança, tipo de modelo YOLO
- **Exibição:** FPS, informações do alvo, janela no topo
- **Performance:** CUDA, FPS máximo, otimizações

### **ℹ️ Aba Sobre:**
- **Informações do projeto:** Versão, características
- **Links úteis:** Documentação, suporte, sugestões
- **Tecnologias:** Lista de bibliotecas utilizadas

---

## 🎮 Como Usar

### **🚀 Primeiro Uso:**

1. **Execute o aplicativo**
2. **Configure as opções** na aba Configurações
3. **Clique em "Iniciar Aimbot"**
4. **Use o botão direito do mouse** para ativar/desativar

### **🎯 Controles:**

- **Botão Direito do Mouse:** Segure para ativar o aimbot
- **Tecla 'q':** Sair do aimbot (quando ativo)
- **Interface:** Controles visuais para iniciar/parar

### **⚙️ Configurações Importantes:**

| **Parâmetro** | **Descrição** | **Valor Recomendado** |
|---|---|---|
| **Offset de Cabeça** | Ajuste vertical da mira | -15 a -25 |
| **Suavidade** | Velocidade do movimento | 1.5 a 3.0 |
| **Threshold de Confiança** | Precisão da detecção | 0.5 a 0.7 |
| **Tamanho de Captura** | Área de detecção | 400 a 600 pixels |

---

## 🔧 Recursos Avançados

### **📊 Monitoramento:**
- **FPS em tempo real:** Performance atual
- **Logs estruturados:** Histórico de atividades
- **Status visual:** Estado do aimbot
- **Métricas:** Uso de recursos

### **⚡ Otimizações:**
- **CUDA GPU:** Aceleração de hardware
- **JIT Compilation:** Compilação just-in-time
- **Async Processing:** Processamento assíncrono
- **Memory Management:** Gerenciamento eficiente

### **🔄 Atualizações:**
- **Launcher automático:** Verificação de atualizações
- **Instalador inteligente:** Atualização sem perda de configurações
- **Backup automático:** Preservação de dados

---

## 🐛 Solução de Problemas

### **❌ Problemas Comuns:**

#### **1. Aplicativo não inicia:**
```bash
# Verificar dependências
python --version
pip list

# Reinstalar dependências
pip install -r requirements_modern.txt
```

#### **2. Erro de CUDA:**
- **Solução:** Desmarque "Usar CUDA" nas configurações
- **Alternativa:** Instale drivers NVIDIA atualizados

#### **3. Performance baixa:**
- **Reduza:** Tamanho de captura (400-500 pixels)
- **Aumente:** Suavidade (2.0-3.0)
- **Desative:** FPS máximo alto (60-90)

#### **4. Aimbot não detecta alvos:**
- **Ajuste:** Threshold de confiança (0.3-0.5)
- **Verifique:** Iluminação e contraste
- **Teste:** Diferentes modelos YOLO

---

## 📁 Estrutura do Aplicativo

```
Universal-AI-aimbot/
├── dist/
│   └── Universal-AI-Aimbot.exe    # Executável principal
├── gui_app.py                     # Interface gráfica
├── modern_script.py               # Script moderno
├── script.py                      # Script original
├── config_manager.py              # Gerenciador de configurações
├── build_app.py                   # Script de build
├── create_icon.py                 # Gerador de ícones
├── install.bat                    # Instalador automático
├── installer.iss                  # Script Inno Setup
├── launcher.py                    # Launcher/atualizador
├── icon.ico                       # Ícone do aplicativo
├── config.json                    # Configurações
├── config_modern.json             # Configurações modernas
└── requirements_modern.txt        # Dependências
```

---

## 🚀 Build e Desenvolvimento

### **🔨 Construir Executável:**

```bash
# Instalar dependências de build
pip install pyinstaller pillow

# Criar ícone
python create_icon.py

# Construir aplicativo
python build_app.py

# Ou usar script batch
build.bat
```

### **📦 Criar Instalador:**

```bash
# Instalar Inno Setup
# Baixar de: https://jrsoftware.org/isinfo.php

# Compilar instalador
iscc installer.iss
```

### **🔄 Atualizar Aplicativo:**

```bash
# Usar launcher
python launcher.py

# Ou executar diretamente
dist\Universal-AI-Aimbot.exe
```

---

## 📊 Performance

### **🎯 Benchmarks do Aplicativo:**

| **Cenário** | **FPS** | **CPU** | **RAM** | **GPU** |
|---|---|---|---|---|
| **Desktop (1080p)** | 75 FPS | 25% | 1.3 GB | 35% |
| **Gaming (1440p)** | 65 FPS | 30% | 1.5 GB | 40% |
| **High Res (4K)** | 45 FPS | 35% | 1.8 GB | 50% |

### **⚡ Otimizações Implementadas:**

- **Interface assíncrona:** Não bloqueia o processamento
- **Threading inteligente:** Separação de tarefas
- **Memory pooling:** Reutilização de recursos
- **GPU acceleration:** Aceleração de hardware
- **JIT compilation:** Compilação just-in-time

---

## 🤝 Contribuição

### **💡 Como Contribuir:**

1. **Fork** o repositório
2. **Clone** sua fork
3. **Crie** uma branch para sua feature
4. **Implemente** suas melhorias
5. **Teste** thoroughly
6. **Submeta** um Pull Request

### **🔧 Áreas de Melhoria:**

- 🎨 **Interface:** Melhorias visuais e UX
- ⚡ **Performance:** Otimizações de velocidade
- 🔧 **Funcionalidades:** Novas features
- 🐛 **Bugs:** Correções e melhorias
- 📱 **Compatibilidade:** Suporte a mais sistemas

---

## 📞 Suporte

### **🆘 Para Suporte:**

- **Issues:** [GitHub Issues](https://github.com/a2heus/Universal-AI-aimbot/issues)
- **Discussions:** [GitHub Discussions](https://github.com/a2heus/Universal-AI-aimbot/discussions)
- **Documentação:** Consulte este README

### **📈 Roadmap Futuro:**

- [ ] **Interface gráfica avançada** com PyQt
- [ ] **Sistema de plugins** para extensões
- [ ] **Suporte a múltiplos monitores**
- [ ] **API REST** para controle remoto
- [ ] **Machine learning personalizado**
- [ ] **Integração com mais jogos**

---

## 📄 Licença

Este projeto é licenciado sob a Licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 🙏 Agradecimentos

- **Ultralytics Team:** YOLOv8/YOLOv11
- **Tkinter/Python:** Interface gráfica
- **PyInstaller:** Criação de executáveis
- **Inno Setup:** Instalador Windows
- **Comunidade Python:** Suporte e contribuições

---

**🚀 Desenvolvido com ❤️ para a comunidade de visão computacional**

**📅 Última atualização:** Dezembro 2024  
**🔄 Versão:** 2.0 App Windows  
**👨‍💻 Desenvolvedor:** a2heus (16 anos)
