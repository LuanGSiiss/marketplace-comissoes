# Marketplace de Comissões

**Desenvolvido por:** Luan Gerber Siiss | @LuanGSiiss

## Problema
O sistema precisa calcular comissões de vendas de formas diferentes (fixa ou porcentagem) dependendo da meta ou contrato do vendedor, além de manter um log centralizado de operações.

## Padrões Escolhidos

### 1. Singleton (Infraestrutura)
* **Onde:** `infra/logger.py`
* **Justificativa:** Necessidade de ter um ponto único de acesso aos logs para evitar conflitos de escrita e centralizar o histórico da aplicação em execução.

### 2. Strategy (Regra de Negócio)
* **Onde:** `strategies/`
* **Justificativa:** O cálculo de comissão varia. O Strategy permite encapsular cada algoritmo (Porcentagem, Fixo) em classes separadas, facilitando a manutenção e evitando condicionais complexas (`if/else`) no código principal.

### 3. Factory Method (Criação)
* **Onde:** `factory/criador.py`
* **Justificativa:** O menu recebe apenas uma opção numérica ("1" ou "2"). A Factory converte essa opção na instância correta da Estratégia, desacoplando o menu das classes concretas.

# 3. Diagrama de Classes (Mermaid)

```mermaid
classDiagram
    %% Factory Method
    class ComissaoFactory {
        +criar_estrategia(tipo) IComissao
    }

    %% Strategy Interface
    class IComissao {
        <<Interface>>
        +calcular(valor_venda) float
    }

    %% Concrete Strategies
    class ComissaoPorcentagem {
        +calcular(valor_venda)
    }
    class ComissaoFixa {
        +calcular(valor_venda)
    }

    %% Singleton
    class Logger {
        -static _instance
        +log(mensagem)
        +get_logs()
    }

    %% Relationships
    ComissaoFactory ..> IComissao : Cria
    ComissaoPorcentagem ..|> IComissao : Implementa
    ComissaoFixa ..|> IComissao : Implementa
    App ..> ComissaoFactory : Usa
    App ..> Logger : Usa
```

## Decisões de Design

### Linguagem: 
Python foi escolhido pela sua clareza sintática e facilidade na implementação de conceitos de Orientação a Objetos.

### Estrutura de Pastas: 
O projeto foi separado em camadas (domain, infra, strategies, factory, app) para respeitar o princípio da Separação de Responsabilidades (SoC).

### Injeção de Dependência:
O sistema principal (main.py) recebe a estratégia pronta da Factory, não precisando conhecer a implementação concreta da regra de cálculo.


## Limitações

### Persistência de Dados:
O sistema utiliza armazenamento em memória (listas). Ao fechar o programa, os dados de logs e vendas são perdidos.

### Interface:
A interface é via linha de comando (CLI), o que limita a usabilidade para usuários não técnicos.

## Próximos Passos

### Banco de Dados
Implementar SQLite ou PostgreSQL para salvar o histórico de logs e vendas permanentemente.

## Como Rodar
1. Certifique-se de ter Python instalado.
2. Execute o menu: `python app/main.py`
3. Execute os testes: `python -m unittest tests/test_padroes.py`



