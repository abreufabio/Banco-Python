"""
Sistema Bancário Principal
Data: 2024

Este é o arquivo principal que integra todos os módulos.
"""

# sys - Módulo com funções do sistema (argumentos, saída, etc.)
import sys
# os - Módulo com funções do sistema operacional (arquivos, comandos)
import os

# Adiciona o diretório atual ao path de importação do Python
# sys.path - Lista de diretórios onde Python procura por módulos
# os.path.dirname() - Pega diretório do arquivo atual
# os.path.abspath(__file__) - Caminho absoluto do arquivo atual
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Importa funções específicas dos módulos
# from modulo import funcao - Importa apenas o necessário
from cpf_validator import validar_cpf, formatar_cpf, gerar_cpf_valido
from bank import ContaBancaria, menu_banco


def limpar_tela():
    """Limpa a tela do terminal"""
    # os.name - Nome do sistema operacional
    # 'nt' - Windows (NT = Windows NT)
    # 'cls' - Comando para limpar tela no Windows
    # 'clear' - Comando para limpar tela no Linux/Mac
    # os.system() - Executa comando no terminal
    os.system('cls' if os.name == 'nt' else 'clear')


def exibir_cabecalho():
    """Exibe cabeçalho do sistema"""
    print("="*50)  # Linha de 50 igualdades
    print("🏦 SISTEMA BANCÁRIO PYTHON 🏦")
    print("="*50)


def autenticar_usuario() -> ContaBancaria:
    """
    Realiza autenticação do usuário via CPF
    
    Returns:
        ContaBancaria: Objeto da conta do usuário autenticado
    """
    tentativas = 0  # Contador de tentativas
    MAX_TENTATIVAS = 3  # Constante (nome em maiúsculo)
    
    print("\n🔐 ÁREA DE AUTENTICAÇÃO")
    print("-"*30)  # Linha de 30 traços
    
    # while - Loop enquanto condição for verdadeira
    while tentativas < MAX_TENTATIVAS:
        # input() - Lê CPF do usuário
        # .strip() - Remove espaços extras
        cpf = input("\nDigite seu CPF: ").strip()
        
        # Chama função do módulo cpf_validator
        if validar_cpf(cpf):
            # Formata CPF para exibição
            cpf_formatado = formatar_cpf(cpf)
            print(f"\n✅ CPF {cpf_formatado} válido!")
            
            # Lê nome do titular
            nome = input("Digite seu nome completo: ").strip()
            
            # Se nome estiver vazio, usa padrão
            if not nome:  # if nome == "":
                nome = "Usuário"
            
            print(f"\n🎉 Bem-vindo(a), {nome}!")
            print("🔓 Login realizado com sucesso!")
            
            # Cria conta com saldo inicial de R$ 100,00
            # float - Número decimal
            conta = ContaBancaria(nome, 100.00)
            print(f"💰 Você ganhou R$ 100,00 de bônus de boas-vindas!")
            
            return conta  # Retorna objeto da conta
            
        else:
            # CPF inválido
            tentativas += 1  # Incrementa contador
            
            # Calcula tentativas restantes
            restantes = MAX_TENTATIVAS - tentativas
            print(f"❌ CPF inválido! Tentativas restantes: {restantes}")
            
            # Verifica se acabaram as tentativas
            if tentativas == MAX_TENTATIVAS:
                print("\n🔒 Número máximo de tentativas excedido!")
                print("Sistema bloqueado por segurança.")
                
                # sys.exit(1) - Encerra programa com código de erro
                # 1 = erro, 0 = sucesso
                sys.exit(1)
    
    # Se chegou aqui, falhou (nunca deve acontecer)
    return None


def menu_principal():
    """Função principal do sistema"""
    # Limpa tela e exibe cabeçalho
    limpar_tela()
    exibir_cabecalho()
    
    # Gera CPF de exemplo para teste
    cpf_teste = gerar_cpf_valido()
    print(f"\n💡 DICA: Para teste, use este CPF válido: {formatar_cpf(cpf_teste)}")
    
    # Autentica usuário
    conta = autenticar_usuario()
    
    # Se autenticou com sucesso
    if conta:
        limpar_tela()
        exibir_cabecalho()
        print(f"\n👋 Olá, {conta.titular}!")
        
        # Inicia o menu do banco
        menu_banco(conta)
    else:
        print("\n❌ Falha na autenticação. Tente novamente mais tarde.")


# Ponto de entrada principal do programa
# O Python executa tudo que está neste bloco quando o arquivo é rodado
if __name__ == "__main__":
    try:
        # Tenta executar o menu principal
        menu_principal()
        
    except KeyboardInterrupt:
        # Ctrl+C no terminal - interrupção do usuário
        print("\n\n👋 Programa interrompido pelo usuário. Até logo!")
        sys.exit(0)  # Sai com código de sucesso
        
    except Exception as e:
        # Captura qualquer outra exceção
        # e é o objeto da exceção
        print(f"\n❌ Erro inesperado: {e}")
        sys.exit(1)  # Sai com código de erro