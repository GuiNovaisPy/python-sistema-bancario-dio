


class MeuSistemaBancario:

    def __init__(self):
        self.saldo = 0
        self.saques_efetuados = 0
        self.limite_saque = 3
        self.limite_saque_valor = 500.0
        self.extrato_str = """-------------\nEXTRATO\nSaldo Atual: R${:.2f}\n-------------\n"""

    def deposito(self,valor:float):
        if valor <= 0:
            print('Não foi possivel efetuar o Deposito')
            return

        self.saldo+=valor
        self.extrato_str = self.extrato_str.format(self.saldo)
        self.extrato_str+="".join(f'Deposito R${valor:.2f}\n')
        
    def saque(self,valor:float):
        if self.saques_efetuados >= 3 or valor > 500.0 or valor > self.saldo:
            print('Não foi possivel efetuar o saque')
            return
        self.saques_efetuados+=1
        self.saldo-=valor
        self.extrato_str = self.extrato_str.format(self.saldo)
        self.extrato_str+="".join(f'Saque R${valor:.2f}\n')
        

    def extrato(self):
        print(self.extrato_str)


menu = """

1 - depositar
2 - sacar
3 - extrato
4 - sair

"""
banco = MeuSistemaBancario()



while True:
    print(menu)
    opcao = int(input('Digite a Opcao desejada:\n'))
    match opcao:
        case 1:
            valor = float(input('insira o valor que seja depositar:\n'))
            banco.deposito(valor)
        case 2:
            valor = float(input('insira o valor que seja sacar:\n'))
            banco.saque(valor)
        case 3:
            banco.extrato()
        case 4:
            break
        case _:
            pass

