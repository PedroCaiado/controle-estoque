# controle-estoque
📦 Sistema de Controle de Estoque (Terminal)

Aplicação de terminal desenvolvida em Python para gerenciamento básico de estoque.
Permite cadastrar, listar, buscar e atualizar produtos de forma rápida e simples, sem necessidade de interface gráfica.

🧩 Funcionalidades

Cadastro de novos produtos

Listagem completa em formato tabular

Busca por nome ou código

Atualização de estoque (entrada ou saída)

Categorias pré-definidas

Resumo geral do estoque:

Quantidade total de itens

Valor total estimado

📋 Requisitos

Python 3.8+

Não há dependências externas

🚀 Instalação

Clone o repositório:

git clone https://github.com/PedroCaiado/controle-estoque


Acesse o diretório:

cd controle-estoque


Execute o programa:

python estoque.py

▶️ Como usar

Ao iniciar a aplicação, o menu principal será exibido:

----------------------------------------
      SISTEMA DE CONTROLE DE ESTOQUE
----------------------------------------
[1] Cadastrar produto

[2] Listar produtos

[3] Atualizar estoque

[4] Buscar produto

[5] Resumo do estoque

[6] Sair

1️⃣ Cadastrar produto

O sistema solicitará:

Nome

Categoria (selecionada por número)

Preço

Quantidade

O código do produto é gerado automaticamente.

2️⃣ Listar produtos

Exibe uma tabela contendo todos os itens:

CÓD   NOME                 CAT          QTD   PREÇO
1     Cabo HDMI            Vídeo        12    R$ 49.90
2     Microfone Dinâmico   Áudio        05    R$ 199.00

3️⃣ Atualizar estoque

Permite realizar:

Entrada → adiciona quantidade

Saída → remove quantidade

O sistema impede saídas maiores que o estoque atual.

4️⃣ Buscar produto

Duas opções:

Buscar por código

Buscar por nome (aceita trechos parciais)

Exemplo:

Digite parte do nome: micro
Resultados:
2   Microfone Dinâmico   Áudio   5   R$ 199.00

5️⃣ Resumo do estoque

Gera um relatório com informações gerais:

Quantidade total: 47 itens
Valor total estimado: R$ 3.274,70

📁 Estrutura
controle-estoque/

│

├── estoque.py        # Código principal da aplicação

└── README.md         # Documentação


🧑‍💻 Autor

Pedro Caiado

💼 https://www.linkedin.com/in/pedro-caiado
