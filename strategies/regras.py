from strategies.interface import IComissao

# Estratégia 1: Ganha 10% do valor
class ComissaoPorcentagem(IComissao):
    def calcular(self, valor_venda):
        return valor_venda * 0.10

# Estratégia 2: Ganha valor fixo (ex: R$ 50) independente da venda
class ComissaoFixa(IComissao):
    def calcular(self, valor_venda):
        return 50.00