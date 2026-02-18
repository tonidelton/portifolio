import os
import time
import shutil
import pickle
import pandas as pd
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# ================= CONFIG =================
BASE_DIR = os.getcwd()
ARQUIVO_DADOS = "empresas.xlsx"

DOWNLOADS = os.path.join(BASE_DIR, "downloads")
PASTA_FINAL = os.path.join(BASE_DIR, "PGDAS_BAIXADOS")
PASTA_COOKIES = os.path.join(BASE_DIR, "cookies")
PASTA_LOGS = os.path.join(BASE_DIR, "logs")

COOKIE_FILE = os.path.join(PASTA_COOKIES, "sessao_simples.pkl")
TIMEOUT = 20

for p in [DOWNLOADS, PASTA_FINAL, PASTA_COOKIES, PASTA_LOGS]:
    os.makedirs(p, exist_ok=True)

SIMPLENACIONAL_HOME = "https://www8.receita.fazenda.gov.br/SimplesNacional/"
PGDAS_URL = "https://www8.receita.fazenda.gov.br/SimplesNacional/Aplicacoes/ATSPO/pgdasd2018.app/Declarar/Pura"

# ================= DRIVER LIMPO =================
def iniciar_driver():
    options = webdriver.ChromeOptions()

    prefs = {
        "download.default_directory": DOWNLOADS,
        "download.prompt_for_download": False,
        "plugins.always_open_pdf_externally": True,
    }
    options.add_experimental_option("prefs", prefs)

    # REMOVE SINAIS DE AUTOMAÇÃO
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    # Remove navigator.webdriver
    driver.execute_script(
        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    )

    return driver

# ================= SESSÃO =================
def obter_sessao_manual(driver):
    if os.path.exists(COOKIE_FILE):
        with open(COOKIE_FILE, "rb") as f:
            cookies = pickle.load(f)
        driver.get(SIMPLENACIONAL_HOME)
        for c in cookies:
            driver.add_cookie(c)
        driver.refresh()
        time.sleep(3)
        return True

    print("\n🔐 AÇÃO NECESSÁRIA")
    print("1️⃣ O navegador será aberto")
    print("2️⃣ Faça login MANUALMENTE no Simples Nacional")
    print("3️⃣ Após acessar o menu, volte aqui e pressione ENTER\n")

    driver.get(SIMPLENACIONAL_HOME)
    input("➡️ Pressione ENTER após concluir o login...")

    with open(COOKIE_FILE, "wb") as f:
        pickle.dump(driver.get_cookies(), f)

    print("✔ Sessão salva")
    return True

# ================= UTIL =================
def limpar_downloads():
    for f in os.listdir(DOWNLOADS):
        if f.endswith(".pdf") or f.endswith(".crdownload"):
            try:
                os.remove(os.path.join(DOWNLOADS, f))
            except:
                pass

def aguardar_pdf(timeout=60):
    while timeout > 0:
        pdfs = [f for f in os.listdir(DOWNLOADS) if f.endswith(".pdf")]
        if pdfs:
            return os.path.join(DOWNLOADS, pdfs[0])
        time.sleep(1)
        timeout -= 1
    return None

# ================= PGDAS =================
def baixar_pgdas(driver, mes, ano):
    driver.get(PGDAS_URL)
    wait = WebDriverWait(driver, TIMEOUT)

    campo = wait.until(EC.presence_of_element_located((By.ID, "pa")))
    campo.clear()
    campo.send_keys(f"{mes}{ano}")
    driver.find_element(By.ID, "btnConsultar").click()
    time.sleep(3)

    linhas = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
    if not linhas:
        return None

    limpar_downloads()
    linhas[-1].find_element(
        By.XPATH, ".//a[contains(@onclick,'Imprimir')]"
    ).click()

    time.sleep(3)
    return aguardar_pdf()

# ================= MAIN =================
def main():
    df = pd.read_excel(ARQUIVO_DADOS, dtype=str)
    driver = iniciar_driver()

    try:
        obter_sessao_manual(driver)

        for _, row in df.iterrows():
            cnpj = row["CNPJ"].zfill(14)
            pasta = os.path.join(PASTA_FINAL, cnpj)
            os.makedirs(pasta, exist_ok=True)

            datas = pd.date_range(
                start=f"{row['ANO_INICIO']}-{int(row['MES_INICIO']):02d}-01",
                end=f"{row['ANO_FIM']}-{int(row['MES_FIM']):02d}-01",
                freq="MS"
            )

            for d in datas:
                mes, ano = d.strftime("%m"), d.strftime("%Y")
                pdf = baixar_pgdas(driver, mes, ano)

                if pdf:
                    destino = os.path.join(
                        pasta, f"PGDAS_{cnpj}_{mes}_{ano}.pdf"
                    )
                    shutil.move(pdf, destino)

    finally:
        driver.quit()

    print("\n✔ PROCESSO FINALIZADO COM SUCESSO")

# ================= EXEC =================
if __name__ == "__main__":
    main()