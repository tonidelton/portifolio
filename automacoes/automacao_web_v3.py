import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
# Removi o webdriver-manager porque o Selenium moderno faz isso sozinho agora!

try:
    print("Iniciando a automação...")
    
    # Deixando o Selenium resolver tudo sozinho
    options = webdriver.ChromeOptions()
    navegador = webdriver.Chrome(options=options)

    # Ação
    print("Tentando abrir o Google...")
    navegador.get("https://www.google.com")
    
    print("Sucesso! O site abriu.")
    time.sleep(5) 
    navegador.quit()

except Exception as e:
    print(f"\n--- ERRO ENCONTRADO ---")
    print(f"{e}")