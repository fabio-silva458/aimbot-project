#!/usr/bin/env python3
"""
Script para construir o aplicativo Universal AI Aimbot
Gera executável Windows com PyInstaller
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_dependencies():
    """Verificar se as dependências estão instaladas"""
    print("🔍 Verificando dependências...")
    
    try:
        import PyInstaller
        print("✅ PyInstaller encontrado")
    except ImportError:
        print("❌ PyInstaller não encontrado. Instalando...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"])
        
    try:
        import tkinter
        print("✅ Tkinter encontrado")
    except ImportError:
        print("❌ Tkinter não encontrado")
        return False
        
    return True

def create_spec_file():
    """Criar arquivo .spec para PyInstaller"""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['gui_app.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('config.json', '.'),
        ('config_modern.json', '.'),
        ('yolov5s.pt', '.'),
        ('yolov8s.pt', '.'),
        ('README.md', '.'),
        ('requirements_modern.txt', '.'),
    ],
    hiddenimports=[
        'tkinter',
        'tkinter.ttk',
        'tkinter.messagebox',
        'tkinter.filedialog',
        'config_manager',
        'ultralytics',
        'torch',
        'torchvision',
        'opencv-python',
        'numpy',
        'mss',
        'mouse',
        'keyboard',
        'rich',
        'loguru',
        'numba',
        'PIL',
        'PIL.Image',
        'PIL.ImageTk',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='Universal-AI-Aimbot',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='icon.ico' if os.path.exists('icon.ico') else None,
)
'''
    
    with open('aimbot.spec', 'w', encoding='utf-8') as f:
        f.write(spec_content)
    
    print("✅ Arquivo .spec criado")

def build_executable():
    """Construir o executável"""
    print("🔨 Construindo executável...")
    
    try:
        # Limpar builds anteriores
        if os.path.exists('build'):
            shutil.rmtree('build')
        if os.path.exists('dist'):
            shutil.rmtree('dist')
            
        # Executar PyInstaller
        cmd = [
            sys.executable, "-m", "PyInstaller",
            "--clean",
            "--noconfirm",
            "aimbot.spec"
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Executável construído com sucesso!")
            print(f"📁 Localização: {os.path.abspath('dist/Universal-AI-Aimbot.exe')}")
            return True
        else:
            print("❌ Erro ao construir executável:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ Erro durante a construção: {e}")
        return False

def create_installer_script():
    """Criar script de instalação NSIS"""
    nsis_script = '''
; Universal AI Aimbot Installer Script
!define APPNAME "Universal AI Aimbot"
!define COMPANYNAME "a2heus"
!define DESCRIPTION "AI-powered aimbot with modern computer vision"
!define VERSIONMAJOR 2
!define VERSIONMINOR 0
!define VERSIONBUILD 0
!define HELPURL "https://github.com/a2heus/Universal-AI-aimbot"
!define UPDATEURL "https://github.com/a2heus/Universal-AI-aimbot/releases"
!define ABOUTURL "https://github.com/a2heus/Universal-AI-aimbot"
!define INSTALLSIZE 500000

RequestExecutionLevel admin
InstallDir "$PROGRAMFILES\\${APPNAME}"
Name "${APPNAME}"
Icon "icon.ico"
outFile "Universal-AI-Aimbot-Installer.exe"

!include LogicLib.nsh

page directory
page instfiles

!macro VerifyUserIsAdmin
UserInfo::GetAccountType
pop $0
${If} $0 != "admin"
    messageBox mb_iconstop "Administrator rights required!"
    setErrorLevel 740
    quit
${EndIf}
!macroend

function .onInit
    setShellVarContext all
    !insertmacro VerifyUserIsAdmin
functionEnd

section "install"
    setOutPath $INSTDIR
    file "dist\\Universal-AI-Aimbot.exe"
    file "config.json"
    file "config_modern.json"
    file "README.md"
    file "requirements_modern.txt"
    
    writeUninstaller "$INSTDIR\\uninstall.exe"
    
    createDirectory "$SMPROGRAMS\\${APPNAME}"
    createShortCut "$SMPROGRAMS\\${APPNAME}\\${APPNAME}.lnk" "$INSTDIR\\Universal-AI-Aimbot.exe" "" "$INSTDIR\\Universal-AI-Aimbot.exe"
    createShortCut "$SMPROGRAMS\\${APPNAME}\\Uninstall.lnk" "$INSTDIR\\uninstall.exe"
    
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "DisplayName" "${APPNAME}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "UninstallString" "$\\"$INSTDIR\\uninstall.exe$\\""
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "InstallLocation" "$\\"$INSTDIR$\\""
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "DisplayIcon" "$\\"$INSTDIR\\Universal-AI-Aimbot.exe$\\""
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "Publisher" "${COMPANYNAME}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "HelpLink" "${HELPURL}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "URLUpdateInfo" "${UPDATEURL}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "URLInfoAbout" "${ABOUTURL}"
    WriteRegStr HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "DisplayVersion" "${VERSIONMAJOR}.${VERSIONMINOR}.${VERSIONBUILD}"
    WriteRegDWORD HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "VersionMajor" ${VERSIONMAJOR}
    WriteRegDWORD HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "VersionMinor" ${VERSIONMINOR}
    WriteRegDWORD HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "NoModify" 1
    WriteRegDWORD HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "NoRepair" 1
    WriteRegDWORD HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}" "EstimatedSize" ${INSTALLSIZE}
sectionEnd

section "uninstall"
    delete "$INSTDIR\\Universal-AI-Aimbot.exe"
    delete "$INSTDIR\\config.json"
    delete "$INSTDIR\\config_modern.json"
    delete "$INSTDIR\\README.md"
    delete "$INSTDIR\\requirements_modern.txt"
    delete "$INSTDIR\\uninstall.exe"
    
    rmDir "$INSTDIR"
    
    delete "$SMPROGRAMS\\${APPNAME}\\${APPNAME}.lnk"
    delete "$SMPROGRAMS\\${APPNAME}\\Uninstall.lnk"
    rmDir "$SMPROGRAMS\\${APPNAME}"
    
    DeleteRegKey HKLM "Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\${APPNAME}"
sectionEnd
'''
    
    with open('installer.nsi', 'w', encoding='utf-8') as f:
        f.write(nsis_script)
    
    print("✅ Script de instalação NSIS criado")

def create_launcher():
    """Criar launcher/atualizador"""
    launcher_content = '''#!/usr/bin/env python3
"""
Launcher para Universal AI Aimbot
Verifica atualizações e inicia o aplicativo
"""

import os
import sys
import subprocess
import requests
import json
from pathlib import Path

def check_for_updates():
    """Verificar se há atualizações disponíveis"""
    try:
        # URL da API do GitHub para releases
        api_url = "https://api.github.com/repos/a2heus/Universal-AI-aimbot/releases/latest"
        response = requests.get(api_url, timeout=10)
        
        if response.status_code == 200:
            release_data = response.json()
            latest_version = release_data.get('tag_name', 'v2.0.0')
            print(f"📦 Versão mais recente disponível: {latest_version}")
            return latest_version
        else:
            print("⚠️ Não foi possível verificar atualizações")
            return None
            
    except Exception as e:
        print(f"⚠️ Erro ao verificar atualizações: {e}")
        return None

def download_update(version):
    """Baixar atualização"""
    try:
        download_url = f"https://github.com/a2heus/Universal-AI-aimbot/releases/download/{version}/Universal-AI-Aimbot-Installer.exe"
        print(f"⬇️ Baixando atualização {version}...")
        
        response = requests.get(download_url, stream=True)
        if response.status_code == 200:
            with open("update_installer.exe", "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            print("✅ Atualização baixada com sucesso!")
            print("🔄 Execute 'update_installer.exe' para instalar a atualização")
            return True
        else:
            print("❌ Erro ao baixar atualização")
            return False
            
    except Exception as e:
        print(f"❌ Erro ao baixar atualização: {e}")
        return False

def start_aimbot():
    """Iniciar o aplicativo aimbot"""
    try:
        # Verificar se o executável existe
        exe_path = "Universal-AI-Aimbot.exe"
        if not os.path.exists(exe_path):
            print("❌ Executável não encontrado!")
            return False
            
        # Iniciar o aplicativo
        print("🚀 Iniciando Universal AI Aimbot...")
        subprocess.Popen([exe_path])
        return True
        
    except Exception as e:
        print(f"❌ Erro ao iniciar aplicativo: {e}")
        return False

def main():
    """Função principal"""
    print("🎯 Universal AI Aimbot Launcher")
    print("=" * 40)
    
    # Verificar atualizações
    latest_version = check_for_updates()
    
    if latest_version:
        # Aqui você pode implementar lógica para comparar versões
        # e perguntar ao usuário se deseja atualizar
        pass
    
    # Iniciar aplicativo
    if start_aimbot():
        print("✅ Aplicativo iniciado com sucesso!")
    else:
        print("❌ Falha ao iniciar aplicativo")
        input("Pressione Enter para sair...")

if __name__ == "__main__":
    main()
'''
    
    with open('launcher.py', 'w', encoding='utf-8') as f:
        f.write(launcher_content)
    
    print("✅ Launcher criado")

def create_batch_files():
    """Criar arquivos batch para facilitar o uso"""
    
    # Build.bat
    build_bat = '''@echo off
echo 🎯 Universal AI Aimbot - Build Script
echo ====================================

echo 🔍 Verificando Python...
python --version
if errorlevel 1 (
    echo ❌ Python não encontrado!
    pause
    exit /b 1
)

echo 🔨 Iniciando build...
python build_app.py

if errorlevel 1 (
    echo ❌ Erro durante o build!
    pause
    exit /b 1
)

echo ✅ Build concluído com sucesso!
echo 📁 Executável disponível em: dist\\Universal-AI-Aimbot.exe
pause
'''
    
    with open('build.bat', 'w', encoding='utf-8') as f:
        f.write(build_bat)
    
    # Run.bat
    run_bat = '''@echo off
echo 🎯 Universal AI Aimbot
echo ====================

if exist "dist\\Universal-AI-Aimbot.exe" (
    echo 🚀 Iniciando aplicativo...
    start "" "dist\\Universal-AI-Aimbot.exe"
) else (
    echo ❌ Executável não encontrado!
    echo 🔨 Execute build.bat primeiro
    pause
)
'''
    
    with open('run.bat', 'w', encoding='utf-8') as f:
        f.write(run_bat)
    
    print("✅ Arquivos batch criados")

def main():
    """Função principal"""
    print("🎯 Universal AI Aimbot - Build Script")
    print("=" * 50)
    
    # Verificar dependências
    if not check_dependencies():
        print("❌ Dependências não atendidas")
        return False
    
    # Criar arquivo .spec
    create_spec_file()
    
    # Construir executável
    if not build_executable():
        print("❌ Falha na construção do executável")
        return False
    
    # Criar script de instalação
    create_installer_script()
    
    # Criar launcher
    create_launcher()
    
    # Criar arquivos batch
    create_batch_files()
    
    print("\n🎉 Build concluído com sucesso!")
    print("📁 Arquivos gerados:")
    print("  • dist/Universal-AI-Aimbot.exe - Executável principal")
    print("  • installer.nsi - Script de instalação NSIS")
    print("  • launcher.py - Launcher/atualizador")
    print("  • build.bat - Script de build")
    print("  • run.bat - Script de execução")
    
    print("\n🚀 Para executar:")
    print("  • Execute: run.bat")
    print("  • Ou: dist\\Universal-AI-Aimbot.exe")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
