PLANTILLA_ISSSTE_CUENTAS_INDIVIDUALES = """DIAGNÓSTICO PREVISIONAL — ISSSTE CUENTAS INDIVIDUALES Y AHORRO SOLIDARIO

1. DATOS DEL PERFIL EVALUADO
Cliente: {NOMBRE_CLIENTE}
Edad actual: {EDAD_ACTUAL} años | Edad de retiro proyectada: {EDAD_RETIRO} años ({ANIOS_PARA_RETIRO} años de horizonte)
Sistema y Régimen: {TIPO_PENSION} — {REGIMEN_ESPECIFICO}
Modalidad de pensión seleccionada: {MODALIDAD_RETIRO} (Tasa aplicada: {TASA_APLICADA_MODALIDAD})
Siefore de referencia: {SIEFORE_RANGO} (Promedio sistema: {TASA_PROMEDIO_SIEFORE} | Profuturo: {TASA_PROFUTURO_SIEFORE})
Años de servicio registrados: {ANIOS_SERVICIO} años
Sueldo básico mensual de referencia: ${SUELDO_BASICO} MXN
Saldo actual en Cuenta Individual: ${SALDO_CUENTA_INDIVIDUAL} MXN

2. MODALIDADES DE PENSIÓN A ESPERANZA DE VIDA DE 85 AÑOS
Para cuentas individuales, el cálculo al retiro se proyecta considerando una esperanza de vida de 85 años y diferenciando las dos modalidades:
• Renta Vitalicia: tasa real fija de 3.70% anual a esperanza de vida de 85 años.
• Retiros Programados: tasa real promedio anual fija de 4.48% anual a esperanza de vida de 85 años.

3. FUNDAMENTO Y REGLAS DEL AHORRO SOLIDARIO (ISSSTE CUENTAS INDIVIDUALES)
En el régimen de Cuentas Individuales del ISSSTE, el trabajador puede optar por que se le descuente hasta el 2% de su sueldo básico para acreditarse en la subcuenta de ahorro solidario dentro de su cuenta individual (en la práctica, eligiendo entre 1% y 2%).
Por cada $1.00 MXN que aporta el trabajador, la dependencia o entidad agrega $3.25 MXN adicionales:
• Con el 1% de aportación del trabajador se acredita el equivalente al 4.25% del sueldo básico (1.00% trabajador + 3.25% dependencia).
• Con el 2% de aportación del trabajador se acredita el equivalente al 8.50% del sueldo básico (2.00% trabajador + 6.50% dependencia).

4. ESTIMACIÓN DE AHORRO SOLIDARIO, SALDO Y PENSIÓN
Opción de ahorro solidario del trabajador: {PORCENTAJE_AHORRO_SOLIDARIO_TRABAJADOR}
Aportación mensual del trabajador: ${APORTE_MENSUAL_SOLIDARIO_TRABAJADOR} MXN
Aportación mensual de la dependencia ($3.25 por cada $1.00): ${APORTE_MENSUAL_SOLIDARIO_DEPENDENCIA} MXN
Aportación mensual total acreditada (Ahorro Solidario): ${APORTE_MENSUAL_SOLIDARIO_TOTAL} MXN ({PORCENTAJE_AHORRO_SOLIDARIO_COMBINADO} del sueldo básico)
Saldo proyectado en Cuenta Individual al retiro ({SIEFORE_RANGO}): ${SALDO_CUENTA_INDIVIDUAL_PROYECTADO} MXN
Pensión mensual estimada (Modalidad seleccionada): ${MONTO_ESTIMADO_MENSUAL} MXN
Comparativo de modalidades a esperanza de vida de 85 años:
• Pensión estimada Renta Vitalicia (tasa real 3.70%): ${PENSION_RENTA_VITALICIA} MXN/mes
• Pensión estimada Retiros Programados (tasa real 4.48%): ${PENSION_RETIROS_PROGRAMADOS} MXN/mes

5. RESUMEN EJECUTIVO Y PROTECCIÓN ANTE RIESGOS
{RESUMEN_EJECUTIVO_PERSONALIZADO}

6. RECOMENDACIONES PREVISIONALES
{RECOMENDACIONES_PERSONALIZADAS}
"""


def generar_informe_issste_cuentas_individuales(datos: dict) -> str:
    """
    Rellena la plantilla específica para ISSSTE - Cuentas Individuales incluyendo
    las reglas del Ahorro Solidario, tabla SIEFORE y modalidades a 85 años.
    """
    valores_por_defecto = {
        "NOMBRE_CLIENTE": "Cliente Evaluado",
        "EDAD_ACTUAL": "0",
        "EDAD_RETIRO": "65",
        "ANIOS_PARA_RETIRO": "0",
        "TIPO_PENSION": "ISSSTE",
        "REGIMEN_ESPECIFICO": "Cuentas Individuales",
        "MODALIDAD_RETIRO": "Renta Vitalicia",
        "TASA_APLICADA_MODALIDAD": "3.70%",
        "SIEFORE_RANGO": "1990-1994",
        "TASA_PROMEDIO_SIEFORE": "8.35%",
        "TASA_PROFUTURO_SIEFORE": "9.46%",
        "ANIOS_SERVICIO": "0",
        "SUELDO_BASICO": "0.00",
        "SALDO_CUENTA_INDIVIDUAL": "0.00",
        "PORCENTAJE_AHORRO_SOLIDARIO_TRABAJADOR": "0%",
        "APORTE_MENSUAL_SOLIDARIO_TRABAJADOR": "0.00",
        "APORTE_MENSUAL_SOLIDARIO_DEPENDENCIA": "0.00",
        "APORTE_MENSUAL_SOLIDARIO_TOTAL": "0.00",
        "PORCENTAJE_AHORRO_SOLIDARIO_COMBINADO": "0.00%",
        "SALDO_CUENTA_INDIVIDUAL_PROYECTADO": "0.00",
        "MONTO_ESTIMADO_MENSUAL": "0.00",
        "PENSION_RENTA_VITALICIA": "0.00",
        "PENSION_RETIROS_PROGRAMADOS": "0.00",
        "RESUMEN_EJECUTIVO_PERSONALIZADO": "",
        "RECOMENDACIONES_PERSONALIZADAS": "",
    }
    contexto = {**valores_por_defecto, **(datos or {})}
    return PLANTILLA_ISSSTE_CUENTAS_INDIVIDUALES.format(**contexto)
