"""
Módulo do Sistema Bancário
Data: 2024

Este módulo contém a classe ContaBancaria e funções para operações bancárias.
"""

# Importa datetime para trabalhar com datas e horas
from datetime import datetime
# Importa Optional, List, Dict para type hints (dicas de tipo)
# Optional: valor pode ser None
# List: lista de elementos
# Dict: dicionário (chave -> valor)
from typing import Optional, List, Dict


class ContaBancaria:
    """
    Classe que representa uma conta bancária
    
    Uma classe é um "molde" para criar objetos.
    Encapsula dados (atributos) e comportamentos (métodos).
    """
    
    # Método construtor - executado quando um novo objeto é criado
    # self é uma referência ao próprio objeto (como "this" em outras linguagens)
    # __init__ é um método especial (dunder method - double underscore)
    def __init__(self, titular: str = "Usuário", saldo_inicial: float = 0):
        """
        Construtor da classe ContaBancaria
        
        Args:
            titular: Nome do titular da conta (padrão: "Usuário")
            saldo_inicial: Saldo inicial da conta (padrão: 0)
        """
        
        # Atributos de instância (pertencem a cada objeto individualmente)
        # self.atributo = valor - define um atributo do objeto
        self.titular = titular  # Nome do titular
        self.saldo = saldo_inicial  # Saldo atual
        self.extrato: List[Dict] = []  # Lista vazia para armazenar transações
        self.limite_saque_diario = 500.00  # Limite máximo por saque (float)
        self.saques_realizados_hoje = 0  # Contador de saques no dia
        self.data_ultimo_saque = datetime.now().date()  # Data do último saque
        self.limite_maximo_saques = 3  # Máximo de saques por dia
    
    def _resetar_saques_diarios(self):
        """
        Método privado (começa com _) - não deve ser chamado diretamente
        Reseta o contador de saques se for um novo dia
        """
        # datetime.now() - Retorna data e hora atual
        # .date() - Pega apenas a data (sem hora)
        hoje = datetime.now().date()
        
        # Compara a data de hoje com a data do último saque
        if hoje != self.data_ultimo_saque:
            # Se for dia diferente, reseta contador e atualiza data
            self.saques_realizados_hoje = 0
            self.data_ultimo_saque = hoje
    
    def _registrar_transacao(self, tipo: str, valor: float, descricao: str = ""):
        """
        Método privado para registrar transação no extrato
        
        Args:
            tipo: Tipo da transação ("DEPÓSITO" ou "SAQUE")
            valor: Valor da transação
            descricao: Descrição opcional
        """
        # Cria um dicionário com os dados da transação
        # Dicionário: coleção de pares chave:valor
        transacao = {
            'data': datetime.now().strftime("%d/%m/%Y %H:%M:%S"),  # Formata data/hora
            'tipo': tipo,  # Tipo da operação
            'valor': valor,  # Valor movimentado
            'descricao': descricao,  # Descrição da operação
            'saldo_apos': self.saldo  # Saldo após a transação
        }
        
        # append() - Adiciona o dicionário à lista de extrato
        self.extrato.append(transacao)
    
    def ver_saldo(self) -> float:
        """Retorna o saldo atual (getter)"""
        # Método simples que só retorna o valor do atributo
        return self.saldo
    
    def depositar(self, valor: float) -> bool:
        """
        Realiza um depósito na conta
        
        Args:
            valor: Valor a ser depositado
        
        Returns:
            bool: True se depósito realizado com sucesso
        """
        # Validação: valor deve ser positivo
        if valor <= 0:
            # \n - Quebra de linha (newline)
            print("\n❌ ERRO: O valor do depósito deve ser positivo!")
            return False  # Sai da função retornando False (falha)
        
        # Soma o valor ao saldo
        self.saldo += valor  # Equivalente a: self.saldo = self.saldo + valor
        
        # Registra a transação no extrato
        self._registrar_transacao('DEPÓSITO', valor, f"Depósito de R$ {valor:.2f}")
        
        # Exibe mensagem de sucesso
        # :.2f - Formata número com 2 casas decimais (float)
        print(f"\n✅ Depósito de R$ {valor:.2f} realizado com sucesso!")
        print(f"💰 Novo saldo: R$ {self.saldo:.2f}")
        
        return True  # Retorna True (sucesso)
    
    def sacar(self, valor: float) -> bool:
        """
        Realiza um saque da conta
        
        Args:
            valor: Valor a ser sacado
        
        Returns:
            bool: True se saque realizado com sucesso
        """
        # Chama método privado para resetar contador diário
        self._resetar_saques_diarios()
        
        # === VALIDAÇÕES ===
        
        # 1. Valor deve ser positivo
        if valor <= 0:
            print("\n❌ ERRO: O valor do saque deve ser positivo!")
            return False
        
        # 2. Saldo suficiente
        if valor > self.saldo:
            print(f"\n❌ ERRO: Saldo insuficiente!")
            print(f"💰 Saldo atual: R$ {self.saldo:.2f}")
            print(f"💸 Valor solicitado: R$ {valor:.2f}")
            return False
        
        # 3. Limite por saque
        if valor > self.limite_saque_diario:
            print(f"\n❌ ERRO: Valor acima do limite permitido por saque!")
            print(f"💳 Limite máximo por saque: R$ {self.limite_saque_diario:.2f}")
            return False
        
        # 4. Limite diário de saques
        if self.saques_realizados_hoje >= self.limite_maximo_saques:
            print(f"\n❌ ERRO: Limite diário de saques atingido!")
            print(f"🏧 Limite máximo: {self.limite_maximo_saques} saques por dia")
            return False
        
        # === REALIZA O SAQUE ===
        
        # Subtrai o valor do saldo
        self.saldo -= valor  # Equivalente: self.saldo = self.saldo - valor
        
        # Incrementa contador de saques (++ não existe em Python)
        self.saques_realizados_hoje += 1  # Adiciona 1 ao contador
        
        # Registra transação
        self._registrar_transacao('SAQUE', valor, f"Saque de R$ {valor:.2f}")
        
        # Exibe mensagens de sucesso
        print(f"\n✅ Saque de R$ {valor:.2f} realizado com sucesso!")
        print(f"💰 Novo saldo: R$ {self.saldo:.2f}")
        
        # Calcula saques restantes
        saques_restantes = self.limite_maximo_saques - self.saques_realizados_hoje
        print(f"🏧 Saques restantes hoje: {saques_restantes}")
        
        return True
    
    def exibir_extrato(self, ultimas_n: Optional[int] = None):
        """
        Exibe o extrato da conta
        
        Args:
            ultimas_n: Número de últimas transações a mostrar (None = todas)
        """
        
        # Verifica se há transações no extrato
        # if not lista: Verifica se lista está vazia
        if not self.extrato:
            print("\n📋 Nenhuma transação realizada ainda.")
            return  # Sai da função
        
        # Cabeçalho do extrato
        print("\n" + "="*60)  # = repetido 60 vezes
        print(f"📋 EXTRATO BANCÁRIO")
        print(f"👤 Titular: {self.titular}")
        print("="*60)
        
        # Determina quais transações mostrar
        # Operador ternário para escolher lista
        if ultimas_n is None:
            transacoes = self.extrato  # Todas as transações
        else:
            # [-ultimas_n:] - Pega as últimas n transações
            # Slice (fatia) de lista: lista[início:fim]
            # Índices negativos contam do final
            transacoes = self.extrato[-ultimas_n:]
        
        # Loop para exibir cada transação
        for transacao in transacoes:
            # Acessa valores do dicionário por suas chaves
            # :10 - Alinha texto em 10 caracteres (formatação)
            # :8.2f - Número com 8 posições e 2 decimais
            print(f"{transacao['data']} | {transacao['tipo']:10} | "
                  f"R$ {transacao['valor']:8.2f} | "
                  f"Saldo: R$ {transacao['saldo_apos']:.2f}")
        
        # Rodapé do extrato
        print("="*60)
        print(f"💰 SALDO ATUAL: R$ {self.saldo:.2f}")
        
        # Exibe saques disponíveis
        saques_restantes = self.limite_maximo_saques - self.saques_realizados_hoje
        print(f"🏧 Saques disponíveis hoje: {saques_restantes}")
        print("="*60)


