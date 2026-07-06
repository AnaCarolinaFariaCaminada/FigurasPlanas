def desenho():
    print("-="*60)


from math import pi
desenho()
print(" " * 30 + "CALCULADORA DE FIGURAS PLANAS")
print(" " * 30 +" BEM-VINDO AO NOSSO SISTEMA")
desenho()
while True:
    print("1-Quadrado\n2-Retângulo\n3-Triângulo\n4-Círculo\n5-Trapézio\n6-Losango")
    tipo = int(input("Digite ao número correspondente: "))
    if tipo == 1:
        lado = float(input("Digite O lado do quadrado. "))
        area = lado * lado
        print(f"A área do quadrado é {area:.3f}. ")
    elif tipo == 2:
        base = float(input("Digite a base do retângulo. "))
        altura = float(input("Digite a altura do retângulo. "))
        area = base * altura
        print(f"A área do retângulo é {area:.3f}. ")
    elif tipo == 3:
        base = float(input("Digite a base do triângulo. "))
        altura = float(input("Digite a altura do triângulo. "))
        area = base * altura / 2
        print(f"A área do triangulo é {area:.3f}")
    elif tipo == 4:
        res = int(input("1-raio\n2-diâmetro\nDigite ao número correspondente: "))
        if res == 1:
            raio = float(input("Digite o raio do círculo. "))
            area = pi * raio ** 2
            print(f"A área do círculo é {area:.3f}. ") 
        elif res == 2:
            diametro = float(input("Digite o diâmetro do círculo. "))
            raio = diametro / 2
            area = pi * raio ** 2
            print(f"A área do círculo é {area:.3f}. ")    
        else:
            print("Digito inválido! Digite novamente. ")    
    elif tipo == 5:
        baseMaior = float(input("Digite a base maior do trapézio. "))
        baseMenor = float(input("Digte a base menor do trapézio. "))
        altura = float(input("Digite a altura do trapézio. "))
        area = (baseMaior + baseMenor) * altura / 2
        print(f"A área do trapézio é {area}. ")
    elif tipo == 6:
        diagonalMaior = float(input("Digite a diagonal maior do losango. "))
        diagonalMenor = float(input("Digite a diagonal menor do losango. "))
        area = diagonalMaior * diagonalMenor / 2
        print(f"A área do losango é {area}.")
    else:
        print("Digito inválido! Digite novamente. ")
    comando  = input("Quer continuar [Sim/Não]. ")
    if not comando.strip().upper() == "SIM":
        break
desenho()
print(" " * 30 + "Obrigado por acessar o nosso sistema!!!")
desenho()


