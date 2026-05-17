@echo off
chcp 65001 > nul

echo [1/3] Compilando e empacotando JAR...
call mvn -q clean package -DskipTests
if %errorlevel% neq 0 (
    echo ERRO: mvn package falhou.
    pause & exit /b 1
)

echo [2/3] Gerando app-image com jpackage...
if exist dist rmdir /s /q dist

jpackage ^
    --type app-image ^
    --win-console ^
    --name PROG02 ^
    --app-version 1.0.0 ^
    --vendor "UVA — Grafos Aplicados a Computacao" ^
    --input target ^
    --main-jar prog02-1.0.0.jar ^
    --main-class br.edu.uva.grafos.prog02.Main ^
    --dest dist ^
    --java-options "--enable-native-access=ALL-UNNAMED" ^
    --java-options "-Dfile.encoding=UTF-8" ^
    --java-options "-Dstdout.encoding=UTF-8" ^
    --java-options "-Dstderr.encoding=UTF-8"

if %errorlevel% neq 0 (
    echo ERRO: jpackage falhou.
    pause & exit /b 1
)

echo [3/3] Criando ZIP para entrega...
powershell -Command "Compress-Archive -Path 'dist\PROG02' -DestinationPath 'dist\PROG02.zip' -Force"

echo.
echo Build concluido!
echo Executavel : dist\PROG02\PROG02.exe
echo ZIP entrega: dist\PROG02.zip
