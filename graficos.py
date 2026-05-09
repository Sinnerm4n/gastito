import matplotlib.pyplot as plt


def mostrar_grafico(gastos):
    if len(gastos) == 0:
        print("No existen gastos registrados")
        return

    categorias = {}

    for gasto in gastos:
        categoria = gasto["categoria"]
        monto = gasto["monto"]

        if categoria in categorias:
            categorias[categoria] += monto
        else:
            categorias[categoria] = monto

    nombres = list(categorias.keys())
    valores = list(categorias.values())

    plt.figure(figsize=(8, 5))
    plt.bar(nombres, valores)
    plt.title("Gastos por categoría")
    plt.xlabel("Categorías")
    plt.ylabel("Monto")
    plt.show()