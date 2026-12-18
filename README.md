# Sistema Académico (Flask)

Aplicación web desarrollada con **Python y Flask** que implementa el algoritmo de evaluación académica (promedio de medio ciclo y fin de ciclo, asistencia mínima del 70 %, prueba de recuperación y resumen final de aprobados/reprobados).

## Estructura del repositorio

```text
sistema-academico/
├── README.md
├── app.py
├── requirements.txt
└── templates/
    └── index.html
```

## Probar en local

```bash
pip install -r requirements.txt
gunicorn app:app
```

## Despliegue en Render

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`

https://sistema-academico-s45z.onrender.com
