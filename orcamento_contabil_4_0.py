import streamlit as st
import sqlite3
from fpdf import FPDF
import os

# --- CONFIGURAÇÃO DO BANCO DE DADOS ---
conn = sqlite3.connect('orcamentos.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS orcamentos 
             (cliente TEXT, servico TEXT, valor REAL, data TEXT)''')
conn.commit()

# --- INTERFACE ---
st.title("📄 Gerador de Orçamentos Profissional")

with st.form("orcamento_form"):
    cliente = st.text_input("Nome do Cliente")
    servico = st.text_area("Descrição do Serviço")
    valor = st.number_input("Valor Total (R$)", min_value=0.0, step=100.0)
    submit = st.form_submit_button("Gerar e Salvar")

if submit:
    # Salvar no Banco
    c.execute("INSERT INTO orcamentos VALUES (?, ?, ?, '2026-02-13')", (cliente, servico, valor))
    conn.commit()
    
    # Criar PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="ORÇAMENTO PROFISSIONAL", ln=True, align='C')
    pdf.ln(10)
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Cliente: {cliente}", ln=True)
    pdf.cell(200, 10, txt=f"Serviço: {servico}", ln=True)
    pdf.cell(200, 10, txt=f"Total: R$ {valor:.2f}", ln=True)
    
    # Pasta de destino
    if not os.path.exists("orcamentos_pdf"):
        os.makedirs("orcamentos_pdf")
    
    nome_arquivo = f"orcamentos_pdf/Orcamento_{cliente.replace(' ', '_')}.pdf"
    pdf.output(nome_arquivo)
    
    st.success(f"Orçamento salvo com sucesso em: {nome_arquivo}")
    st.download_button("Baixar PDF", data=open(nome_arquivo, "rb"), file_name=nome_arquivo)