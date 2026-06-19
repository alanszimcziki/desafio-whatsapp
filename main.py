import requests
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

response = (
    supabase
    .table("contatos")
    .select("*")
    .execute()
)

def enviar_mensagem(telefone, mensagem):
    instance_id = os.getenv("ZAPI_INSTANCE_ID")
    token = os.getenv("ZAPI_TOKEN")

    url_zapi = (
        f"https://api.z-api.io/instances/"
        f"{instance_id}/token/"
        f"{token}/send-text"
    )

    payload = {
        "phone": telefone,
        "message": mensagem
    }

    resposta = requests.post(url_zapi, json=payload)

    print("Status:", resposta.status_code)
    print("Resposta:", resposta.text)

if not response.data:
    print("nenhum contato encontrado!")
else:
    for contato in response.data:
        enviar_mensagem(
            contato["telefone"],
            f"Olá, {contato['nome']} Tudo bem com você?"
        )