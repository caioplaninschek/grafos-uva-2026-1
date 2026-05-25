@echo off
chcp 65001 > nul

echo [1/2] Instalando dependencias...
python -m pip install -e .[dev] -q
if %errorlevel% neq 0 (
    echo ERRO: pip install falhou.
    pause & exit /b 1
)

echo [2/2] Gerando executavel com PyInstaller...
python -m PyInstaller ^
    --onefile --clean --noconfirm ^
    --name PROG05 ^
    --paths src ^
    --collect-all rich ^
    src\prog05\__main__.py

if %errorlevel% neq 0 (
    echo ERRO: PyInstaller falhou.
    pause & exit /b 1
)

echo.
echo Build concluido!
echo Executavel: dist\PROG05.exe
