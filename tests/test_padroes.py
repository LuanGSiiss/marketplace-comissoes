import unittest
from infra.logger import Logger
from factory.criador import ComissaoFactory
from strategies.regras import ComissaoPorcentagem, ComissaoFixa

class TestPatterns(unittest.TestCase):

    # Teste do SINGLETON: Prova que duas variáveis apontam pro mesmo lugar
    def test_singleton_unico(self):
        log1 = Logger()
        log2 = Logger()
        self.assertIs(log1, log2) # Verifica se são o mesmo objeto memória

    # Teste do STRATEGY: Prova que o cálculo muda conforme a classe
    def test_strategy_calculo(self):
        venda_valor = 1000
        
        strategy_p = ComissaoPorcentagem()
        self.assertEqual(strategy_p.calcular(venda_valor), 100.0) # 10% de 1000
        
        strategy_f = ComissaoFixa()
        self.assertEqual(strategy_f.calcular(venda_valor), 50.0) # Sempre 50

    # Teste do FACTORY: Prova que ele devolve a classe certa
    def test_factory_criacao(self):
        obj1 = ComissaoFactory.criar_estrategia("1")
        self.assertIsInstance(obj1, ComissaoPorcentagem)

        obj2 = ComissaoFactory.criar_estrategia("2")
        self.assertIsInstance(obj2, ComissaoFixa)

if __name__ == '__main__':
    unittest.main()