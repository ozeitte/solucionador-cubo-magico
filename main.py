from entrada import ler_cubo, para_kociemba, confirmar_cubo
from solver import resolver

def main():
    faces = ler_cubo()
    faces = confirmar_cubo(faces)

    try:
        estado = para_kociemba(faces)
    except ValueError as erro:
        print(f"\nErro na digitaçao: {erro}")
        return

    movimentos = resolver(estado)

    if movimentos is None:
        print("\nO cubo não é impossivel de resolver (centros repetidos ou cores faltando")
    elif movimentos == []:
        print("\nO cubo já está resolvido!")
    else:
        print(f"\nSolução ({len(movimentos)} movimentos):")
        print(" ".join(movimentos))

if __name__ == "__main__":
    main()