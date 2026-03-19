
import random
import salsa

def generar_html():
    pasos_html = [
        salsa.paso1_punta_talon(),
        salsa.paso2_correa(),
        salsa.paso3_patada(),
        salsa.paso4_cruz(),
        salsa.paso5_mano()
    ]

    # Escapar los pasos para JavaScript correctamente
    pasos_escapados = []
    for paso in pasos_html:
        paso_escapado = paso.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
        pasos_escapados.append(f'"{paso_escapado}"')
    
    pasos_js = ', '.join(pasos_escapados)

    html_content = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pasos de Salsa Interactivos</title>
    <style>
        body {{ font-family: Arial, sans-serif; text-align: center; margin: 20px; }}
        h1 {{ color: #333; }}
        .big-square {{
            position: relative;
            width: 400px;
            height: 400px;
            border: 2px solid black;
            margin: 20px auto;
        }}
        .quadrant {{
            position: absolute;
            width: 190px;
            height: 190px;
            border: 1px solid black;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
            font-weight: bold;
            background-color: #f0f0f0;
        }}
        .quadrant:hover {{ background-color: #e0e0e0; }}
        .q1 {{ top: 0; left: 0; }}
        .q2 {{ top: 0; right: 0; }}
        .q3 {{ bottom: 0; left: 0; }}
        .q4 {{ bottom: 0; right: 0; }}
        .center {{
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 100px;
            height: 100px;
            border: 2px solid red;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            font-weight: bold;
            background-color: #ffe0e0;
        }}
        .center:hover {{ background-color: #ffc0c0; }}
        #display {{ margin-top: 20px; border-top: 1px solid #ccc; padding-top: 20px; }}
    </style>
</head>
<body>
    <h1>Pasos de Salsa Interactivos</h1>
    <p>Haz clic en un cuadrante para ver el paso correspondiente.</p>
    <div class="big-square">
        <div class="quadrant q1" onclick="showStep(0)">1</div>
        <div class="quadrant q2" onclick="showStep(1)">2</div>
        <div class="quadrant q3" onclick="showStep(2)">3</div>
        <div class="quadrant q4" onclick="showStep(3)">4</div>
        <div class="center" onclick="showStep(4)">5</div>
    </div>
    <div id="display"></div>
    <script>
        const pasos = [{pasos_js}];
        function showStep(num) {{
            if (num >= 0 && num < pasos.length) {{
                document.getElementById('display').innerHTML = pasos[num];
            }}
        }}
    </script>
</body>
</html>
"""

    with open("salsa_interactivo.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("Archivo 'salsa_interactivo.html' generado. Ábrelo en tu navegador para interactuar.")

generar_html()