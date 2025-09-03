
# Monitor de Ingressos - Santa Cruz

Este é um script em Python que monitora a disponibilidade de ingressos de um jogo do Santa Cruz.  
Quando o ingresso do setor desejado fica disponível, o script dispara uma sirene ou alerta no console.

---

## Configuração

Para não expor a chave da API, usei um arquivo `.env` para armazenar a URL da API.

1. Crie um arquivo chamado `.env` na raiz do projeto.
2. Insira a seguinte variável:

```

TICKET_API_URL=https://api-embedstore.ingresse.com/api/v1/event/<EVENT_ID>/session/0/tickets?apikey=<API_KEY>

````

> Substitua `<EVENT_ID>` pelo ID do evento e `<API_KEY>` pela sua chave de acesso.

3. O script lê essa variável para fazer as requisições à API:

```python
import os

URL = os.getenv("TICKET_API_URL")
````

---

## Como rodar

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Execute o script:

```bash
python app.py
```

O script fará uma verificação periódica e enviará alerta quando o ingresso estiver disponível.

---

**Observação:** Esse projeto é apenas um experimento pessoal e educativo. Não recomendamos o uso em produção sem autorização da API.


