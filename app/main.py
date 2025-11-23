import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.venda import Venda
from factory.criador import ComissaoFactory
from infra.logger import Logger

def main():
    logger = Logger() # Singleton
    logger.log("Iniciando sistema Marketplace...")

    while True:
        print("\n=== SISTEMA DE COMISSÕES ===")
        print("1. Nova Venda (Comissão Porcentagem 10%)")
        print("2. Nova Venda (Comissão Fixa R$ 50)")
        print("3. Ver Logs do Sistema")
        print("0. Sair")
        print("-" * 30)
        print("Desenvolvido por: Luan Gerber Siiss") 
        print("-" * 30)

        opcao = input("Escolha: ")

        if opcao == '0':
            break
        
        elif opcao == '3':
            print("\n--- Histórico de Logs ---")
            for l in logger.get_logs():
                print(l)

        elif opcao in ['1', '2']:
            try:
                valor = float(input("Qual o valor da venda? R$ "))
                venda = Venda(valor, "Vendedor A")

                # 1. FACTORY cria a estratégia baseada na opção
                estrategia = ComissaoFactory.criar_estrategia(opcao)

                # 2. STRATEGY calcula sem saber qual regra é
                comissao = estrategia.calcular(venda.valor)

                print(f"\n>> Sucesso! Comissão gerada: R$ {comissao:.2f}")
                logger.log(f"Venda: {valor} | Comissão: {comissao}")

            except ValueError:
                print("Erro: Digite um número válido.")
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()