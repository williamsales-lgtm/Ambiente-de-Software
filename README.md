# API com Banco de Dados (Docker Volumes & Networks)

Projeto desenvolvido na **Aula 05 - Ambientes de Software** (IFCE), focado na containerização de uma API em **Flask** integrada a um banco de dados **PostgreSQL**, utilizando **Docker Networks** para comunicação isolada e **Docker Volumes** para persistência de dados.

---

## Objetivo e Regras da Arquitetura

* **Persistência:** Contabilizar acessos à rota `/visitas` em um banco PostgreSQL sem perder os dados caso o container do banco seja removido e recriado.
* **Isolamento de Rede:** O banco de dados (`db`) não expõe portas para a máquina host (sem flag `-p`). Apenas os containers conectados à rede `rede-api` conseguem se comunicar com ele pelo hostname `db`.
* **Configuração Dinâmica:** A string de conexão é injetada via variável de ambiente (`DATABASE_URL`).

---

## Estrutura do Projeto

```text
api-banco/
├── app.py              # Código da API Flask + conexão PostgreSQL (psycopg)
├── requirements.txt    # Dependências Python (Flask e psycopg[binary])
├── Dockerfile          # Receita de build da imagem da API
├── .dockerignore       # Arquivos ignorados no contexto de build
└── README.md           # Documentação do projeto
```

---

## Como Executar (PowerShell)

### 1. Criar a Rede e o Volume
```powershell
docker network create rede-api
docker volume create dados-db
```

### 2. Subir o Container do PostgreSQL
```powershell
docker run -d --name db `
  --network rede-api `
  -e POSTGRES_PASSWORD=senha123 `
  -v dados-db:/var/lib/postgresql/data `
  postgres:16
```

### 3. Construir e Subir a API
```powershell
docker build -t api-banco:1.0 .

docker run -d --name api `
  --network rede-api `
  -p 8080:3000 `
  -e DATABASE_URL=postgresql://postgres:senha123@db:5432/postgres `
  api-banco:1.0
```

### 4. Subir o Painel Adminer (Desafio 1)
```powershell
docker run -d --name adminer `
  --network rede-api `
  -p 8082:8080 `
  adminer
```
* **Acesso:** `http://localhost:8082`
* **Sistema:** PostgreSQL | **Servidor:** `db` | **Usuário:** `postgres` | **Senha:** `senha123`

---

## Rotas da API

| Rota | Método | Descrição | Resposta Esperada |
| :--- | :--- | :--- | :--- |
| `/` | `GET` | Verifica se a API está online | `"API com banco de dados!"` |
| `/visitas` | `GET` | Cria a tabela (se não existir), insere um registro e retorna o total | `{"visitas": 1}` |

---

## Teste de Persistência e Desafios

### Teste de Persistência
1. Ao acessar `http://localhost:8080/visitas` 5 vezes, o contador chega a `{"visitas": 5}`.
2. Ao remover o container com `docker rm -f db`, o acesso a `/visitas` retorna **Erro 500**, pois a API não encontra o host `db` na rede.
3. Ao recriar o container `db` apontando para o mesmo volume (`-v dados-db:/var/lib/postgresql/data`), o próximo acesso retorna **`{"visitas": 6}`**, comprovando que os dados persistiram fora do ciclo de vida do container.
   * *Nota:* Se o `-v` tivesse sido omitido, o Docker criaria um volume anônimo novo e a contagem reiniciaria em `{"visitas": 1}`.

### Desafio 1 — Perguntas sobre o Adminer
* **O Adminer precisou de `-p`? E o banco?**
  O Adminer precisou (`-p 8082:8080`) porque é acessado externamente pelo navegador do host. O banco (`db`) não precisou, pois recebe conexões apenas internamente pela rede `rede-api`.
* **Por que o servidor é `db` e não `localhost`?**
  Dentro de um container, `localhost` aponta para o próprio container, não para o host nem para outros containers. Como ambos estão na `rede-api`, o DNS interno do Docker resolve o nome do container (`db`) para o IP interno correspondente.

### Desafio 2 — Diagnóstico de Problemas
* **Situação A (`@localhost:5432` na `DATABASE_URL`):**
  * **Problema:** Endereço incorreto. A API tenta conectar a um PostgreSQL dentro do próprio container `api`, resultando em *Connection refused*.
  * **Correção:** Alterar o host da URL para o nome do container do banco (`@db:5432`).
* **Situação B (Recriou o banco sem `--network rede-api`):**
  * **Problema:** Isolamento de rede. O container `db` caiu na rede padrão `bridge`, ficando invisível para o DNS da `rede-api` (*Name or service not known*).
  * **Correção:** Remover o container `db` e recriá-lo incluindo `--network rede-api` (ou conectar via `docker network connect rede-api db`).
* **Situação C (Recriou o banco com `-v dados_db:...`):**
  * **Problema:** Erro de digitação no nome do volume (`dados_db` com *underline* em vez de `dados-db` com *hífen*). O Docker criou um volume novo e vazio.
  * **Correção:** Remover o container e recriá-lo referenciando exatamente o volume original (`-v dados-db:/var/lib/postgresql/data`).

### Questão Final — Diferença entre `docker rm -f db` e `docker volume rm dados-db`
* **`docker rm -f db`:** Remove apenas a instância em execução (o container) do PostgreSQL. Os dados gravados no disco permanecem salvos de forma segura no volume `dados-db`, permitindo que um novo container assuma a contagem de visitas de onde parou.
* **`docker volume rm dados-db`:** Apaga permanentemente o armazenamento persistente no host onde ficam os arquivos do banco de dados. No projeto, executar esse comando destrói a tabela `visitas` e zera todo o histórico de acessos de forma irreversível.

---