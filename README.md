# MC-Backend

[![Version](https://img.shields.io/pypi/v/maria-cacau-backend?label=version&color=orange)](https://pypi.org/project/maria-cacau-backend/)
![Python](https://img.shields.io/badge/python-3.13+-blue?logo=python)
[![License](https://img.shields.io/badge/license-CC%20BY--NC%204.0-brightgreen)](https://github.com/Maria-Cacau/MC-Backend/blob/main/LICENSE)

Backend do app da Maria Cacau: lê a planilha de pedidos, calcula as entregas e os pagamentos, e envia vendas
para a Meta. É um pacote Python que o app chama no próprio processo, sem servidor.

<details>
<summary>Índice</summary>

- [Instalar](#instalar)
- [Uso rápido](#uso-rápido)
- [Rodar o código](#rodar-o-código)
- [Documentação](#documentação)

</details>

## Instalar

Precisa do Python 3.13 ou mais novo.

```bash
pip install maria-cacau-backend
```

## Uso rápido

```python
from maria_cacau_backend import BackendServer, Environment, HTTPRequest

server = BackendServer(Environment.TEST)  # dados fictícios, sem rede
response = server.execute(HTTPRequest("/address/01001-000"))

print(response.status_code, response.json()["city"])  # 200 São Paulo
```

Sem argumento, `BackendServer()` usa o ambiente de produção.

## Rodar o código

```bash
# Instala o pacote com as dependências de teste
python -m pip install -e ".[test]"

# Roda os testes
python -m pytest

# Confere a descrição da API
npx --yes @redocly/cli lint openapi.yaml
```

## Documentação

- [Referência da API](https://maria-cacau.github.io/MC-Backend/): rotas, parâmetros, respostas e erros
- [Maria-Cacau-Docs](https://github.com/Maria-Cacau/Maria-Cacau-Docs/blob/main/backend/overview.md): arquitetura e
  como criar uma rota
- [Planilha de teste](https://github.com/Maria-Cacau/MC-Backend/blob/main/tools/sheet/README.md): pedidos fictícios
  no Google, para testar o app conectado

## Autor

<table>
    <tr>
        <td align="center">
            <a href="https://github.com/Gui25Reis">
                <img src="https://avatars1.githubusercontent.com/u/48360732" width="100px;" alt="Foto do Gui Reis no GitHub"/><br>
                <sub>
                    <b>Gui Reis</b>
                </sub>
            </a>
        </td>
    </tr>
</table>
