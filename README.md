# Meu Sistema - Aplicação Flask com Docker

Aplicação web simples desenvolvida em python com **Flask** e **Docker**, criada como atividade da disciplina de **Ambiente de Software**.

## Estrutura do projeto

```text
meu-sistema/
├── images                   # Prints dos comandos no terminal
├── app.py                   # Codigo principal da aplicação Flask
├── requirements.txt         # Dependências do projeto
├── Dockerfile               # Instruções para construção da imagem Docker
└── README.md                # Documentação do projeto
```

## Pré-requisitos
- Docker instalado e em execução na máquina.

## Como executar

### Construir a imagem Docker

Na raiz do projeto, execute o comando abaixo para gerar a imagem meu-sistema com a tag 1.0:

```Bash
docker build -t meu-sistema:1.0 .
```

### Iniciar o container

Suba o container em segundo plano (-d), mapeando a porta 8080 da máquina local para a porta 5000 do container:

```Bash
docker run -d --name sistema-web -p 8080:5000 meu-sistema:1.0
```

### Acessar a aplicação

Abra o navegador e acesse:

```Bash
http://localhost:8080
```

## Comandos úteis

- Listar containers em execução:

  ```Bash
  docker ps
  ```

- Visualizar os logs da aplicação:

  ```Bash
  docker logs sistema-web
  ```

- Parar o container:

  ```Bash
  docker stop sistema-web
  ```

- Remover o container:

  ```Bash
  docker rm sistema-web
  ```
<br>
<br>

# Entendendo o Docker

#### a) Diferença entre uma imagem e um container:

Uma imagem Docker é um molde que contém tudo o que a aplicação precisa para funcionar: código-fonte, bibliotecas, dependências e configurações.

Já o container Docker é um executável criado a partir dessa imagem, rodando de forma isolada no sistema.

#### b) Problemas com imagem antiga:

Um aluno modificou o arquivo `app.py` de sua aplicação, mas ao executar novamente um container utilizando a imagem antiga, percebeu que a alteração não apareceu.

#### Porque isso ocorreu?

Esse problema acontece porque as imagens Docker são imutáveis e contêm uma cópia estática dos arquivos feita no momento em que o build foi executado ` (COPY . .)`. Alterar o app.py na máquina não modifica uma imagem já construída. Para rodar a versão atualizada, o aluno precisa reconstruir a imagem usando `docker build` e, em seguida, criar e executar um novo container a partir dessa nova imagem