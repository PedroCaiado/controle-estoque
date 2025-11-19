#   SISTEMA DE CONTROLE DE ESTOQUE

CATEGORIAS = ("Áudio", "Vídeo", "Iluminação", "Acessórios", "Geral")

produtos = []  # Lista que vai guardar os dicionários de produtos
proximo_codigo = 1  # Código automático para os produtos


def linha(tam=40):
    return "-" * tam


while True:
    print(linha())
    print("   SISTEMA DE CONTROLE DE ESTOQUE   ")
    print(linha())
    print("[1] Cadastrar produto")
    print("[2] Listar produtos")
    print("[3] Atualizar estoque (entrada/saída)")
    print("[4] Buscar produto")
    print("[5] Resumo do estoque")
    print("[6] Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        # ===== CADASTRAR PRODUTO =====
        global_nome_valido = False
        while not global_nome_valido:
            nome = input("Nome do produto: ").strip()
            if nome == "":
                print("❌ O nome não pode ser vazio!")
            else:
                global_nome_valido = True

        # Mostrar categorias (loop aninhado: índice + valor)
        print("\nCategorias disponíveis:")
        for i, cat in enumerate(CATEGORIAS):
            print(f"[{i}] {cat}")
        while True:
            try:
                indice_categoria = int(input("Escolha o número da categoria: "))
                if 0 <= indice_categoria < len(CATEGORIAS):
                    categoria = CATEGORIAS[indice_categoria]
                    break
                else:
                    print("❌ Categoria inválida, tente novamente.")
            except ValueError:
                print("❌ Digite um número válido para a categoria.")

        # Preço e quantidade
        while True:
            try:
                preco = float(input("Preço (R$): ").replace(",", "."))
                if preco < 0:
                    print("❌ O preço não pode ser negativo.")
                else:
                    break
            except ValueError:
                print("❌ Digite um valor numérico para o preço.")

        while True:
            try:
                quantidade = int(input("Quantidade em estoque: "))
                if quantidade < 0:
                    print("❌ A quantidade não pode ser negativa.")
                else:
                    break
            except ValueError:
                print("❌ Digite um número inteiro para a quantidade.")

        # Criar dicionário do produto
        produto = {
            "codigo": proximo_codigo,
            "nome": nome,
            "categoria": categoria,
            "preco": preco,
            "quantidade": quantidade
        }

        produtos.append(produto)
        print(f"\n✅ Produto '{nome}' cadastrado com sucesso! Código: {proximo_codigo}")
        proximo_codigo += 1

    elif opcao == "2":
        # ===== LISTAR PRODUTOS =====
        print("\nLISTA DE PRODUTOS")
        print(linha())
        if not produtos:
            print("Nenhum produto cadastrado.")
        else:
            print(f"{'CÓD':<5} {'NOME':<20} {'CAT':<12} {'QTD':<5} {'PREÇO':>10}")
            print(linha(60))
            for p in produtos:
                print(f"{p['codigo']:<5} {p['nome']:<20} {p['categoria']:<12} {p['quantidade']:<5} R$ {p['preco']:>7.2f}")

    elif opcao == "3":
        # ===== ATUALIZAR ESTOQUE =====
        if not produtos:
            print("⚠ Não há produtos cadastrados para atualizar.")
        else:
            try:
                cod = int(input("Digite o código do produto: "))
            except ValueError:
                print("❌ Código inválido.")
                continue

            # Procurar o produto pelo código
            produto_encontrado = None
            for p in produtos:
                if p["codigo"] == cod:
                    produto_encontrado = p
                    break

            if produto_encontrado is None:
                print("❌ Produto não encontrado.")
            else:
                print(f"Produto selecionado: {produto_encontrado['nome']} (Qtd atual: {produto_encontrado['quantidade']})")
                print("[1] Entrada de estoque (adicionar)")
                print("[2] Saída de estoque (remover)")
                tipo = input("Escolha o tipo de movimentação: ")

                try:
                    qtd = int(input("Quantidade: "))
                except ValueError:
                    print("❌ Quantidade inválida.")
                    continue

                if qtd <= 0:
                    print("❌ A quantidade deve ser maior que zero.")
                else:
                    if tipo == "1":
                        produto_encontrado["quantidade"] += qtd
                        print(f"✅ Entrada registrada. Nova quantidade: {produto_encontrado['quantidade']}")
                    elif tipo == "2":
                        if qtd > produto_encontrado["quantidade"]:
                            print("❌ Não há estoque suficiente para essa saída.")
                        else:
                            produto_encontrado["quantidade"] -= qtd
                            print(f"✅ Saída registrada. Nova quantidade: {produto_encontrado['quantidade']}")
                    else:
                        print("❌ Tipo de movimentação inválido.")

    elif opcao == "4":
        # ===== BUSCAR PRODUTO =====
        if not produtos:
            print("⚠ Não há produtos cadastrados para buscar.")
        else:
            print("[1] Buscar por código")
            print("[2] Buscar por nome")
            tipo_busca = input("Escolha o tipo de busca: ")

            if tipo_busca == "1":
                try:
                    cod = int(input("Digite o código: "))
                except ValueError:
                    print("❌ Código inválido.")
                    continue

                achou = False
                for p in produtos:
                    if p["codigo"] == cod:
                        print("\n✅ Produto encontrado:")
                        print(f"Código: {p['codigo']}")
                        print(f"Nome: {p['nome']}")
                        print(f"Categoria: {p['categoria']}")
                        print(f"Quantidade: {p['quantidade']}")
                        print(f"Preço: R$ {p['preco']:.2f}")
                        achou = True
                        break
                if not achou:
                    print("❌ Nenhum produto com esse código.")

            elif tipo_busca == "2":
                termo = input("Digite parte do nome: ").strip().lower()
                encontrados = []
                for p in produtos:
                    if termo in p["nome"].lower():
                        encontrados.append(p)

                if not encontrados:
                    print("❌ Nenhum produto encontrado com esse nome.")
                else:
                    print("\nProdutos encontrados:")
                    print(f"{'CÓD':<5} {'NOME':<20} {'CAT':<12} {'QTD':<5} {'PREÇO':>10}")
                    print(linha(60))
                    for p in encontrados:
                        print(f"{p['codigo']:<5} {p['nome']:<20} {p['categoria']:<12} {p['quantidade']:<5} R$ {p['preco']:>7.2f}")
            else:
                print("❌ Opção de busca inválida.")

    elif opcao == "5":
        # ===== RESUMO DO ESTOQUE =====
        if not produtos:
            print("⚠ Não há produtos no estoque.")
        else:
            qtd_total_itens = 0
            valor_total = 0.0

            # Loop para somar quantidade e valor total
            for p in produtos:
                qtd_total_itens += p["quantidade"]
                valor_total += p["quantidade"] * p["preco"]

            print("\nRESUMO DO ESTOQUE")
            print(linha())
            print(f"Quantidade total de unidades: {qtd_total_itens}")
            print(f"Valor total estimado do estoque: R$ {valor_total:.2f}")
            print(linha())

    elif opcao == "6":
        print("Encerrando o sistema... Até mais! 👋")
        break

    else:
        print("❌ Opção inválida. Tente novamente.")
