#definindo a função e recebendo dois parametros()
def calcular_combusivel(litros, preco):
    total = litros * preco #criando um calculo na função com os parametros
    mensagem = ""
    if total > 200:
        mensagem = "O gasto ultapassou R$ 200,00!"
    return total, mensagem

def calcular_joias(valor, percentual):
    aumento = valor * (percentual / 100)
    final = valor + aumento
    return final

def calcular_media(nota1, nota2):
    media = (nota1 + nota2) / 2

    if media > 6:
        resultado = "Maior que 6"
    elif media < 6:
        resultado = "Menor que 6"
    else:
        resultado = "Igual a 6"

    return media, resultado

