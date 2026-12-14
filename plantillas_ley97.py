PLANTILLA_IMSS_LEY_97 = """DIAGNÓSTICO PREVISIONAL — IMSS RÉGIMEN LEY 97 (CUENTA INDIVIDUAL)

1. DATOS DEL PERFIL EVALUADO
Cliente: {NOMBRE_CLIENTE}
Edad actual: {EDAD_ACTUAL} años | Edad de retiro proyectada: {EDAD_RETIRO} años ({ANIOS_PARA_RETIRO} años de horizonte)
Sistema y Régimen: {TIPO_PENSION} — {REGIMEN_ESPECIFICO}
Semanas cotizadas registradas: {SEMANAS_COTIZADAS} semanas
Siefore de referencia: {SIEFORE_RANGO} (Promedio sistema: {TASA_PROMEDIO_SIEFORE} | Profuturo: {TASA_PROFUTURO_SIEFORE})
Salario / SBC de referencia: ${SUELDO_BASICO} MXN
Saldo actual en Cuenta Individual (AFORE): ${SALDO_CUENTA_INDIVIDUAL} MXN

2. FUNDAMENTO Y METODOLOGÍA DE CÁLCULO (IMSS LEY 97)
En el régimen de Cuentas Individuales (Ley 97), la pensión al retiro se financia con el saldo acumulado en la cuenta individual más los rendimientos generados hasta la edad de retiro (proyectados con base en la tabla SIEFORE correspondiente), bajo una esperanza de vida de referencia de 85 años.

En el diagnóstico se distinguen dos modalidades de disposición al retiro:
• Renta Vitalicia: calculada con una tasa real fija de 3.70% anual a una esperanza de vida de 85 años.
• Retiros Programados: calculada con una tasa real promedio anual fija de 4.48% anual a una esperanza de vida de 85 años.

3. PROYECCIÓN DE SALDO Y PENSIÓN ESTIMADA
Saldo proyectado en Cuenta Individual al retiro ({SIEFORE_RANGO}): ${SALDO_CUENTA_INDIVIDUAL_PROYECTADO} MXN
Modalidad seleccionada en panel: {MODALIDAD_RETIRO} (Tasa aplicada: {TASA_APLICADA_MODALIDAD})
Pensión mensual estimada (Modalidad seleccionada): ${MONTO_ESTIMADO_MENSUAL} MXN
Comparativo de modalidades a esperanza de vida de 85 años:
• Pensión estimada Renta Vitalicia (tasa real 3.70%): ${PENSION_RENTA_VITALICIA} MXN/mes
• Pensión estimada Retiros Programados (tasa real 4.48%): ${PENSION_RETIROS_PROGRAMADOS} MXN/mes

4. RESUMEN EJECUTIVO Y PROTECCIÓN ANTE RIESGOS
{RESUMEN_EJECUTIVO_PERSONALIZADO}

5. RECOMENDACIONES PREVISIONALES
{RECOMENDACIONES_PERSONALIZADAS}
"""


def generar_informe_ley_97(datos: dict) -> str:
    """
    Rellena la plantilla legal y explicativa específica para IMSS - Ley 97
    con el desglose de Renta Vitalicia (3.7% real) y Retiros Programados (4.48% real)
    a esperanza de vida de 85 años.
    """
    valores_por_defecto = {
        "NOMBRE_CLIENTE": "Cliente Evaluado",
        "EDAD_ACTUAL": "0",
        "EDAD_RETIRO": "65",
        "ANIOS_PARA_RETIRO": "0",
        "SEMANAS_COTIZADAS": "0",
        "TIPO_PENSION": "IMSS",
        "REGIMEN_ESPECIFICO": "Ley 97",
        "SIEFORE_RANGO": "1990-1994",
        "TASA_PROMEDIO_SIEFORE": "8.35%",
        "TASA_PROFUTURO_SIEFORE": "9.46%",
        "SUELDO_BASICO": "0.00",
        "SALDO_CUENTA_INDIVIDUAL": "0.00",
        "SALDO_CUENTA_INDIVIDUAL_PROYECTADO": "0.00",
        "MODALIDAD_RETIRO": "Renta Vitalicia",
        "TASA_APLICADA_MODALIDAD": "3.70%",
        "MONTO_ESTIMADO_MENSUAL": "0.00",
        "PENSION_RENTA_VITALICIA": "0.00",
        "PENSION_RETIROS_PROGRAMADOS": "0.00",
        "RESUMEN_EJECUTIVO_PERSONALIZADO": "",
        "RECOMENDACIONES_PERSONALIZADAS": "",
    }
    contexto = {**valores_por_defecto, **(datos or {})}
    return PLANTILLA_IMSS_LEY_97.format(**contexto)
