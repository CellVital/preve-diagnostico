import io
import streamlit as st
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from plantillas import PLANTILLAS_PENSIONES, generar_informe_rellenado

st.set_page_config(
    page_title="Diagnóstico Patrimonial y Previsional",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Diagnóstico Patrimonial y Previsional")
st.markdown("Simulador de proyección de pensión y generación de compendio legal bajo regímenes **IMSS** e **ISSSTE**.")

# --- BARRA LATERAL DE PARÁMETROS ---
with st.sidebar:
    st.header("1. Perfil del Trabajador")
    nombre_cliente = st.text_input("Nombre del Cliente", value="Cliente Evaluado")
    age_current = st.number_input("Edad Actual (años)", min_value=18, max_value=80, value=55, step=1)
    age_retire = st.number_input("Edad Proyectada de Retiro", min_value=60, max_value=80, value=65, step=1)

    st.divider()
    st.header("2. Sistema y Régimen")
    sistema_pension = st.radio("Institución de Seguridad Social", ["IMSS", "ISSSTE"])

    if sistema_pension == "IMSS":
        ley_pension = st.selectbox("Régimen IMSS", ["Ley 73", "Ley 97"])
        regimen_issste = ""
        semanas_cotizadas = st.number_input("Semanas Cotizadas Reconocidas", min_value=0, max_value=3000, value=1200, step=10)
        sbc_vp = st.number_input("Salario Base Mensual Promedio ($ MXN)", min_value=1000.0, max_value=300000.0, value=25000.0, step=500.0)
        saldo_actual_cuenta = st.number_input("Saldo Actual en AFORE ($ MXN)", min_value=0.0, max_value=20000000.0, value=650000.0, step=10000.0)
        years_service = round(semanas_cotizadas / 52, 1)
        salario_base = sbc_vp
    else:
        regimen_issste = st.selectbox("Régimen ISSSTE", ["Artículo Décimo Transitorio", "Cuentas Individuales"])
        ley_pension = ""
        years_service = st.number_input("Años de Servicio Cotizados", min_value=0, max_value=50, value=28, step=1)
        salario_base = st.number_input("Sueldo Básico Mensual ($ MXN)", min_value=1000.0, max_value=300000.0, value=22000.0, step=500.0)
        saldo_actual_cuenta = st.number_input("Saldo en Cuenta Individual / Bono ($ MXN)", min_value=0.0, max_value=20000000.0, value=850000.0, step=10000.0)
        semanas_cotizadas = int(years_service * 52)
        sbc_vp = salario_base

# --- CÁLCULO DE PENSIÓN ESTIMADA ---
tabla_edad_imss = {60: 0.75, 61: 0.80, 62: 0.85, 63: 0.90, 64: 0.95}
factor_edad = 1.0 if age_retire >= 65 else tabla_edad_imss.get(age_retire, 0.75)
porcentaje_aplicado = int(factor_edad * 100)

if sistema_pension == "IMSS":
    regimen_display = ley_pension
    if "73" in ley_pension:
        incrementos = max(0, (semanas_cotizadas - 500) // 52)
        tasa_reemplazo = min(1.0, 0.35 + (incrementos * 0.02))
        pension_estimada = sbc_vp * tasa_reemplazo * factor_edad
    else:
        anios_restantes = max(0, age_retire - age_current)
        saldo_proyectado = saldo_actual_cuenta * ((1 + 0.045) ** anios_restantes) + (sbc_vp * 0.065 * 12 * anios_restantes)
        pension_estimada = saldo_proyectado / 240.0
else:
    regimen_display = regimen_issste
    if "Décimo" in regimen_issste:
        if years_service >= 30:
            porcentaje_aplicado = 100
        elif years_service >= 15:
            porcentaje_aplicado = min(95, 50 + (years_service - 15) * 3)
        else:
            porcentaje_aplicado = 40
        pension_estimada = salario_base * (porcentaje_aplicado / 100.0)
    else:
        anios_restantes = max(0, age_retire - age_current)
        saldo_proyectado = saldo_actual_cuenta * ((1 + 0.045) ** anios_restantes) + (salario_base * 0.113 * 12 * anios_restantes)
        pension_estimada = saldo_proyectado / 240.0

# --- PANEL PRINCIPAL DE RESULTADOS ---
col1, col2, col3 = st.columns(3)
col1.metric("Sistema / Régimen", f"{sistema_pension} - {regimen_display}")
col2.metric("Pensión Mensual Estimada", f"${pension_estimada:,.2f} MXN")
col3.metric("Porcentaje / Factor Aplicado", f"{porcentaje_aplicado}%")

st.info(
    f"Proyección calculada para **{nombre_cliente}** a una edad de retiro de **{age_retire} años** "
    f"bajo el esquema **{sistema_pension} ({regimen_display})**."
)

# --- FUNCIÓN GENERADORA DE PDF EN MEMORIA ---
def generar_pdf_en_memoria(texto_informe):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=54,
        leftMargin=54,
        topMargin=54,
        bottomMargin=54
    )
    story = []

    styles = getSampleStyleSheet()
    titulo_style = ParagraphStyle(
        'TituloInforme',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        spaceAfter=8
    )
    subtitulo_style = ParagraphStyle(
        'SubtituloInforme',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        spaceBefore=8,
        spaceAfter=4
    )
    normal_style = ParagraphStyle(
        'CuerpoInforme',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13
    )

    texto_limpio = str(texto_informe or "").strip()
    if not texto_limpio:
        texto_limpio = "AVISO: No se generó contenido para la plantilla seleccionada."

    for idx, linea in enumerate(texto_limpio.split('\n')):
        linea_actual = linea.strip()
        if not linea_actual:
            story.append(Spacer(1, 8))
            continue

        linea_segura = (
            linea_actual
            .replace('&', '&amp;')
            .replace('<', '&lt;')
            .replace('>', '&gt;')
        )

        if idx == 0:
            story.append(Paragraph(linea_segura, titulo_style))
        elif linea_actual[0].isdigit() and ". " in linea_actual[:4]:
            story.append(Paragraph(linea_segura, subtitulo_style))
        else:
            story.append(Paragraph(linea_segura, normal_style))

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()


# --- INTEGRACIÓN FINAL PARA LA DESCARGA ---
st.divider()
st.subheader("Generación de Documentación Oficial")

datos_cliente_actuales = {
    "NOMBRE_CLIENTE": nombre_cliente,
    "EDAD_ACTUAL": int(age_current),
    "SEMANAS_COTIZADAS": int(semanas_cotizadas),
    "ANIOS_COTIZACION": int(years_service),
    "ANIOS_SERVICIO": int(years_service),
    "SALARIO_PROMEDIO_250_SEM": f"{sbc_vp / 30:,.2f}",
    "SALARIO_PROMEDIO_500_SEM": f"{sbc_vp / 30:,.2f}",
    "SUELDO_BASICO": f"{salario_base:,.2f}",
    "SUELDO_BASICO_ULTIMO_ANIO": f"{salario_base:,.2f}",
    "SALDO_AFORE": f"{saldo_actual_cuenta:,.2f}",
    "SALDO_CUENTA_INDIVIDUAL": f"{saldo_actual_cuenta:,.2f}",
    "TIPO_PENSION": sistema_pension,
    "REGIMEN_ESPECIFICO": regimen_display,
    "MONTO_ESTIMADO_MENSUAL": f"{pension_estimada:,.2f}",
    "PORCENTAJE_APLICADO": str(porcentaje_aplicado),
    "RESUMEN_EJECUTIVO_PERSONALIZADO": (
        f"El perfil evaluado bajo {sistema_pension} ({regimen_display}) proyecta una pensión "
        f"mensual estimada de ${pension_estimada:,.2f} MXN considerando los parámetros actuales de cotización."
    ),
    "RECOMENDACIONES_PERSONALIZADAS": (
        "Se sugiere solicitar constancia actualizada de semanas o años de cotización y evaluar "
        "aportaciones complementarias o estrategias de optimización previas al trámite de retiro."
    )
}

texto_final = generar_informe_rellenado(datos_cliente_actuales)
pdf_bytes = generar_pdf_en_memoria(texto_final)

st.download_button(
    label="Descargar Resumen Ejecutivo y Compendio Legal (PDF)",
    data=pdf_bytes,
    file_name=f"Diagnostico_{sistema_pension}_{regimen_display.replace(' ', '_')}.pdf",
    mime="application/pdf",
    key="btn_descarga_pdf_unico",
    help="Haz clic para descargar tu informe formal en PDF."
)
