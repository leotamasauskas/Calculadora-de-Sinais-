@echo off
echo ====================================================
echo 1. Instalando novas dependências (PyWebView, PyInstaller)
echo ====================================================
pip install -r requirements.txt

echo.
echo ====================================================
echo 2. Iniciando empacotamento para .EXE
echo Isso pode demorar varios minutos. Por favor, aguarde...
echo ====================================================
pyinstaller --noconfirm --onedir --windowed --add-data "app.py;." --add-data "plot_utils.py;." --add-data "signal_core.py;." --copy-metadata streamlit --name "CalculadoraSinais" desktop_app.py

echo.
echo ====================================================
echo PROCESSO CONCLUIDO!
echo O seu executavel estara na pasta "dist/CalculadoraSinais"
echo Basta abrir o arquivo "CalculadoraSinais.exe" la dentro.
echo ====================================================
pause
