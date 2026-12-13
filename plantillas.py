
PLANTILLAS_PENSIONES = {
    "IMSS_LEY_73": '''================================================================================
INFORME EJECUTIVO DE DIAGNÓSTICO PENSIONAL — IMSS (LEY 73)
Fecha de corte de información: 12 de diciembre de 2026
================================================================================

DATOS DEL CLIENTE
- Nombre: {{NOMBRE_CLIENTE}}
- Edad actual: {{EDAD_ACTUAL}} años
- Semanas cotizadas: {{SEMANAS_COTIZADAS}}
- Salario promedio últimas 250 semanas: ${{SALARIO_PROMEDIO_250_SEM}}
- Tipo de diagnóstico evaluado: {{TIPO_PENSION}}
- Estimación calculada: ${{MONTO_ESTIMADO_MENSUAL}} / mes ({{PORCENTAJE_APLICADO}}% sobre base aplicable)

1. RESUMEN EJECUTIVO DEL CASO
{{RESUMEN_EJECUTIVO_PERSONALIZADO}}
- Regla de cálculo de retiro: Porcentaje del salario promedio de las últimas 250 semanas (cuantía básica según tabla del Art. 167 de la LSS de 1973 más incrementos anuales sobre 500 semanas; factor por edad de 75% a los 60 años hasta 100% a los 65 años, con tope del 100% del promedio).
- Piso de referencia: Pensión mínima garantizada (aprox. $10,636 en 2026 según fuente consultada; pendiente de verificación oficial de mínimos IMSS).
- Comparativa y transición: En invalidez bajo Ley 73, el cálculo se rige por el Art. 167 (no por la regla del 35% de Ley 97). La pensión de invalidez no se convierte sola en vejez; al cumplir requisitos de edad (60 cesantía / 65 vejez) y 500 semanas, conviene comparar montos antes de elegir.

2. COMPENDIO DE BASES LEGALES Y REGLAS APLICABLES (IMSS LEY 73)
- Invalidez (causas ajenas al trabajo):
  * Fundamento: Art. 167 de la Ley del Seguro Social de 1973.
  * Base: Promedio del salario de las últimas 250 semanas.
  * Porcentaje / Requisito: Cuantía básica de 80% a 13% según salario más incrementos anuales por años cotizados sobre 500 semanas (tope 100% del promedio). Mínimo requerido: 150 semanas.
- Incapacidad permanente total (riesgo de trabajo):
  * Fundamento: Art. 58, fracción II, Ley del Seguro Social (aplica a Ley 73 y Ley 97).
  * Base y porcentaje: 70% del salario con el que cotizaba al ocurrir el riesgo (en enfermedad de trabajo, promedio de las últimas 52 semanas). Sin antigüedad mínima.
  * Condiciones y prestaciones: Definitiva tras periodo de adaptación de 2 años mediante renta vitalicia; aguinaldo de 15 días de pensión; incapacidad temporal con 100% del salario.
- Cesantía en edad avanzada y vejez:
  * Edades: Cesantía a los 60 años (requiere quedar sin trabajo remunerado); Vejez a los 65 años.
  * Mínimo requerido: 500 semanas.
  * Cálculo: Promedio de últimas 250 semanas (con tope), cuantía básica (Art. 167) más incrementos sobre 500 semanas y factor por edad (75% a los 60 años hasta 100% a los 65).

3. RECOMENDACIONES Y AVISO LEGAL
{{RECOMENDACIONES_PERSONALIZADAS}}
- Confirmar fecha de primera cotización, constancia de semanas cotizadas y simulación oficial ante el IMSS; validar casos de invalidez/incapacidad con abogado especialista en seguridad social.
- AVISO IMPORTANTE: Documento informativo elaborado con base en fuentes públicas consultadas a diciembre de 2026. Las cifras de ejemplo del resumen son hipotéticas/ilustrativas y no sustituyen la resolución oficial del IMSS ni constituyen asesoría legal o financiera individual.
================================================================================''',

    "IMSS_LEY_97": '''================================================================================
INFORME EJECUTIVO DE DIAGNÓSTICO PENSIONAL — IMSS (LEY 97)
Fecha de corte de información: 12 de diciembre de 2026
================================================================================

DATOS DEL CLIENTE
- Nombre: {{NOMBRE_CLIENTE}}
- Edad actual: {{EDAD_ACTUAL}} años
- Semanas cotizadas: {{SEMANAS_COTIZADAS}}
- Saldo acumulado en Afore: ${{SALDO_AFORE}}
- Promedio actualizado (INPC) últimas 500 semanas: ${{SALARIO_PROMEDIO_500_SEM}}
- Tipo de diagnóstico evaluado: {{TIPO_PENSION}}
- Estimación calculada: ${{MONTO_ESTIMADO_MENSUAL}} / mes

1. RESUMEN EJECUTIVO DEL CASO
{{RESUMEN_EJECUTIVO_PERSONALIZADO}}
- Regla de cálculo de retiro: Depende del saldo acumulado en la cuenta Afore para contratar renta vitalicia (aseguradora) o retiro programado (Afore), o bien acceder a pensión garantizada.
- Piso de referencia: Pensión garantizada de $3,540.56 a $11,128.01 mensuales en 2026 según edad, semanas y salario. Retiro anticipado antes de los 60 años si la renta vitalicia supera en más de 30% la pensión garantizada.
- Transición desde invalidez: Según fuente secundaria referida en el resumen, al cumplir 65 años la pensión de invalidez se transforma de forma automática en pensión de vejez.

2. COMPENDIO DE BASES LEGALES Y REGLAS APLICABLES (IMSS LEY 97)
- Invalidez (causas ajenas al trabajo):
  * Fundamento: Art. 141 de la Ley del Seguro Social vigente.
  * Base: Promedio actualizado (INPC) de las últimas 500 semanas.
  * Porcentaje / Requisito: 35% más asignaciones familiares y ayudas asistenciales. Mínimo requerido: 250 semanas (150 semanas si la invalidez es del 75% o más).
- Incapacidad permanente total (riesgo de trabajo):
  * Fundamento: Art. 58, fracción II, Ley del Seguro Social (aplica a Ley 73 y Ley 97).
  * Base y porcentaje: 70% del salario con el que cotizaba al ocurrir el riesgo (en enfermedad de trabajo, promedio de las últimas 52 semanas). Sin antigüedad mínima.
  * Condiciones y prestaciones: Definitiva tras periodo de adaptación de 2 años mediante renta vitalicia; aguinaldo de 15 días de pensión; incapacidad temporal con 100% del salario.
- Cesantía en edad avanzada y vejez:
  * Edades: Cesantía a los 60 años; Vejez a los 65 años.
  * Mínimo requerido: 875 semanas en 2026 (incrementa 25 semanas por año hasta llegar a 1,000 semanas en 2031).
  * Modalidad: Renta vitalicia, retiro programado o pensión garantizada según requisitos y saldo.

3. RECOMENDACIONES Y AVISO LEGAL
{{RECOMENDACIONES_PERSONALIZADAS}}
- Verificar fecha de alta, constancia de semanas cotizadas, estado de cuenta de Afore y simulación oficial ante el IMSS; consultar con abogado especialista en seguridad social en dictámenes de invalidez o incapacidad.
- AVISO IMPORTANTE: Documento informativo elaborado con base en fuentes públicas consultadas a diciembre de 2026. Los ejemplos del resumen son simplificados/hipotéticos y no sustituyen la resolución oficial del IMSS ni constituyen asesoría legal o financiera individual.
================================================================================''',

    "ISSSTE_CUENTAS_INDIVIDUALES": '''================================================================================
INFORME EJECUTIVO DE DIAGNÓSTICO PENSIONAL — ISSSTE (CUENTAS INDIVIDUALES)
Fecha de corte de información: 12 de diciembre de 2026
================================================================================

DATOS DEL CLIENTE
- Nombre: {{NOMBRE_CLIENTE}}
- Edad actual: {{EDAD_ACTUAL}} años
- Años de cotización / servicio: {{ANIOS_COTIZACION}}
- Sueldo básico de referencia: ${{SUELDO_BASICO}}
- Saldo en cuenta individual (y bono, si aplica): ${{SALDO_CUENTA_INDIVIDUAL}}
- Tipo de diagnóstico evaluado: {{TIPO_PENSION}}
- Estimación calculada: ${{MONTO_ESTIMADO_MENSUAL}} / mes

1. RESUMEN EJECUTIVO DEL CASO
{{RESUMEN_EJECUTIVO_PERSONALIZADO}}
- Regla de cálculo de retiro: Depende del saldo de la cuenta individual (más el bono de pensión, si lo hay) para contratar renta vitalicia, retiro programado o recibir pensión garantizada. Si no se cumplen los 25 años de cotización requeridos, los recursos de la cuenta se entregan en una sola exhibición.
- Piso de referencia: Pensión garantizada de $6,676.48 mensuales reportada en 2025. Retiro anticipado antes de los 60 años si la renta vitalicia supera en más de 30% la pensión garantizada.
- Transición desde incapacidad total: La pensión por incapacidad total está vigente hasta los 65 años; a esa edad puede solicitarse pensión de retiro según recursos de la cuenta individual.

2. COMPENDIO DE BASES LEGALES Y REGLAS APLICABLES (ISSSTE CUENTAS INDIVIDUALES)
- Invalidez (causas ajenas al trabajo):
  * Fundamento: Art. 121 de la Ley del ISSSTE.
  * Base: Promedio del sueldo básico del último año.
  * Porcentaje / Requisito: 35%. Mínimo requerido: 5 años de cotización (3 años si la invalidez es del 75% o más).
- Incapacidad permanente total (riesgo de trabajo):
  * Fundamento: Art. 62 de la Ley del ISSSTE.
  * Base y porcentaje: 100% del sueldo básico que percibía al presentarse el riesgo. Sin antigüedad mínima.
  * Condiciones y prestaciones: Vigente hasta los 65 años mediante seguro de pensión; incluye gratificación anual y licencia con 100% del sueldo durante incapacidad temporal.
- Cesantía en edad avanzada y vejez:
  * Edades: Cesantía a los 60 años; Vejez a los 65 años.
  * Mínimo requerido: 25 años de cotización en ambos casos.

3. RECOMENDACIONES Y AVISO LEGAL
{{RECOMENDACIONES_PERSONALIZADAS}}
- Confirmar régimen/bono de 2007, registro de años de servicio y cotización, estado de cuenta y simulación oficial ante el ISSSTE/PENSIONISSSTE; revisar casos de invalidez o incapacidad con abogado especialista en seguridad social.
- AVISO IMPORTANTE: Documento informativo elaborado con base en fuentes públicas consultadas a diciembre de 2026. Las cifras de ejemplo son ilustrativas/hipotéticas y no sustituyen la resolución oficial del ISSSTE ni constituyen asesoría legal o financiera individual.
================================================================================''',

    "ISSSTE_DECIMO_TRANSITORIO": '''================================================================================
INFORME EJECUTIVO DE DIAGNÓSTICO PENSIONAL — ISSSTE (DÉCIMO TRANSITORIO)
Fecha de corte de información: 12 de diciembre de 2026
================================================================================

DATOS DEL CLIENTE
- Nombre: {{NOMBRE_CLIENTE}}
- Edad actual: {{EDAD_ACTUAL}} años
- Años de servicio / cotización: {{ANIOS_SERVICIO}}
- Sueldo básico promedio del último año: ${{SUELDO_BASICO_ULTIMO_ANIO}}
- Tipo de diagnóstico evaluado: {{TIPO_PENSION}}
- Estimación calculada: ${{MONTO_ESTIMADO_MENSUAL}} / mes ({{PORCENTAJE_APLICADO}}%)

1. RESUMEN EJECUTIVO DEL CASO
{{RESUMEN_EJECUTIVO_PERSONALIZADO}}
- Regla de cálculo de retiro: Porcentaje del sueldo básico promedio del último año según tabla por edad/antigüedad o jubilación. En los supuestos del resumen, este régimen entrega una pensión mayor que cuentas individuales.
- Piso de referencia: No se identificó un piso de pensión garantizada en las fuentes consultadas para este régimen.
- Transición desde invalidez o incapacidad: No se encontró información verificada sobre la transición automática desde invalidez/incapacidad al retiro en este régimen; se recomienda consultar a PENSIONISSSTE o a un abogado especialista.

2. COMPENDIO DE BASES LEGALES Y REGLAS APLICABLES (ISSSTE DÉCIMO TRANSITORIO)
- Invalidez (causas ajenas al trabajo):
  * Fundamento: Artículo Décimo Transitorio.
  * Base: Promedio del sueldo básico del último año.
  * Porcentaje / Requisito: De 50% (15 años de servicio) hasta 95% (29 años o más). Mínimo requerido: 15 años de cotización.
- Incapacidad permanente total (riesgo de trabajo):
  * Fundamento: Se asume aplicación análoga al Art. 62 de la Ley del ISSSTE (por verificar).
  * Base y porcentaje: 100% del sueldo básico (por verificar). Sin antigüedad mínima.
  * Duración y prestaciones: Vigencia, condiciones y prestaciones sujetas a verificación (menciona tope de diez veces el salario mínimo para el sueldo básico del ISSSTE).
- Cesantía, edad y tiempo de servicios, y jubilación:
  * Mínimos y porcentajes: Cesantía a los 60 años; Edad y tiempo de servicios con 15 años (50% a 15 años hasta 95% a 29 años); Jubilación al 100% con 30 años (hombres) o 28 años (mujeres).

3. RECOMENDACIONES Y AVISO LEGAL
{{RECOMENDACIONES_PERSONALIZADAS}}
- Confirmar estatus de no elección de bono al 31 de marzo de 2007, constancia de años de servicio y simulación oficial ante el ISSSTE/PENSIONISSSTE; consultar con abogado especialista en seguridad social para casos de invalidez, incapacidad o transiciones.
- AVISO IMPORTANTE: Documento informativo elaborado con base en fuentes públicas consultadas a diciembre de 2026. Varias reglas y cifras provienen de fuentes secundarias o tienen puntos pendientes de verificación. No sustituye la resolución oficial ni constituye asesoría legal o financiera individual.
================================================================================'''
}
# Asegúrate de que regimen_display esté definido antes, así:
PLANTILLAS_PENSIONES = {
    "IMSS_LEY_73": """...""",
    "IMSS_LEY_97": """...""",
    "ISSSTE_DECIMO_TRANSITORIO": """...""",
    "ISSSTE_CUENTAS_INDIVIDUALES": """..."""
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
    

