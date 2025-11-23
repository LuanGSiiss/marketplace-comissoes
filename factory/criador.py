from strategies.regras import ComissaoPorcentagem, ComissaoFixa

class ComissaoFactory:
    @staticmethod
    def criar_estrategia(tipo):
        if tipo == "1":
            return ComissaoPorcentagem()
        elif tipo == "2":
            return ComissaoFixa()
        else:
            return None