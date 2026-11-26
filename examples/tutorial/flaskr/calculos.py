from flask import (
    Blueprint, render_template, request
)

bp = Blueprint(
    "calculos",
    __name__
)


def calcular_irpf(salario):

    # Tabela progressiva mensal de referência de 2026.
    # Valores aproximados para fins didáticos.

    faixas = [
        (2428.80, 0.00),
        (2826.65, 0.075),
        (3751.05, 0.15),
        (4664.68, 0.225),
        (float("inf"), 0.275)
    ]

    imposto = 0
    limite_anterior = 0

    for limite, aliquota in faixas:

        if salario > limite_anterior:

            valor_faixa = min(
                salario,
                limite
            ) - limite_anterior

            imposto += valor_faixa * aliquota

        limite_anterior = limite

        if salario <= limite:
            break

    return round(imposto, 2)


def calcular_rescisao(salario, meses):

    if salario < 0 or meses < 0 or meses > 12:
        return None

    decimo_terceiro = (salario / 12) * meses

    return round(decimo_terceiro, 2)


@bp.route("/painel", methods=("GET", "POST"))
def painel():

    resultado_irpf = None
    resultado_rescisao = None

    if request.method == "POST":

        tipo = request.form.get("tipo")

        try:

            salario = float(
                request.form.get("salario", 0)
            )

            if salario < 0:
                raise ValueError

            if tipo == "irpf":

                resultado_irpf = calcular_irpf(salario)

            elif tipo == "rescisao":

                meses = int(request.form.get("meses", 0))

                resultado_rescisao = calcular_rescisao(
                    salario,
                    meses
                )

                if resultado_rescisao is None:
                    raise ValueError

        except ValueError:

            resultado_irpf = None
            resultado_rescisao = None

    return render_template(
        "calculos/index.html",
        resultado_irpf=resultado_irpf,
        resultado_rescisao=resultado_rescisao
    )