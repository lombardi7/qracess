
# Autenticação de Usuário com QR Code

Este é um projeto de exemplo que demonstra um sistema de autenticação de usuário com nome de usuário e senha, e a geração de um QR code para o usuário autenticado. O projeto é construído com Flask e utiliza o Firebase Realtime Database para armazenar as credenciais do usuário.

## Funcionalidades

- Registro de novo usuário
- Login de usuário
- Logout de usuário
- Geração de QR code para o usuário logado
- Armazenamento de credenciais de usuário no Firebase Realtime Database

## Tecnologias Utilizadas

- Python
- Flask
- Firebase Realtime Database
- qrcode
- cachelib

## Instalação e Configuração

Siga as instruções abaixo para configurar e executar o projeto em seu ambiente local.

### Pré-requisitos

- Python 3
- Conta do Firebase com o Realtime Database ativado

### 1. Clone o Repositório

```bash
git clone <URL_DO_REPOSITORIO>
cd <NOME_DO_DIRETORIO>
```

### 2. Crie e Ative o Ambiente Virtual

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Instale as Dependências

```bash
pip install -r requirements.txt
```

### 4. Configure o Firebase

1.  Crie um novo projeto no [Firebase Console](https://console.firebase.google.com/).
2.  No seu projeto, vá para **Realtime Database** e crie um novo banco de dados.
3.  Vá para **Configurações do projeto** > **Contas de serviço**.
4.  Clique em **Gerar nova chave privada** e baixe o arquivo JSON.
5.  Renomeie o arquivo JSON para `firebase-service-account.json` e coloque-o na raiz do projeto.
6.  No arquivo `main.py`, atualize a variável `databaseURL` com a URL do seu Firebase Realtime Database.

### 5. Execute a Aplicação

```bash
./devserver.sh
```

A aplicação estará disponível em `http://localhost:8080`.

## Uso

1.  Acesse `http://localhost:8080` em seu navegador.
2.  Você será redirecionado para a página de login.
3.  Se você não tiver uma conta, clique em "Cadastre-se" para criar uma nova conta.
4.  Após o login, você será redirecionado para uma página que exibe um QR code.

## Endpoints da API

- **GET /**: Redireciona para a página de login.
- **GET /login**: Exibe a página de login.
- **POST /login**: Processa o formulário de login.
- **GET /register**: Exibe a página de registro.
- **POST /register**: Processa o formulário de registro.
- **GET /qr**: Exibe a página com o QR code para o usuário logado.
- **GET /qrcode**: Retorna os dados do QR code em formato JSON.
- **GET /logout**: Faz o logout do usuário.
