@echo off
REM ============================================
REM Assinador de PDFs - SERPRO
REM ============================================

echo.
echo ============================================
echo   ASSINADOR DE PDFs - SERPRO
echo ============================================
echo.

REM Verifica se o ambiente virtual existe
if not exist "venv\Scripts\activate.bat" (
    echo [ERRO] Ambiente virtual nao encontrado!
    echo Execute: python -m venv venv
    pause
    exit /b 1
)

REM Ativa o ambiente virtual
echo [1/3] Ativando ambiente virtual...
call venv\Scripts\activate.bat

REM Verifica se as dependências estão instaladas
echo [2/3] Verificando dependencias...
python -c "import websockets, fitz, PIL" 2>nul
if errorlevel 1 (
    echo [AVISO] Dependencias nao instaladas. Instalando...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERRO] Falha ao instalar dependencias!
        pause
        exit /b 1
    )
)

REM Executa o programa
echo [3/3] Iniciando aplicacao...
echo.
python websock_test.py

REM Pausa no final para ver possíveis erros
echo.
if errorlevel 1 (
    echo [ERRO] O programa encerrou com erro!
) else (
    echo [OK] Programa finalizado com sucesso!
)
echo.
pause