def menu_banco(conta: ContaBancaria):
    """
    Exibe o menu principal do banco
    
    Args:
        conta: Objeto ContaBancaria já autenticado
    """
    
    # Loop infinito (só sai quando break é chamado)
    while True:
        # Exibe menu formatado
        print("\n" + "="*50)
        print("🏦 BANCO PYTHON - Menu Principal")
        print("="*50)
        print("1️⃣  📊 Ver Saldo")
        print("2️⃣  💵 Depositar")
        print("3️⃣  💸 Sacar")
        print("4️⃣  📋 Ver Extrato")
        print("5️⃣  🚪 Sair")
        print("="*50)
        
        # input() - Lê string digitada pelo usuário
        # .strip() - Remove espaços no início e fim
        opcao = input("👉 Escolha uma opção: ").strip()
        
        # Estrutura condicional if-elif-else
        if opcao == "1":
            # Chama método ver_saldo()
            print(f"\n💰 Saldo atual: R$ {conta.ver_saldo():.2f}")
        
        elif opcao == "2":
            try:
                # float() - Converte string para número decimal
                valor = float(input("\n💵 Valor para depositar: R$ "))
                conta.depositar(valor)  # Chama método depositar
            except ValueError:
                # Se digitar letras ou formato inválido
                print("\n❌ ERRO: Digite um valor numérico válido!")
        
        elif opcao == "3":
            try:
                valor = float(input("\n💸 Valor para sacar: R$ "))
                conta.sacar(valor)  # Chama método sacar
            except ValueError:
                print("\n❌ ERRO: Digite um valor numérico válido!")
        
        elif opcao == "4":
            try:
                n = input("\nMostrar últimas quantas transações? (Enter para todas): ")
                
                # if n.strip(): Verifica se não está vazio
                if n.strip():
                    # int() - Converte string para inteiro
                    conta.exibir_extrato(int(n))
                else:
                    conta.exibir_extrato()  # Todas transações
            except ValueError:
                print("\n❌ ERRO: Digite um número válido!")
                conta.exibir_extrato()
        
        elif opcao == "5":
            # Sai do sistema
            print("\n👋 Obrigado por usar o Banco Python!")
            print("Volte sempre! 🏦")
            break  # Interrompe o loop while
        
        else:
            # Opção inválida
            print("\n❌ ERRO: Opção inválida!")
            print("Digite um número de 1 a 5.")


# Bloco de teste do módulo
if __name__ == "__main__":
    print("=== TESTE DO MÓDULO BANCÁRIO ===")
    
    # Cria objeto ContaBancaria
    # "Usuário Teste" - titular, 1000.00 - saldo inicial
    conta_teste = ContaBancaria("Usuário Teste", 1000.00)
    
    print(f"Conta criada: {conta_teste.titular}")
    print(f"Saldo inicial: R$ {conta_teste.saldo:.2f}")
    
    # Testes rápidos
    conta_teste.depositar(500)  # Deposita R$ 500
    conta_teste.sacar(200)      # Saca R$ 200
    conta_teste.ver_saldo()     # Verifica saldo