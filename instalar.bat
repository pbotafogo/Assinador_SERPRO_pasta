@echo off
REM ============================================
REM Instalador - Assinador de PDFs SERPRO
REM ============================================

echo.
echo ============================================
echo   INSTALADOR - ASSINADOR DE PDFs SERPRO
echo ============================================
echo.

REM Verifica se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    echo Por favor, instale o Python 3.8 ou superior.
    pause
    exit /b 1
)

echo [1/2] Criando ambiente virtual...
if exist venv (
    echo Ambiente virtual ja existe. Removendo...
    rmdir /s /q venv
)
python -m venv venv
if errorlevel 1 (
    echo [ERRO] Falha ao criar ambiente virtual!
    pause
    exit /b 1
)

echo [2/2] Instalando dependencias...
call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERRO] Falha ao instalar dependencias!
    pause
    exit /b 1
)

echo.
echo ============================================
echo   INSTALACAO CONCLUIDA COM SUCESSO!
echo ============================================
echo.
echo Para executar o programa, use: executar.bat
echo.
pause
