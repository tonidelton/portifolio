import time
from selenium import webdriver
from selenium.webdriver.common.by import By # Importante para localizar elementos
from selenium.webdriver.common.keys import Keys # Importante para simular o teclado

try:
    print("Iniciando pesquisa automática...")
    navegador = webdriver.Chrome()

    # 1. Entra no Google
    navegador.get("https://www.google.com")

    # 2. Encontra a barra de pesquisa pelo nome (o Google usa name='q')
    # Esperamos 2 segundos para o site carregar bem
    time.sleep(2)
    barra_pesquisa = navegador.find_element(By.NAME, "q")

    # 3. Digita o que queremos e aperta ENTER
    print("Digitando pesquisa...")
    barra_pesquisa.send_keys("Melhores bibliotecas de automação Python")
    barra_pesquisa.send_keys(Keys.ENTER)

    # 4. Deixa os resultados na tela por um tempo
    print("Sucesso! Veja os resultados.")
    time.sleep(20)

    navegador.quit()

except Exception as e:
    print(f"Erro: {e}")