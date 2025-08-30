def metroParaJardas(valor):
    return valor/0.9144

def jardasParaMetro(valor):
    return valor*0.9144

def metroParaPes(valor):
    return valor*3.281

def pesParaMetros(valor):
    return valor*0*3048

def pesParaJardas(valor):
    a = pesParaMetros(valor)
    return metroParaJardas(a)

def jardasParaPes(valor):
    a = jardasParaMetro(valor)
    return metroParaPes(a)