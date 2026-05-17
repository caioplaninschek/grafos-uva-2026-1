@echo off
REM ===========================================================================
REM  PROG01 - Build do executavel standalone
REM  Gera dist\PROG01.exe com o interpretador Python e a biblioteca rich
REM  embutidos. O professor roda o .exe sem instalar nada.
REM ===========================================================================
setlocal

echo [PROG01] Instalando dependencias de build...
python -m pip install --quiet --upgrade pip
python -m pip install --quiet -e .[dev]
if errorlevel 1 goto erro

echo [PROG01] Gerando o executavel com PyInstaller...
python -m PyInstaller --onefile --clean --noconfirm --name PROG01 --paths src --collect-all rich src\prog01\__main__.py
if errorlevel 1 goto erro

echo.
echo [PROG01] OK - executavel gerado em dist\PROG01.exe
goto fim

:erro
echo.
echo [PROG01] FALHA no build.
exit /b 1

:fim
endlocal
