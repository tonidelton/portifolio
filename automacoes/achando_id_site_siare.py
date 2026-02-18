from selenium import webdriver
from selenium.webdriver.common.by import By
import time

navegador = webdriver.Chrome()
navegador.get("https://www2.fazenda.mg.gov.br/sol/") # Verifique se este é o link

time.sleep(5) # Tempo para você clicar manualmente na aba 'Certificado Digital'

print("--- LISTANDO ELEMENTOS DA TELA ---")
# Procura por todos os campos de seleção (dropdowns)
dropdowns = navegador.find_elements(By.TAG_NAME, "select")
for d in dropdowns:
    print(f"Encontrei um Dropdown! ID: {d.get_attribute('id')} | Name: {d.get_attribute('name')}")

# Procura por todos os botões
botoes = navegador.find_elements(By.TAG_NAME, "input")
for b in botoes:
    if b.get_attribute("type") in ["radio", "button", "submit"]:
        print(f"Encontrei um Botão/Radio! ID: {b.get_attribute('id')} | Value: {b.get_attribute('value')}")

navegador.quit()