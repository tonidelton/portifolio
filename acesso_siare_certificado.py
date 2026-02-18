from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select # Para o dropdown
import time

navegador = webdriver.Chrome()

try:
    # 1. Abre o site do SIARE
    navegador.get("https://www2.fazenda.mg.gov.br/sol/") # Coloque o link exato da tela da imagem
    time.sleep(3)

    # 2. Clica na aba "Certificado Digital"
    # Dica: Se o botão for um link ou aba, usamos o texto dele
    aba_certificado = navegador.find_element(By.XPATH, "//a[contains(text(), 'Certificado Digital')]")
    aba_certificado.click()
    time.sleep(2)

    # 3. Seleciona "e_CNPJ" no campo Usuário
    dropdown_usuario = Select(navegador.find_element(By.ID, "cmbDominioCD")) # Precisamos confirmar esse ID
    dropdown_usuario.select_by_visible_text("e_CNPJ")
    time.sleep(1)

    # 4. Seleciona o Certificado (Radio Button)
    # Exemplo para selecionar o primeiro da lista
    radio_cliente = navegador.find_element(By.XPATH, "//input[contains(@value, '11158985000102')]")
    radio_cliente.click()

    # 5. Clica em Entrar
    botao_entrar = navegador.find_element(By.XPATH, "//input[@value='Entrar'] | //button[contains(text(), 'Entrar')]")
    botao_entrar.click()

    print("Login efetuado! Aguardando carregamento do painel...")
    time.sleep(10) # Tempo para você ver se entrou mesmo

except Exception as e:
    print(f"Ocorreu um erro no login: {e}")