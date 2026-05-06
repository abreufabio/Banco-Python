"""
Módulo para validação de CPF
Data: 2024
Este módulo contém funções para validar, formatar e gerar CPFs brasileiros.
"""

# Importa o módulo 're' (Regular Expressions - Expressões Regulares)
# Este módulo permite trabalhar com padrões em strings
import re


def validar_cpf(cpf: str) -> bool:
    """
    Valida um CPF brasileiro
    
    O CPF é composto por 11 dígitos, onde os 2 últimos são dígitos verificadores
    calculados com base nos 9 primeiros.
    
    Args:
        cpf: String do CPF (pode conter pontos, traços ou apenas números)
    
    Returns:
        bool: True se CPF válido, False caso contrário
    """
    
    # re.sub() - Substitui padrões em strings
    # r'[^0-9]' - Expressão regular que significa: "tudo que NÃO for número de 0 a 9"
    # '' - Substitui por string vazia (remove)
    # Ou seja, remove pontos, traços, espaços e deixa apenas números
    cpf = re.sub(r'[^0-9]', '', cpf)
    
    # len() - Retorna o tamanho da string (quantos caracteres)
    # Verifica se o CPF tem exatamente 11 dígitos
    if len(cpf) != 11:
        return False  # Sai da função retornando False (CPF inválido)
    
    # .isdigit() - Verifica se todos os caracteres são dígitos numéricos
    # Retorna True se for tudo número, False se tiver letras
    if not cpf.isdigit():
        return False
    
    # set() - Cria um conjunto (coleção sem elementos duplicados)
    # Se todos os dígitos forem iguais, o conjunto terá apenas 1 elemento
    # Ex: "11111111111" vira {'1'} com tamanho 1
    if len(set(cpf)) == 1:
        return False  # CPF com todos dígitos iguais é inválido
    
    # try-except - Bloco para capturar e tratar erros
    # Se ocorrer algum erro dentro do 'try', executa o 'except'
    try:
        # === CÁLCULO DO PRIMEIRO DÍGITO VERIFICADOR ===
        
        # Variável para acumular a soma
        soma = 0
        
        # for i in range(9) - Laço que repete 9 vezes (i = 0,1,2,3,4,5,6,7,8)
        # range(9) cria uma sequência de 0 a 8
        for i in range(9):
            # int() - Converte string para número inteiro
            # cpf[i] - Acessa o caractere na posição i da string
            # (10 - i) - Peso que diminui a cada iteração: 10,9,8,7,6,5,4,3,2
            # Ex: i=0 -> 10, i=1 -> 9, i=2 -> 8, etc.
            soma += int(cpf[i]) * (10 - i)
        
        # Calcula o primeiro dígito verificador
        # (soma * 10) % 11 - Resto da divisão por 11
        # % é o operador módulo (resto da divisão)
        digito1 = (soma * 10) % 11
        
        # Se o resto for 10, o dígito verificador é 0
        if digito1 == 10:
            digito1 = 0
        
        # Compara o dígito calculado com o 10º dígito do CPF (índice 9)
        # int(cpf[9]) - Converte o 10º caractere para inteiro
        if digito1 != int(cpf[9]):
            return False  # Primeiro dígito verificador inválido
        
        # === CÁLCULO DO SEGUNDO DÍGITO VERIFICADOR ===
        
        # Reinicia a variável soma para 0
        soma = 0
        
        # for i in range(10) - Laço que repete 10 vezes (i = 0 a 9)
        # Agora inclui o primeiro dígito verificador no cálculo
        for i in range(10):
            # (11 - i) - Peso: 11,10,9,8,7,6,5,4,3,2
            # Soma multiplicando cada dígito pelo seu peso
            soma += int(cpf[i]) * (11 - i)
        
        # Calcula o segundo dígito verificador
        digito2 = (soma * 10) % 11
        
        # Se for 10, vira 0
        if digito2 == 10:
            digito2 = 0
        
        # Compara com o último dígito do CPF (índice 10 - 11º caractere)
        if digito2 != int(cpf[10]):
            return False  # Segundo dígito verificador inválido
        
        # Se passou por todas as validações, CPF é válido
        return True
        
    except (ValueError, IndexError):
        # ValueError: Se tentar converter letra para número
        # IndexError: Se tentar acessar posição que não existe na string
        return False  # Em caso de qualquer erro, CPF é inválido


