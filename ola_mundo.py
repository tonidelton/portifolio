import os
import platform

# O computador se apresentando
print("--- Iniciando Automação ---")
nome_usuario = os.getlogin()
sistema = platform.system()

print(f"Olá {nome_usuario}, estou rodando no {sistema}!")

# Uma pequena tarefa: criar um arquivo de texto automaticamente
with open("checkpoint.txt", "w") as arquivo:
    arquivo.write("O script rodou com sucesso!")

print("Arquivo 'checkpoint.txt' criado na sua pasta.")