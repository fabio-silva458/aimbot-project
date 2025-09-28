@echo off
title Universal AI Aimbot - Instalador Automatico
color 0A

echo.
echo  ========================================
echo  🎯 Universal AI Aimbot - Instalador
echo  ========================================
echo.

:: Verificar se está rodando como administrador
net session >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ Executando como administrador
) else (
    echo ❌ Este script requer privilégios de administrador
    echo 🔄 Reiniciando como administrador...
    powershell -Command "Start-Process '%~f0' -Verb RunAs"
    exit /b
)

echo.
echo 🔍 Verificando dependências...

:: Verificar Python
python --version >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ Python encontrado
    python --version
) else (
    echo ❌ Python não encontrado
    echo 📥 Baixando Python...
    
    :: Baixar Python
    powershell -Command "Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.11.0/python-3.11.0-amd64.exe' -OutFile 'python-installer.exe'"
    
    if exist python-installer.exe (
        echo 🔄 Instalando Python...
        python-installer.exe /quiet InstallAllUsers=1 PrependPath=1
        del python-installer.exe
        echo ✅ Python instalado
    ) else (
        echo ❌ Erro ao baixar Python
        pause
        exit /b 1
    )
)

:: Verificar pip
pip --version >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ pip encontrado
) else (
    echo ❌ pip não encontrado
    echo 🔄 Instalando pip...
    python -m ensurepip --upgrade
)

echo.
echo 📦 Instalando dependências do Python...

:: Instalar dependências
pip install --upgrade pip
pip install -r requirements_modern.txt
pip install pyinstaller
pip install pillow

if %errorLevel% == 0 (
    echo ✅ Dependências instaladas
) else (
    echo ❌ Erro ao instalar dependências
    pause
    exit /b 1
)

echo.
echo 🎨 Criando ícone do aplicativo...
python create_icon.py

echo.
echo 🔨 Construindo executável...
python build_app.py

if %errorLevel% == 0 (
    echo ✅ Executável construído
) else (
    echo ❌ Erro ao construir executável
    pause
    exit /b 1
)

echo.
echo 📁 Verificando arquivos gerados...

if exist "dist\Universal-AI-Aimbot.exe" (
    echo ✅ Executável encontrado
) else (
    echo ❌ Executável não encontrado
    pause
    exit /b 1
)

echo.
echo 🚀 Criando atalhos...

:: Criar atalho na área de trabalho
set "desktop=%USERPROFILE%\Desktop"
set "exe_path=%CD%\dist\Universal-AI-Aimbot.exe"

powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%desktop%\Universal AI Aimbot.lnk'); $Shortcut.TargetPath = '%exe_path%'; $Shortcut.WorkingDirectory = '%CD%\dist'; $Shortcut.IconLocation = '%CD%\icon.ico'; $Shortcut.Save()"

:: Criar atalho no menu iniciar
set "startmenu=%APPDATA%\Microsoft\Windows\Start Menu\Programs"
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%startmenu%\Universal AI Aimbot.lnk'); $Shortcut.TargetPath = '%exe_path%'; $Shortcut.WorkingDirectory = '%CD%\dist'; $Shortcut.IconLocation = '%CD%\icon.ico'; $Shortcut.Save()"

echo ✅ Atalhos criados

echo.
echo 🎉 Instalação concluída com sucesso!
echo.
echo 📁 Arquivos instalados em: %CD%
echo 🚀 Executável: dist\Universal-AI-Aimbot.exe
echo.
echo 💡 Para executar o aplicativo:
echo    • Clique no atalho na área de trabalho
echo    • Ou execute: dist\Universal-AI-Aimbot.exe
echo.

:: Perguntar se deseja executar
set /p choice="Deseja executar o aplicativo agora? (s/n): "
if /i "%choice%"=="s" (
    echo 🚀 Iniciando aplicativo...
    start "" "%exe_path%"
)

echo.
echo ✅ Instalação finalizada!
pause