def formatar_cpf(cpf: str) -> str:
    """
    Formata um CPF no padrão XXX.XXX.XXX-XX
    
    Args:
        cpf: String do CPF (pode conter ou não formatação)
    
    Returns:
        str: CPF formatado ou string vazia se inválido
    """
    # Remove tudo que não é número
    cpf = re.sub(r'[^0-9]', '', cpf)
    
    # Verifica se tem 11 dígitos
    if len(cpf) == 11:
        # f-string - Formatação de strings do Python 3.6+
        # {cpf[:3]} - Os 3 primeiros caracteres (índices 0,1,2)
        # {cpf[3:6]} - Do índice 3 até o 5 (3,4,5)
        # {cpf[6:9]} - Do índice 6 até o 8 (6,7,8)
        # {cpf[9:]} - Do índice 9 até o fim (9,10)
        return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"
    
    # Se não tem 11 dígitos, retorna o CPF original sem formatação
    return cpf


def gerar_cpf_valido() -> str:
    """
    Gera um CPF válido para testes
    
    Returns:
        str: CPF válido sem formatação (11 dígitos)
    """
    # Importa a função randint do módulo random
    # randint(a, b) - Gera número aleatório entre a e b (inclusive)
    from random import randint
    
    # List comprehension - Cria lista de 9 números aleatórios
    # [randint(0, 9) for _ in range(9)] - Executa randint 9 vezes
    # O _ é uma variável descartável (não usamos seu valor)
    cpf = [randint(0, 9) for _ in range(9)]
    
    # Calcula primeiro dígito
    # sum() - Soma todos os elementos de uma lista
    # enumerate() - Retorna índice e valor de cada elemento
    # Usamos compreensão de lista com condicional
    soma = sum(cpf[i] * (10 - i) for i in range(9))
    digito1 = (soma * 10) % 11
    if digito1 == 10:
        digito1 = 0
    
    # append() - Adiciona elemento ao final da lista
    cpf.append(digito1)
    
    # Calcula segundo dígito
    soma = sum(cpf[i] * (11 - i) for i in range(10))
    digito2 = (soma * 10) % 11
    if digito2 == 10:
        digito2 = 0
    cpf.append(digito2)
    
    # join() - Junta todos os elementos da lista em uma string
    # map(str, cpf) - Converte cada número para string
    # '' - Separador vazio (junta sem espaços)
    return ''.join(map(str, cpf))


# __name__ é uma variável especial do Python
# Se este arquivo for executado diretamente, __name__ será "__main__"
# Se for importado como módulo, __name__ será o nome do módulo ("cpf_validator")
if __name__ == "__main__":
    # Bloco de testes - só executa se rodar este arquivo diretamente
    
    print("=== TESTES DO VALIDADOR DE CPF ===\n")
    
    # Lista de CPFs para teste
    cpfs_teste = [
        "529.982.247-25",  # CPF válido (exemplo real)
        "111.111.111-11",  # CPF inválido (dígitos iguais)
        "123.456.789-09",  # CPF inválido (dígitos verificadores errados)
        "52998224725",      # CPF válido sem formatação
    ]
    
    # for - Percorre cada CPF na lista
    for cpf in cpfs_teste:
        # Chama a função de validação
        valido = validar_cpf(cpf)
        
        # Operador ternário: valor_se_verdadeiro if condição else valor_se_falso
        status = "✅ VÁLIDO" if valido else "❌ INVÁLIDO"
        
        # Exibe resultado
        print(f"{status}: {cpf} -> {formatar_cpf(cpf)}")
    
    print(f"\n🔧 CPF gerado para teste: {gerar_cpf_valido()}")