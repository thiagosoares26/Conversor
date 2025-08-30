import  conversor

medidaInicial = input("Digite o tipo de medida: ")
valor = float(input("Digite o valor que você quer converter: "))
medidaFinal = input("Digite para qual medida você quer converter: ")

if medidaInicial == "metro" and medidaFinal == "jarda":
    valorFinal = conversor.metroParaJardas(valor)
    print(f"{valorFinal:.2f}")
elif medidaInicial == "metro" and medidaFinal == "pé":
    valorFinal = conversor.metroParaPes(valor)
    print(f"{valorFinal:.2f}")
elif medidaInicial == "jarda" and medidaFinal == "metro":
    valorFinal = conversor.jardasParaMetro(valor)
    print(f"{valorFinal:.2f}")
elif medidaInicial == "jarda" and medidaFinal == "pé":
    valorFinal = conversor.jardasParaPes(valor)
    print(f"{valorFinal:.2f}")
elif medidaInicial == "pé" and medidaFinal == "metro":
    valorFinal = conversor.pesParaMetros(valor)
    print(f"{valorFinal:.2f}")
else:
    valorFinal = conversor.pesParaJardas(valor)
    print(f"{valorFinal:.2f}")