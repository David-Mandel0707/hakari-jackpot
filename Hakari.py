import pandas as pd
import random as ran
parar = False
saldo = 0
aposta = 0
data = { 
    "a":[0,0,0],
    "b":[0,0,0],
    "c":[0,0,0]
    }

def verificarbool(varbool,msg,truinput,falsinput):
    varbool = input(msg).strip().upper()
    while varbool != truinput and varbool != falsinput:
        varbool = str(input("Escolha um valor válido!\n"+msg)).strip().upper()
    if varbool == truinput:
        varbool = True
    else:
        varbool = False
    return varbool

def verificarfloat(varfloat,msg,vmin,vmax):
    varfloat = float(input(msg))
    while varfloat <= vmin or varfloat > vmax:
        varfloat = float(input("Escolha um valor válido!\n"+msg))
    return varfloat

print("Bem vindo ao Caça Níquel! As linhas horizontais vão determinar sua sorte, e se você fizer 2 ou 3 números iguais na coluna V, você ganha prêmios!\n2 iguais = recebe o valor da aposta; 3 iguais = recebe o valor da aposta, e o número mais obtido na linha V será multiplicado aos seus retornos")

saldo = verificarfloat(saldo,"Digite o saldo inicial: ",0,2147483647)

while saldo > 0:
    print("Correndo o Caça Níquel\nSaldo: ",saldo)
    aposta = verificarfloat(aposta,"Digite quanto será apostado na rodada: ",0,saldo)
    a = ran.randint(1,7); b = ran.randint(1,7); c = ran.randint(1,7)
    data = {
        "X1": [ran.randint(1,7),ran.randint(1,7),ran.randint(1,7)],
        "V": [a,b,c],
        "X2": [ran.randint(1,7),ran.randint(1,7),ran.randint(1,7)]
    }        
    print(pd.DataFrame(data, index=["a","b","c"]))
    if a == b and b == c and c == 7:
        print("JACKPOT!!!!")
    if a == b and b == c:
        ganho = aposta * a
    elif a == b:
        ganho = aposta 
    elif b == c:
        ganho = aposta 
    elif c == a:
        ganho = aposta 
    else:
        ganho = -1 * aposta
    print("Resultado da rodada: ",ganho)
    saldo += ganho
    print("Saldo no final da rodada: ",saldo)
    if saldo != 0:
        parar = verificarbool(parar,"Parar: P; Continuar: C\n","P","C")
    if parar == True:
        break