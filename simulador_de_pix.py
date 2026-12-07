saldo = 500
extrato = []

while True:
    opcao = int(input("\tEscolha uma opção: \n"
              "\t1 - Fazer Pix\n"
              "\t2 - Depositar\n"
              "\t3 - Ver Saldo\n"
              "\t4 - Extrato\n"
              "\t0 - Sair\n"))
    
    if opcao == 0:
        print("Sistema Encerrado")
        break
    if opcao == 1:
        enviar = float(input("\tDigite o valor a ser enviado: \n"))
        
        if enviar > saldo:
            print("\tSaldo insuficiente\n") 
            
        else: 
            saldo = saldo - enviar
            extrato.append(f"Pix enviado: -R$ {enviar:.2f}")
            print(f"Pix enviado! Valor atual na conta: {saldo}")
            
    if opcao == 2:
        depositar = float(input("\tDigite o valor a ser depositado\n"))
        
        saldo = saldo + depositar
        extrato.append(f"Depósito: +R$ {depositar:.2f}")
        
        print(f"\tDeposito realizado! Saldo restante: {saldo}\n")   
        
    if opcao == 3:
        print(f"\tSeu saldo atual é de: {saldo}\n")   
        
    if opcao == 4:
        print("\n\t--- Extrato ---")
        for item in extrato:
            print(f"\t{item}")
        print(f"\tSaldo atual: R$ {saldo:.2f}\n")
            
        