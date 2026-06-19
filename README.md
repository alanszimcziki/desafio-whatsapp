# Envio de mensagens WhatsApp com Supabase e Z-API

## Descrição

Projeto em Python que busca contatos armazenados no Supabase e envia mensagens personalizadas via Z-API.

Mensagem enviada:

Olá, <nome_contato> tudo bem com você?

## Estrutura da tabela

Tabela: contatos

Campos:

* id
* nome
* telefone

Exemplo:

| id | nome   | telefone      |
| -- |--------| ------------- |
| 1  | fulano | 5549999999999 |

## Variáveis de ambiente

Criar um arquivo `.env`:

SUPABASE_URL=...
SUPABASE_KEY=...
ZAPI_INSTANCE_ID=...
ZAPI_TOKEN=...

## Instalação

pip install -r requirements.txt

## Execução

python main.py
