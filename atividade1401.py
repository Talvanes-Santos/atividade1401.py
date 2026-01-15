
"""1 - Crie uma função que calcule a gorjeta a ser deixada em um restaurante, baseada no valor total da conta e na porcentagem de
gorjeta desejada. Calcula o valor da gorjeta baseado no total da conta e na porcentagem desejada. Parâmetros:
a - valor_conta (float): O valor total da conta
b - porcentagem_gorjeta (float): A porcentagem da gorjeta (ex: 10 para 10%)
c - retorna: float: O valor da gorjeta calculada"""

def calcular_gorjeta(valor_conta, porcentagem_gorjeta):
    gorjeta = (valor_conta * porcentagem_gorjeta) / 100
    return gorjeta

# Exemplo de uso
valor_conta = 150.00  # Valor total da conta
porcentagem_gorjeta = 15  # Porcentagem de gorjeta desejada
valor_gorjeta = calcular_gorjeta(valor_conta, porcentagem_gorjeta)
print(f"Valor da gorjeta: R$ {valor_gorjeta:.2f}")


#-------------------------------------------------------------------------------------

"""2-  Crie uma função que verifique se uma palavra ou frase é um
palíndromo (lê-se igual de trás para frente, ignorando espaços e pontuação).
Se o resultado é True, responda “Sim”, se o resultado for False, responda “Não”."""


def verificar_palindromo(texto):
    # Remove espaços e pontuação e converte para minúsculas
    texto_limpo = ''.join(c.lower() for c in texto if c.isalnum())
    # Verifica se o texto limpo é igual ao seu reverso
    return texto_limpo == texto_limpo[::-1]

# Exemplo de uso
palavra = "arara"
if verificar_palindromo(palavra):
    print("Sim")
else:
    print("Não")
frase = "A man, a plan, a canal: Panama"
if verificar_palindromo(frase):
    print("Sim")
else:
    print("Não")
frase2 = "Hello, World!"
if verificar_palindromo(frase2):
    print("Sim")
else:
    print("Não")
    
#-------------------------------------------------------------------------------------

""""3 - Crie um programa que serve para calcular o preço final de um produto após
aplicar um desconto percentual.
a - Cálculo de desconto: Calcula o valor do desconto baseado em uma porcentagem.
b - Preço final: Determina o novo preço após o desconto.
c - Formatação: Arredonda o resultado para 2 casas decimais (centavos).
d - Interação com usuário: Pede os valores necessários e mostra o resultado formatado."""

def calcular_preco_final(preco_original, porcentagem_desconto):
    valor_desconto = (preco_original * porcentagem_desconto) / 100
    preco_final = preco_original - valor_desconto
    return round(preco_final, 2)
# Exemplo de uso
preco_original = 200.00  # Preço original do produto
porcentagem_desconto = 15  # Porcentagem de desconto
preco_final = calcular_preco_final(preco_original, porcentagem_desconto)
print(f"Preço final após desconto: R$ {preco_final:.2f}")


#-------------------------------------------------------------------------------------

"""4 - Crie um programa que calcule a quantos dias um individuo está vivo de acordo com a data do dia."""

from datetime import datetime
def calcular_dias_vivo(data_nascimento):
    data_atual = datetime.now()
    dias_vivo = (data_atual - data_nascimento).days
    return dias_vivo
# Exemplo de uso
data_nascimento = datetime(1974, 2, 13)  # Data de nascimento (ano, mês, dia)
dias_vivo = calcular_dias_vivo(data_nascimento)
print(f"Você está vivo há {dias_vivo} dias.")


#-------------------------------------------------------------------------------------








