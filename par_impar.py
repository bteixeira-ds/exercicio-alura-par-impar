print("*** PAR OU IMPAR ***")

numero = int(input("Digite um número inteiro: "))

cal_par_impar = (numero%2)

if cal_par_impar == 0:
    print("O numero é par")
else:
    print("O numero é impar")
