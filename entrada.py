ORDEM_FACES = ["U", "R", "F", "D", "L", "B"]
CORES_VALIDAS = set("WRGYOB")

COMO_OLHAR = {
    "U": "gire x' (U de frente, face B em cima)",
    "R": "gire y (R de frente, U em cima)",
    "F": "sem girar (F de frente, U em cima)",
    "D": "gire x (D de frente, face F em cima)",
    "L": "gire y' (L de frente, U em cima)",
    "B": "gire y2 (B de frente, U em cima)",
}
LEGENDA = """
Cores: W=branco  Y=amarelo  R=vermelho  O=laranja  G=verde  B=azul
"""
CENTRO_ESPERADO = {
    "U": "W (branco)",
    "R": "R (vermelho)",
    "F": "G (verde)",
    "D": "Y (amarelo)",
    "L": "O (laranja)",
    "B": "B (azul)",
}

CENTROS = {
    "U": "W",
    "R": "R",
    "F": "G",
    "D": "Y",
    "L": "O",
    "B": "B",
}

def ler_cubo():
    """Pede os adesivos um por um (U1, U2, ... B9) e devolve {face: '9 letras'}.
    O centro (posição 5) é preenchido automaticamente. Digite V para voltar."""
    faces = {}
    print(LEGENDA)
    print("Digite V para voltar ao adesivo anterior.")
    for nome in ORDEM_FACES:

        print(f"\n--- Face {nome}: {COMO_OLHAR[nome]} ---")
        print(f"Centro ({nome}5): {CENTRO_ESPERADO[nome]} (já preenchido)")
        print("Posições:  1 2 3")
        print("           4 5 6")
        print("           7 8 9")

        letras = ""
        numero = 1
        while numero <= 9:
            if numero == 5:
                letras += CENTROS[nome]
                numero += 1
                continue

            cor = input(f"{nome}{numero}: ").strip().upper()

            if cor == "V":
                if numero == 1:
                    print("  Já é o primeiro adesivo desta face.")
                else:
                    numero -= 1
                    letras = letras[:-1]
                    if numero == 5:
                        numero -= 1
                        letras = letras[:-1]
                continue

            if len(cor) == 1 and cor in CORES_VALIDAS:
                letras += cor
                numero += 1
            else:
                print("  Digite 1 letra entre W, R, G, Y, O, B (ou V para voltar).")
        faces[nome] = letras
    return faces

def mostrar_resumo(faces):
    """Mostra as 6 faces como 3 linhas de 3 letras."""
    print("\n===== RESUMO DO CUBO =====")
    for nome in ORDEM_FACES:
        letras = faces[nome]
        print(f"\nFace {nome}:")
        print("  " + letras[0:3])
        print("  " + letras[3:6])
        print("  " + letras[6:9])


def confirmar_cubo(faces):
    """Mostra o resumo e deixa corrigir adesivos até o usuário confirmar."""
    while True:
        mostrar_resumo(faces)
        resposta = input("\nEstá tudo certo? (S para resolver, ou digite o adesivo para corrigir, ex: F7): ").strip().upper()

        if resposta == "S":
            return faces

        if len(resposta) == 2 and resposta[0] in ORDEM_FACES and resposta[1] in "123456789":
            nome = resposta[0]
            numero = int(resposta[1])
            if numero == 5:
                print("  O centro não pode ser alterado.")
                continue
            cor = input(f"Nova cor para {nome}{numero}: ").strip().upper()
            if len(cor) == 1 and cor in CORES_VALIDAS:
                letras = list(faces[nome])
                letras[numero - 1] = cor
                faces[nome] = "".join(letras)
            else:
                print("  Cor inválida.")
        else:
            print("  Não entendi. Digite S ou algo como F7.")

def para_kociemba(faces):
    centros = {}
    for nome in ORDEM_FACES:
        centro = faces[nome][4]
        centros[centro] = nome
    if len(centros) != 6:
        raise ValueError("Centros repetidos ou inválidos")
    todas = ""
    for nome in ORDEM_FACES:
        todas += faces[nome]

    for cor in CORES_VALIDAS:
        if todas.count(cor) != 9:
            raise ValueError(f"Cor {cor} aparece {todas.count(cor)} vezes (deveria ser 9)")

    estado = ""
    for cor in todas:
        estado += centros[cor]
    print(centros)
    return estado
