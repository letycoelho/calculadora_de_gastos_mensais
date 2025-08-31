# calculadora_gastos_mensais.py

gastos = []  # onde guardamos os gastos

categorias = [
    "Mercado",
    "Viagens",
    "Contas a pagar",
    "Lazer",
    "Transporte",
    "Medicamentos",
    "Outros",
]

def ler_texto(msg: str) -> str:
    return input(msg).strip()

def ler_float(msg: str) -> float:
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("❌ Valor inválido! Digite um número.")

def escolher_categoria() -> str:
    print("\n--- CATEGORIAS DISPONÍVEIS ---")
    for i, cat in enumerate(categorias, start=1):
        print(f"{i}. {cat}")
    while True:
        op = input("Escolha o número da categoria: ").strip()
        if op.isdigit() and 1 <= int(op) <= len(categorias):
            return categorias[int(op) - 1]
        print("❌ Opção inválida. Tente novamente.")

def main():
    while True:
        print("\n=== CALCULADORA DE GASTOS ===")
        print("1. Adicionar gasto")
        print("2. Listar gastos")
        print("3. Ver total do mês")
        print("4. Relatório por categoria")
        print("5. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n--- ADICIONAR GASTO ---")
            descricao = ler_texto("Descrição do gasto: ")
            categoria = escolher_categoria()
            valor = ler_float("Valor (R$): ")

            gasto = {"descricao": descricao, "categoria": categoria, "valor": valor}
            gastos.append(gasto)
            print("✅ Gasto adicionado com sucesso!")

        elif opcao == "2":
            print("\n--- LISTA DE GASTOS ---")
            if not gastos:
                print("Nenhum gasto cadastrado ainda.")
            else:
                for i, g in enumerate(gastos, start=1):
                    print(f"{i}. {g['descricao']} | {g['categoria']} | R$ {g['valor']:.2f}")

        elif opcao == "3":
            print("\n--- TOTAL DO MÊS ---")
            if not gastos:
                print("Nenhum gasto cadastrado ainda.")
            else:
                total = sum(g["valor"] for g in gastos)
                print(f"💰 Total de gastos: R$ {total:.2f}")

        elif opcao == "4":
            print("\n--- RELATÓRIO POR CATEGORIA ---")
            if not gastos:
                print("Nenhum gasto cadastrado ainda.")
            else:
                resumo = {cat: 0.0 for cat in categorias}
                for g in gastos:
                    resumo[g["categoria"]] += g["valor"]
                for cat, total in resumo.items():
                    print(f"{cat}: R$ {total:.2f}")
                total_geral = sum(g["valor"] for g in gastos)
                print(f"\n💰 Total geral: R$ {total_geral:.2f}")

        elif opcao == "5":
            print("👋 Até logo!")
            break

        else:
            print("❌ Opção inválida.")

if __name__ == "__main__":
    main()




