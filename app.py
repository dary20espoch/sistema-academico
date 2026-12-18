import os
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "clave-secreta-sistema-academico")


def evaluar_estudiante(nombre, nota_medio, nota_fin, asistencia, nota_recuperacion=None):
    promedio = (nota_medio + nota_fin) / 2
    nota_final = promedio

    if asistencia < 70:
        estado = "Reprueba por faltas"
        aprobado = False
    elif promedio >= 7:
        estado = "Aprueba"
        aprobado = True
    elif promedio < 5:
        estado = "Reprueba por notas"
        aprobado = False
    else:
        if nota_recuperacion is not None:
            nota_final = (promedio + nota_recuperacion) / 2
            if nota_final >= 7:
                estado = "Aprueba con recuperación"
                aprobado = True
            else:
                estado = "Reprueba con recuperación"
                aprobado = False
        else:
            estado = "Debe dar la prueba de recuperación"
            aprobado = None

    return {
        "nombre": nombre,
        "nota_medio": round(nota_medio, 2),
        "nota_fin": round(nota_fin, 2),
        "asistencia": round(asistencia, 2),
        "promedio": round(promedio, 2),
        "nota_recuperacion": round(nota_recuperacion, 2) if nota_recuperacion is not None else "-",
        "nota_final": round(nota_final, 2),
        "estado": estado,
        "aprobado": aprobado,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    if "estudiantes" not in session:
        session["estudiantes"] = []

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        nota_medio = float(request.form.get("nota_medio", 0))
        nota_fin = float(request.form.get("nota_fin", 0))
        asistencia = float(request.form.get("asistencia", 0))
        rec_raw = request.form.get("nota_recuperacion", "").strip()
        nota_recuperacion = float(rec_raw) if rec_raw != "" else None

        if nombre:
            resultado = evaluar_estudiante(
                nombre, nota_medio, nota_fin, asistencia, nota_recuperacion
            )
            estudiantes = session["estudiantes"]
            estudiantes.append(resultado)
            session["estudiantes"] = estudiantes
            session.modified = True

        return redirect(url_for("index"))

    estudiantes = session.get("estudiantes", [])
    total_estudiantes = len(estudiantes)
    aprobados = sum(1 for e in estudiantes if e["aprobado"] is True)
    reprobados = sum(1 for e in estudiantes if e["aprobado"] is False)

    return render_template(
        "index.html",
        estudiantes=estudiantes,
        total_estudiantes=total_estudiantes,
        aprobados=aprobados,
        reprobados=reprobados,
    )


@app.route("/reiniciar", methods=["POST"])
def reiniciar():
    session["estudiantes"] = []
    session.modified = True
    return redirect(url_for("index"))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
