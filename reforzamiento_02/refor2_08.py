"""
Condicional comprobando lista vacia o no
"""

#lista vacia
lista_1 = [ ]
#Lista llena
lista_2 = ["dato_1", "dato_2"]
#condicional para lista _1
if not lista_1:
    print("Lista vacia:", lista_1)
else:
    print("Lista con datos")
pass
#condicional para lista _2
if lista_2:
    print("Lista con datos:", lista_2)
else:
    print("Lista vacia")
