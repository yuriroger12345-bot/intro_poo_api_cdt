try:
        numerador = int(input("Digita o numerador: "))
        denominador = int(input("Digita o denominador: "))
        resultado = numerador / denominador
    except ValueError:
        print("Erro: digita números inteiros.")
    except ZeroDivisionError:
        print("Erro: denominador não pode ser zero.")
    else:
        print(f"Resultado: {resultado}")