import webview
import threading
import sys
import os
import time
from streamlit.web import cli as stcli

def start_server():
    # Detecta se estamos rodando como .exe (via PyInstaller) ou como script
    if getattr(sys, 'frozen', False):
        application_path = sys._MEIPASS
    else:
        application_path = os.path.dirname(os.path.abspath(__file__))
        
    app_path = os.path.join(application_path, 'app.py')
    
    # Adicionamos os argumentos para rodar o Streamlit em modo invisível (sem tentar abrir navegador)
    sys.argv = ["streamlit", "run", app_path, "--server.headless", "true", "--global.developmentMode", "false"]
    try:
        sys.exit(stcli.main())
    except Exception as e:
        print("Servidor finalizado:", e)

if __name__ == '__main__':
    # Inicia o servidor Streamlit em uma thread separada
    t = threading.Thread(target=start_server)
    t.daemon = True
    t.start()
    
    # Aguarda o servidor subir
    time.sleep(3)
    
    # Cria a janela nativa de Desktop
    webview.create_window('Calculadora de Sinais e Sistemas', 'http://localhost:8501', width=1200, height=800)
    webview.start()
