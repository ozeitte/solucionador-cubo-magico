import kociemba

def resolver(estado):
    try:
        solucao = kociemba.solve(estado)
    except ValueError:
        return None
    return solucao.split()