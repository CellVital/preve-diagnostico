PLANTILLAS_PENSIONES = {
    "IMSS_LEY_73": """DIAGNÓSTICO PATRIMONIAL Y PREVISIONAL - RÉGIMEN IMSS LEY 1973

Titular del Estudio: {{NOMBRE_CLIENTE}}
Sistema de Seguridad Social: {{TIPO_PENSION}} ({{REGIMEN_ESPECIFICO}})
Edad Actual: {{EDAD_ACTUAL}} años
Semanas Cotizadas Reconocidas: {{SEMANAS_COTIZADAS}} semanas
Salario Base de Cotización Promedio (Últimas 250 semanas): ${{SALARIO_PROMEDIO_250_SEM}} MXN diarios

1. ESTIMACIÓN PREVISIONAL
Pensión Mensual Estimada: ${{MONTO_ESTIMADO_MENSUAL}} MXN
Porcentaje de Cuantía por Edad Aplicado: {{PORCENTAJE_APLICADO}}%
Saldo Referencial en Cuenta Individual (AFORE): ${{SALDO_AFORE}} MXN

2. RESUMEN EJECUTIVO
{{RESUMEN_EJECUTIVO_PERSONALIZADO}}

3. FUNDAMENTO LEGAL APLICABLE (LEY DEL SEGURO SOCIAL DE 1973)
- Artículos 137, 138 y 143: Requisitos de edad (60 años Cesantía en Edad Avanzada, 65 años Vejez) y conservación de derechos.
- Artículo 167: Cálculo de cuantía básica e incrementos anuales por cada 52 semanas adicionales a las primeras 500 semanas cotizadas.
- Artículo 171: Tabla de porcentajes aplicable según la edad al momento del retiro (del 75% a los 60 años hasta el 100% a los 65 años).
- Artículo 194: Derecho a continuar voluntariamente en el régimen obligatorio (Modalidad 40) para incrementar salario promedio y semanas.

4. RECOMENDACIONES ESTRATÉGICAS
{{RECOMENDACIONES_PERSONALIZADAS}}
""",

    "IMSS_LEY_97": """DIAGNÓSTICO PATRIMONIAL Y PREVISIONAL - RÉGIMEN IMSS LEY 1997

Titular del Estudio: {{NOMBRE_CLIENTE}}
Sistema de Seguridad Social: {{TIPO_PENSION}} ({{REGIMEN_ESPECIFICO}})
Edad Actual: {{EDAD_ACTUAL}} años
Semanas Cotizadas Reconocidas: {{SEMANAS_COTIZADAS}} semanas
Saldo Acumulado en Cuenta Individual (AFORE): ${{SALDO_AFORE}} MXN

1. ESTIMACIÓN PREVISIONAL
Pensión Mensual Estimada: ${{MONTO_ESTIMADO_MENSUAL}} MXN
Salario Promedio Referencial: ${{SALARIO_PROMEDIO_500_SEM}} MXN diarios

2. RESUMEN EJECUTIVO
{{RESUMEN_EJECUTIVO_PERSONALIZADO}}

3. FUNDAMENTO LEGAL APLICABLE (LEY DEL SEGURO SOCIAL DE 1997)
- Artículos 154 y 162: Requisitos de edad y semanas cotizadas mínimas vigentes conforme a la reforma de 2020 (incremento gradual hasta 1,000 semanas en 2031).
- Artículo 157: Modalidades de pensión disponibles: Renta Vitalicia (contratada con aseguradora) o Retiro Programado (administrado por la AFORE).
- Artículo 170: Derecho a la Pensión Garantizada financiada por el Estado cuando los recursos de la cuenta individual sean insuficientes.
- Artículo 192: Beneficios fiscales y rendimientos del Ahorro Voluntario para incrementar el saldo constitutivo.

4. RECOMENDACIONES ESTRATÉGICAS
{{RECOMENDACIONES_PERSONALIZADAS}}
""",

    "ISSSTE_DECIMO_TRANSITORIO": """DIAGNÓSTICO PATRIMONIAL Y PREVISIONAL - RÉGIMEN ISSSTE ARTÍCULO DÉCIMO TRANSITORIO

Titular del Estudio: {{NOMBRE_CLIENTE}}
Sistema de Seguridad Social: {{TIPO_PENSION}} ({{REGIMEN_ESPECIFICO}})
Edad Actual: {{EDAD_ACTUAL}} años
Años de Servicio Reconocidos: {{ANIOS_SERVICIO}} años
Sueldo Básico de Cotización (Último año): ${{SUELDO_BASICO_ULTIMO_ANIO}} MXN mensuales

1. ESTIMACIÓN PREVISIONAL
Pensión Mensual Estimada: ${{MONTO_ESTIMADO_MENSUAL}} MXN
Porcentaje de Sueldo Básico Aplicado: {{PORCENTAJE_APLICADO}}%

2. RESUMEN EJECUTIVO
{{RESUMEN_EJECUTIVO_PERSONALIZADO}}

3. FUNDAMENTO LEGAL APLICABLE (LEY DEL ISSSTE - ARTÍCULO DÉCIMO TRANSITORIO)
- Fracción II, inciso a): Pensión por Jubilación al cumplir los años de servicio (30 años hombres / 28 años mujeres) y la edad mínima exigida en la tabla gradual vigente, con derecho al 100% del sueldo básico del último año.
- Fracción II, inciso b): Pensión por Retiro por Edad y Tiempo de Servicios al contar con al menos 15 años de cotización y cumplir la edad mínima establecida, aplicando el porcentaje correspondiente de la tabla legal.
- Fracción II, inciso c): Pensión por Cesantía en Edad Avanzada para trabajadores que se separen voluntariamente o queden privados de trabajo a partir de los 60 años con un mínimo de 10 años de servicio.
- Artículo 17: Integración del Sueldo Básico sujeto a cotización (sueldo tabular, excluyendo compensaciones no cotizables).

4. RECOMENDACIONES ESTRATÉGICAS
{{RECOMENDACIONES_PERSONALIZADAS}}
""",

    "ISSSTE_CUENTAS_INDIVIDUALES": """DIAGNÓSTICO PATRIMONIAL Y PREVISIONAL - RÉGIMEN ISSSTE CUENTAS INDIVIDUALES

Titular del Estudio: {{NOMBRE_CLIENTE}}
Sistema de Seguridad Social: {{TIPO_PENSION}} ({{REGIMEN_ESPECIFICO}})
Edad Actual: {{EDAD_ACTUAL}} años
Años de Cotización Reconocidos: {{ANIOS_COTIZACION}} años
Sueldo Básico Actual: ${{SUELDO_BASICO}} MXN mensuales
Saldo en Cuenta Individual (PENSIONISSSTE / AFORE): ${{SALDO_CUENTA_INDIVIDUAL}} MXN

1. ESTIMACIÓN PREVISIONAL
Pensión Mensual Estimada: ${{MONTO_ESTIMADO_MENSUAL}} MXN

2. RESUMEN EJECUTIVO
{{RESUMEN_EJECUTIVO_PERSONALIZADO}}

3. FUNDAMENTO LEGAL APLICABLE (LEY DEL ISSSTE - RÉGIMEN ORDINARIO)
- Artículos 76, 84 y 89: Requisitos de edad y mínimo de 25 años de cotización para acceder a las pensiones de Retiro, Cesantía en Edad Avanzada y Vejez.
- Artículo 80: Modalidades de contratación mediante Renta Vitalicia o Retiro Programado con cargo al saldo acumulado más el Bono de Pensión ISSSTE (en caso de acreditación).
- Artículo 92: Derecho a la Pensión Garantizada cuando el saldo de la cuenta individual no alcance para contratar una renta vitalicia superior al mínimo legal.
- Artículo 100: Esquema de Ahorro Solidario (aportación adicional del trabajador de hasta el 2% del sueldo básico con aportación patronal de 3.25 pesos por cada peso ahorrado).

4. RECOMENDACIONES ESTRATÉGICAS
{{RECOMENDACIONES_PERSONALIZADAS}}
"""
}


def generar_informe_rellenado(datos_cliente):
    sistema = str(datos_cliente.get("TIPO_PENSION", "")).upper()
    regimen = str(datos_cliente.get("REGIMEN_ESPECIFICO", "")).upper()
    seleccion = f"{sistema} {regimen}"

    if "IMSS" in seleccion:
        if "73" in seleccion:
            clave_plantilla = "IMSS_LEY_73"
        else:
            clave_plantilla = "IMSS_LEY_97"
    elif "ISSSTE" in seleccion:
        if "DECIMO" in seleccion or "DÉCIMO" in seleccion or "TRANSITORIO" in seleccion:
            clave_plantilla = "ISSSTE_DECIMO_TRANSITORIO"
        else:
            clave_plantilla = "ISSSTE_CUENTAS_INDIVIDUALES"
    else:
        clave_plantilla = "IMSS_LEY_97"

    texto_plantilla = PLANTILLAS_PENSIONES.get(clave_plantilla, "")

    for marcador, valor in datos_cliente.items():
        placeholder = f"{{{{{marcador}}}}}"
        texto_plantilla = texto_plantilla.replace(placeholder, str(valor))

    return texto_plantilla
