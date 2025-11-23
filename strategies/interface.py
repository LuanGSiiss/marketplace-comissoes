from abc import ABC, abstractmethod

class IComissao(ABC):
    @abstractmethod
    def calcular(self, valor_venda):
        pass