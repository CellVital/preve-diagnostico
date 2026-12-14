import streamlit as st
import numpy_financial as npf
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas
import io
from plantillas import PLANTILLAS_PENSIONES, generar_informe_rellenado
from plantillas_issste_solidario import generar_informe_issste_cuentas_individuales
from plantillas_ley97 import generar_informe_ley_97

# --- CONFIGURACIÓN DE PÁGINA Y ESTILOS ---
st.set_page_config(
    page_title="Jesus Marquez - PREVE",
    page_icon="💼",
    layout="wide"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .stApp {
        background-color: #F4F6F9;
        color: #16243E;
    }

    [data-testid="stSidebar"] {
        background-color: #16243E;
        border-right: 1px solid #223558;
    }
    [data-testid="stSidebar"] * {
        color: #F8FAFC !important;
    }
    [data-testid="stSidebar"] .stNumberInput input,
    [data-testid="stSidebar"] .stSelectbox div[data-baseweb="select"] > div {
        background-color: #1F3254 !important;
        color: #FFFFFF !important;
        border-color: #36507D !important;
        border-radius: 8px !important;
    }

    .preve-top-banner {
        background: linear-gradient(90deg, #C99A2E 0%, #DFB346 55%, #C99A2E 100%);
        color: #16243E;
        padding: 16px 26px;
        border-radius: 12px;
        box-shadow: 0 4px 14px rgba(22, 36, 62, 0.12);
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 22px;
        border: 1px solid #B5861D;
    }
    .preve-brand-title {
        font-size: 1.55rem;
        font-weight: 800;
        color: #16243E;
        letter-spacing: 0.4px;
        margin: 0;
    }
    .preve-brand-pill {
        background-color: #16243E;
        color: #E7BE56;
        font-size: 0.78rem;
        font-weight: 700;
        padding: 6px 14px;
        border-radius: 999px;
        letter-spacing: 0.5px;
    }

    .section-header-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin: 10px 0 14px 0;
    }
    .section-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #16243E;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        margin: 0;
    }
    .gold-badge {
        background-color: #D4A437;
        color: #16243E;
        font-weight: 700;
        font-size: 0.75rem;
        padding: 5px 12px;
        border-radius: 6px;
    }

    .kpi-card {
        background-color: #FFFFFF;
        border: 1px solid #E5E9F0;
        border-top: 3px solid #16243E;
        border-radius: 12px;
        padding: 18px 20px;
        box-shadow: 0 2px 8px rgba(22, 36, 62, 0.04);
        margin-bottom: 14px;
    }
    .kpi-card.gold-accent {
        border-top: 3px solid #D4A437;
    }
    .kpi-label {
        font-size: 0.76rem;
        font-weight: 700;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 8px;
    }
    .kpi-value {
        font-size: 1.55rem;
        font-weight: 800;
        color: #16243E;
        line-height: 1.2;
    }
    .kpi-value.gold-text {
        color: #B48419;
    }
    .kpi-sub {
        font-size: 0.78rem;
        color: #64748B;
        margin-top: 6px;
    }
</style>
""", unsafe_allow_html=True)

# --- ENCABEZADO PRINCIPAL ---
st.markdown("""
<div class="preve-top-banner">
    <h1 class="preve-brand-title">Jesus Marquez - PREVE</h1>
    <span class="preve-brand-pill">DIAGNÓSTICO PATRIMONIAL Y PREVISIONAL</span>
</div>
""", unsafe_allow_html=True)

# --- TABLA DE REFERENCIA SIEFORE (RENDIMIENTO HASTA EL RETIRO) ---
TABLA_SIEFORE = [
    {"siefore": "1995-1999", "anio_min": 1995, "anio_max": 1999, "edad_min": 27, "edad_max": 31, "tasa_promedio": 0.0836, "tasa_profuturo": 0.0946, "diferencia": "+1.10 pp"},
    {"siefore": "1990-1994", "anio_min": 1990, "anio_max": 1994, "edad_min": 32, "edad_max": 36, "tasa_promedio": 0.0835, "tasa_profuturo": 0.0946, "diferencia": "+1.11 pp"},
    {"siefore": "1985-1989", "anio_min": 1985, "anio_max": 1989, "edad_min": 37, "edad_max": 41, "tasa_promedio": 0.0828, "tasa_profuturo": 0.0947, "diferencia": "+1.19 pp"},
    {"siefore": "1980-1984", "anio_min": 1980, "anio_max": 1984, "edad_min": 42, "edad_max": 46, "tasa_promedio": 0.0820, "tasa_profuturo": 0.0932, "diferencia": "+1.12 pp"},
    {"siefore": "1975-1979", "anio_min": 1975, "anio_max": 1979, "edad_min": 47, "edad_max": 51, "tasa_promedio": 0.0806, "tasa_profuturo": 0.0917, "diferencia": "+1.11 pp"},
    {"siefore": "1970-1974", "anio_min": 1970, "anio_max": 1974, "edad_min": 52, "edad_max": 56, "tasa_promedio": 0.0790, "tasa_profuturo": 0.0886, "diferencia": "+0.96 pp"},
    {"siefore": "1965-1969", "anio_min": 1965, "anio_max": 1969, "edad_min": 57, "edad_max": 61, "tasa_promedio": 0.0774, "tasa_profuturo": 0.0849, "diferencia": "+0.75 pp"},
    {"siefore": "1960-1964", "anio_min": 1960, "anio_max": 1964, "edad_min": 62, "edad_max": 66, "tasa_promedio": 0.0733, "tasa_profuturo": 0.0801, "diferencia": "+0.68 pp"},
]

TASA_REAL_RENTA_VITALICIA = 0.0370      # 3.7% tasa real fija
TASA_REAL_RETIROS_PROGRAMADOS = 0.0448  # 4.48% tasa real promedio anual fija
ESPERANZA_VIDA_REFERENCIA = 85

def obtener_fila_siefore(edad_actual, anio_nacimiento=None):
    if anio_nacimiento is not None:
        for fila in TABLA_SIEFORE:
            if fila["anio_min"] <= anio_nacimiento <= fila["anio_max"]:
                return fila
        if anio_nacimiento > 1999:
            return TABLA_SIEFORE[0]
        return TABLA_SIEFORE[-1]

    for fila in TABLA_SIEFORE:
        if fila["edad_min"] <= edad_actual <= fila["edad_max"]:
            return fila
    if edad_actual < 27:
        return TABLA_SIEFORE[0]
    return TABLA_SIEFORE[-1]

# --- FUNCIONES DE CÁLCULO ---
def calcular_sbc_promedio_proyectado_pv(salario_actual, anos_para_retiro, tasa_crecimiento_anual=0.04, tasa_descuento_anual=0.05):
    meses_totales = int(round(anos_para_retiro * 12))
    if meses_totales <= 0:
        return salario_actual, salario_actual

    meses_finales = 60
    salarios_ultimos_5_anos = []

    for mes in range(1, meses_totales + 1):
        salario_mensual_proyectado = salario_actual * ((1 + tasa_crecimiento_anual) ** (mes / 12))
        if mes > (meses_totales - meses_finales):
            salarios_ultimos_5_anos.append(salario_mensual_proyectado)

    sbc_nominal_promedio = sum(salarios_ultimos_5_anos) / len(salarios_ultimos_5_anos)
    sbc_valor_presente = sbc_nominal_promedio / ((1 + tasa_descuento_anual) ** anos_para_retiro)

    return sbc_nominal_promedio, sbc_valor_presente

def calcular_pension_ley_73(salario_promedio_diario, semanas):
    if semanas < 500:
        return 0.0
    cuantia_basica = salario_promedio_diario * 0.20 * 365 / 12
    incrementos = max(0, (semanas - 500) // 52) * (salario_promedio_diario * 0.0245 * 365 / 12)
    return (cuantia_basica + incrementos) * 1.15

def calcular_pension_issste_decimo(sueldo_basico_promedio, anos_servicio):
    if anos_servicio < 15:
        return 0.0
    if anos_servicio >= 30:
        porcentaje = 1.0
    else:
        porcentaje = 0.50 + ((anos_servicio - 15) * 0.0333)
    return sueldo_basico_promedio * min(1.0, porcentaje)

def calcular_ahorro_solidario_mensual(sueldo_basico, porcentaje_trabajador):
    """
    Regla ISSSTE Cuentas Individuales:
    - Trabajador aporta porcentaje_trabajador (0.0, 0.01 o 0.02) del sueldo básico.
    - Dependencia aporta $3.25 por cada $1.00 del trabajador (3.25 * porcentaje_trabajador).
    - Con 1% entra 4.25% del sueldo básico; con 2% entra 8.50% del sueldo básico.
    """
    pct = max(0.0, min(0.02, float(porcentaje_trabajador)))
    aporte_trabajador = sueldo_basico * pct
    aporte_dependencia = aporte_trabajador * 3.25
    aporte_total_solidario = aporte_trabajador + aporte_dependencia
    porcentaje_total_combinado = pct * 4.25
    return aporte_trabajador, aporte_dependencia, aporte_total_solidario, porcentaje_total_combinado

def proyectar_saldo_cuenta_individual(saldo_inicial, aporte_mensual_adicional, anos, tasa_acumulacion_anual):
    """
    Proyecta el saldo del fondo hasta la edad de retiro usando la tasa SIEFORE de acumulación.
    """
    meses = max(0, int(round(anos * 12)))
    if meses <= 0:
        return saldo_inicial
    tasa_mensual = tasa_acumulacion_anual / 12.0
    vf_saldo = saldo_inicial * ((1 + tasa_acumulacion_anual) ** anos)
    if aporte_mensual_adicional > 0:
        if tasa_mensual > 0:
            vf_aportes = aporte_mensual_adicional * (((1 + tasa_mensual) ** meses - 1) / tasa_mensual)
        else:
            vf_aportes = aporte_mensual_adicional * meses
    else:
        vf_aportes = 0.0
    return vf_saldo + vf_aportes

def calcular_mensualidad_modalidad(saldo_al_retiro, tasa_real_anual, edad_retiro=65, esperanza_vida=ESPERANZA_VIDA_REFERENCIA):
    """
    Calcula la mensualidad a partir del saldo al retiro con una tasa real anual fija
    y una esperanza de vida de 85 años.
    """
    meses_a_cubrir = max(1, (esperanza_vida - edad_retiro) * 12)
    tasa_mensual = max(0.0, tasa_real_anual) / 12.0
    if saldo_al_retiro <= 0:
        return 0.0
    if tasa_mensual > 0:
        return max(0.0, float(-npf.pmt(tasa_mensual, meses_a_cubrir, saldo_al_retiro)))
    return saldo_al_retiro / meses_a_cubrir

def calcular_pensiones_riesgo_invalidez(sistema_pension, ley_o_regimen, salario_mensual_ref):
    salario_diario_ref = salario_mensual_ref / 30.0
    cuantia_invalidez_30_4 = salario_diario_ref * 30.4 * 0.35

    if sistema_pension == "IMSS":
        pension_invalidez = cuantia_invalidez_30_4
        pension_incapacidad = salario_diario_ref * 365 * 0.70 / 12
    else:
        if ley_o_regimen == "Artículo Décimo Transitorio":
            pension_invalidez = salario_mensual_ref * 0.35
            pension_incapacidad = salario_mensual_ref * 1.00
        else:
            pension_invalidez = cuantia_invalidez_30_4
            pension_incapacidad = salario_mensual_ref * 1.00

    return pension_invalidez, pension_incapacidad

def proyectar_necesidad_vida(ingreso_anual, anos_proteccion=10, tasa_rendimiento=0.03):
    return npf.pv(tasa_rendimiento, anos_proteccion, -ingreso_anual)

# --- BARRA LATERAL ---
with st.sidebar:
    st.markdown("### Parámetros del Cliente")
    sistema_pension = st.selectbox("Sistema de Pensión", ["IMSS", "ISSSTE"])

    porcentaje_ahorro_solidario = 0.0
    modalidad_retiro_ci = "Renta Vitalicia"
    criterio_tasa_siefore = "Tasa promedio del sistema"
    usar_anio_nac = False
    anio_nac_input = None

    if sistema_pension == "IMSS":
        ley_pension = st.selectbox("Régimen IMSS", ["Ley 73", "Ley 97"])
        semanas_cotizadas = st.number_input("Semanas cotizadas", min_value=0, value=1000, step=10)
        regimen_display = ley_pension
        years_service = 0
        if ley_pension == "Ley 97":
            st.markdown("### Modalidad y SIEFORE (Ley 97)")
            modalidad_retiro_ci = st.selectbox("Modalidad al retiro (85 años)", ["Renta Vitalicia", "Retiros Programados"])
            usar_anio_nac = st.checkbox("Ubicar SIEFORE por año de nacimiento", value=False, key="chk_anio_ley97")
            if usar_anio_nac:
                anio_nac_input = st.number_input("Año de nacimiento", min_value=1950, max_value=2010, value=1991, step=1, key="num_anio_ley97")
            criterio_tasa_siefore = st.selectbox(
                "Rendimiento del fondo hasta retiro (SIEFORE)",
                ["Tasa promedio del sistema", "Tasa más alta (Profuturo)"],
                key="sel_siefore_ley97"
            )
    else:
        regimen_issste = st.selectbox("Régimen ISSSTE", ["Artículo Décimo Transitorio", "Cuentas Individuales"])
        years_service = st.number_input("Años de servicio", min_value=0, value=20, step=1)
        regimen_display = regimen_issste
        semanas_cotizadas = 0

        if regimen_issste == "Cuentas Individuales":
            st.markdown("### Modalidad y SIEFORE (Cuentas Individuales)")
            modalidad_retiro_ci = st.selectbox("Modalidad al retiro (85 años)", ["Renta Vitalicia", "Retiros Programados"], key="sel_mod_issste")
            usar_anio_nac = st.checkbox("Ubicar SIEFORE por año de nacimiento", value=False, key="chk_anio_issste")
            if usar_anio_nac:
                anio_nac_input = st.number_input("Año de nacimiento", min_value=1950, max_value=2010, value=1991, step=1, key="num_anio_issste")
            criterio_tasa_siefore = st.selectbox(
                "Rendimiento del fondo hasta retiro (SIEFORE)",
                ["Tasa promedio del sistema", "Tasa más alta (Profuturo)"],
                key="sel_siefore_issste"
            )

            st.markdown("### Ahorro Solidario (ISSSTE)")
            opcion_solidario = st.selectbox(
                "Aportación opcional del trabajador (% sueldo básico)",
                options=[0, 1, 2],
                index=2,
                format_func=lambda x: f"{x}% (Total combinado: {x * 4.25:.2f}%)" if x > 0 else "0% (Sin ahorro solidario)"
            )
            porcentaje_ahorro_solidario = opcion_solidario / 100.0

    st.markdown("### Ingresos y Edades")
    salario_base = st.number_input("Salario / Sueldo básico mensual actual ($)", min_value=0.0, value=25000.0, step=1000.0)
    usar_salario_actual_riesgos = st.checkbox(
        "Usar salario mensual actual en Invalidez e Incapacidad",
        value=True,
        help="Si se desmarca, usa el SBC proyectado a valor presente."
    )
    ingreso_objetivo = st.number_input("Salario mensual objetivo para el retiro ($)", min_value=0.0, value=30000.0, step=1000.0)
    age_current = st.number_input("Edad actual", min_value=18, max_value=99, value=35, step=1)
    age_retirement = st.number_input("Edad de retiro proyectada", min_value=50, max_value=84, value=65, step=1)

    st.markdown("### Ahorro e Inversiones")
    saldo_actual_cuenta = st.number_input("Saldo actual en AFORE / Cuenta Individual ($)", min_value=0.0, value=200000.0, step=10000.0)
    saldo_ahorro_actual = st.number_input("Saldo de ahorro acumulado en otros instrumentos ($)", min_value=0.0, value=100000.0, step=10000.0)
    contribution_monthly = st.number_input("Aportación mensual adicional proyectada ($)", min_value=0.0, value=3000.0, step=500.0)
    tasa_rendimiento_real = st.number_input("Tasa de rendimiento real anual esperada (%)", min_value=0.0, max_value=30.0, value=4.0, step=0.5) / 100.0

# --- PROCESAMIENTO ---
anos_para_retiro = max(0, age_retirement - age_current)
sbc_nominal, sbc_vp = calcular_sbc_promedio_proyectado_pv(salario_base, anos_para_retiro)

es_issste_cuentas_ind = (sistema_pension == "ISSSTE" and regimen_issste == "Cuentas Individuales")
es_imss_ley_97 = (sistema_pension == "IMSS" and ley_pension == "Ley 97")
es_cuenta_individual = (es_issste_cuentas_ind or es_imss_ley_97)

fila_siefore = obtener_fila_siefore(age_current, anio_nac_input if usar_anio_nac else None)
tasa_promedio_siefore = fila_siefore["tasa_promedio"]
tasa_profuturo_siefore = fila_siefore["tasa_profuturo"]
tasa_acumulacion_siefore = tasa_profuturo_siefore if criterio_tasa_siefore == "Tasa más alta (Profuturo)" else tasa_promedio_siefore

aporte_trab_solidario, aporte_dep_solidario, aporte_total_solidario, pct_total_solidario = calcular_ahorro_solidario_mensual(
    salario_base,
    porcentaje_ahorro_solidario if es_issste_cuentas_ind else 0.0
)

saldo_cuenta_proyectado = saldo_actual_cuenta
pension_renta_vitalicia = 0.0
pension_retiros_programados = 0.0
tasa_aplicada_modalidad = 0.0

if sistema_pension == "IMSS":
    if ley_pension == "Ley 73":
        salario_diario_vp = sbc_vp / 30.0
        pension_estimada = calcular_pension_ley_73(salario_diario_vp, semanas_cotizadas)
    else:
        saldo_cuenta_proyectado = proyectar_saldo_cuenta_individual(
            saldo_actual_cuenta, 0.0, anos_para_retiro, tasa_acumulacion_siefore
        )
        pension_renta_vitalicia = calcular_mensualidad_modalidad(
            saldo_cuenta_proyectado, TASA_REAL_RENTA_VITALICIA, age_retirement, ESPERANZA_VIDA_REFERENCIA
        )
        pension_retiros_programados = calcular_mensualidad_modalidad(
            saldo_cuenta_proyectado, TASA_REAL_RETIROS_PROGRAMADOS, age_retirement, ESPERANZA_VIDA_REFERENCIA
        )
        if modalidad_retiro_ci == "Renta Vitalicia":
            pension_estimada = pension_renta_vitalicia
            tasa_aplicada_modalidad = TASA_REAL_RENTA_VITALICIA
        else:
            pension_estimada = pension_retiros_programados
            tasa_aplicada_modalidad = TASA_REAL_RETIROS_PROGRAMADOS
else:
    if regimen_issste == "Artículo Décimo Transitorio":
        pension_estimada = calcular_pension_issste_decimo(sbc_vp, years_service)
    else:
        saldo_cuenta_proyectado = proyectar_saldo_cuenta_individual(
            saldo_actual_cuenta, aporte_total_solidario, anos_para_retiro, tasa_acumulacion_siefore
        )
        pension_renta_vitalicia = calcular_mensualidad_modalidad(
            saldo_cuenta_proyectado, TASA_REAL_RENTA_VITALICIA, age_retirement, ESPERANZA_VIDA_REFERENCIA
        )
        pension_retiros_programados = calcular_mensualidad_modalidad(
            saldo_cuenta_proyectado, TASA_REAL_RETIROS_PROGRAMADOS, age_retirement, ESPERANZA_VIDA_REFERENCIA
        )
        if modalidad_retiro_ci == "Renta Vitalicia":
            pension_estimada = pension_renta_vitalicia
            tasa_aplicada_modalidad = TASA_REAL_RENTA_VITALICIA
        else:
            pension_estimada = pension_retiros_programados
            tasa_aplicada_modalidad = TASA_REAL_RETIROS_PROGRAMADOS

salario_ref_riesgos = salario_base if usar_salario_actual_riesgos else sbc_vp
pension_invalidez, pension_incapacidad = calcular_pensiones_riesgo_invalidez(
    sistema_pension,
    regimen_display,
    salario_ref_riesgos
)

brecha_mensual = ingreso_objetivo - pension_estimada
tasa_mensual = tasa_rendimiento_real / 12.0
meses_ahorro = anos_para_retiro * 12

if anos_para_retiro > 0:
    futuro_ahorro_actual = saldo_ahorro_actual * ((1 + tasa_rendimiento_real) ** anos_para_retiro)
    if tasa_mensual > 0:
        futuro_aportaciones = contribution_monthly * (((1 + tasa_mensual) ** meses_ahorro - 1) / tasa_mensual)
    else:
        futuro_aportaciones = contribution_monthly * meses_ahorro
    patrimonio_final_proyectado = futuro_ahorro_actual + futuro_aportaciones
else:
    patrimonio_final_proyectado = saldo_ahorro_actual

capital_requerido_retiro = 0.0
capital_meta_neto = 0.0
ahorro_mensual_requerido = 0.0

if brecha_mensual > 0:
    anos_retiro = max(1, ESPERANZA_VIDA_REFERENCIA - age_retirement)
    capital_requerido_retiro = npf.pv(0.03 / 12, anos_retiro * 12, -brecha_mensual)
    capital_meta_neto = max(0.0, capital_requerido_retiro - patrimonio_final_proyectado)

    if anos_para_retiro > 0 and capital_meta_neto > 0:
        if tasa_mensual > 0:
            ahorro_mensual_requerido = npf.pmt(tasa_mensual, meses_ahorro, 0, -capital_meta_neto)
        else:
            ahorro_mensual_requerido = capital_meta_neto / meses_ahorro
    else:
        ahorro_mensual_requerido = capital_meta_neto

necesidad_seguro_vida = proyectar_necesidad_vida(ingreso_objetivo * 12)

def render_kpi(label, value, subtitle="", gold=False):
    card_cls = "kpi-card gold-accent" if gold else "kpi-card"
    val_cls = "kpi-value gold-text" if gold else "kpi-value"
    sub_html = f'<div class="kpi-sub">{subtitle}</div>' if subtitle else ""
    st.markdown(f"""
    <div class="{card_cls}">
        <div class="kpi-label">{label}</div>
        <div class="{val_cls}">{value}</div>
        {sub_html}
    </div>
    """, unsafe_allow_html=True)

# --- INFORME EJECUTIVO INTERACTIVO ---
st.markdown(f"""
<div class="section-header-row">
    <h2 class="section-title">Resumen de Retiro y Brecha Pensional</h2>
    <span class="gold-badge">{sistema_pension} · {regimen_display}{f" · {modalidad_retiro_ci}" if es_cuenta_individual else ""}</span>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    render_kpi("SBC Promedio Proyectado (VP)", f"${sbc_vp:,.2f}", "Valor presente estimado")
with col2:
    sub_pension = f"{modalidad_retiro_ci} ({tasa_aplicada_modalidad*100:.2f}% real a 85 años)" if es_cuenta_individual else "Proyección al retiro"
    render_kpi("Pensión Estimada Mensual", f"${pension_estimada:,.2f}", sub_pension, gold=True)
with col3:
    render_kpi("Brecha Pensional Mensual", f"${max(0.0, brecha_mensual):,.2f}", f"Objetivo: ${ingreso_objetivo:,.2f}/mes")

col4, col5, col6 = st.columns(3)
with col4:
    render_kpi("Patrimonio Final Proyectado", f"${patrimonio_final_proyectado:,.2f}", f"Horizonte: {anos_para_retiro} años", gold=True)
with col5:
    render_kpi("Capital Objetivo Neto Faltante", f"${capital_meta_neto:,.2f}", "Cobertura post-retiro")
with col6:
    render_kpi("Aportación Mensual Requerida", f"${ahorro_mensual_requerido:,.2f}", "Para cerrar la brecha")

# --- PANEL COMPARATIVO PARA CUENTAS INDIVIDUALES (ISSSTE C.I. Y LEY 97) ---
if es_cuenta_individual:
    st.markdown(f"""
    <div class="section-header-row">
        <h2 class="section-title">Rendimiento SIEFORE y Modalidades a 85 Años ({regimen_display})</h2>
        <span class="gold-badge">SIEFORE {fila_siefore["siefore"]}</span>
    </div>
    """, unsafe_allow_html=True)

    col_ci1, col_ci2, col_ci3 = st.columns(3)
    with col_ci1:
        render_kpi(
            "Saldo Proyectado al Retiro",
            f"${saldo_cuenta_proyectado:,.2f}",
            f"Acumulación SIEFORE {criterio_tasa_siefore.lower()}: {tasa_acumulacion_siefore*100:.2f}% anual",
            gold=True
        )
    with col_ci2:
        render_kpi(
            "Renta Vitalicia (3.70% Real · 85 Años)",
            f"${pension_renta_vitalicia:,.2f}/mes",
            "Tasa real fija 3.7% · Esperanza de vida 85 años",
            gold=(modalidad_retiro_ci == "Renta Vitalicia")
        )
    with col_ci3:
        render_kpi(
            "Retiros Programados (4.48% Real · 85 Años)",
            f"${pension_retiros_programados:,.2f}/mes",
            "Tasa real promedio anual fija 4.48% · 85 años",
            gold=(modalidad_retiro_ci == "Retiros Programados")
        )

if es_issste_cuentas_ind:
    st.markdown("""
    <div class="section-header-row">
        <h2 class="section-title">Subcuenta de Ahorro Solidario (ISSSTE)</h2>
        <span class="gold-badge">APORTE 1:3.25</span>
    </div>
    """, unsafe_allow_html=True)

    col_as1, col_as2, col_as3 = st.columns(3)
    with col_as1:
        render_kpi(
            "Aporte Trabajador + Dependencia",
            f"${aporte_total_solidario:,.2f}/mes",
            f"Trabajador: ${aporte_trab_solidario:,.2f} ({porcentaje_ahorro_solidario*100:.0f}%) · Dep.: ${aporte_dep_solidario:,.2f}",
            gold=True
        )
    with col_as2:
        render_kpi(
            "Porcentaje Combinado Acreditado",
            f"{pct_total_solidario:.2f}%",
            "Sobre sueldo básico mensual"
        )
    with col_as3:
        render_kpi(
            "Saldo Cuenta Individual Proyectado",
            f"${saldo_cuenta_proyectado:,.2f}",
            f"Incluye ahorro solidario a {anos_para_retiro} años",
            gold=True
        )

st.markdown("""
<div class="section-header-row">
    <h2 class="section-title">Protección Patrimonial y Riesgos</h2>
    <span class="gold-badge">INVALIDEZ E IPT</span>
</div>
""", unsafe_allow_html=True)

col_prot1, col_prot2, col_prot3 = st.columns(3)
with col_prot1:
    render_kpi("Suma Asegurada de Vida Recomendada", f"${necesidad_seguro_vida:,.2f}", "Protección familiar a 10 años")
with col_prot2:
    render_kpi("Pensión Estimada por Invalidez", f"${pension_invalidez:,.2f}", "Riesgo no profesional", gold=True)
with col_prot3:
    render_kpi("Pensión IPT por Riesgo de Trabajo", f"${pension_incapacidad:,.2f}", "Incapacidad permanente total", gold=True)

# --- CONFIGURACIÓN DE PÁGINA PARA PDF CON ENCABEZADO PERSONALIZADO ---
class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        canvas.Canvas.__init__(self, *args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_decorations(self, page_count):
        self.saveState()

        # 1. Barra superior Azul Marino gruesa
        self.setFillColor(colors.HexColor("#16243E"))
        self.rect(0, letter[1] - 54, letter[0], 54, fill=1, stroke=0)

        # 2. Título en color Dorado dentro de la barra azul
        self.setFillColor(colors.HexColor("#D4A437"))
        self.setFont("Helvetica-Bold", 15)
        self.drawString(54, letter[1] - 34, "Jesus Marquez - PREVE")

        # Subtítulo alineado a la derecha dentro de la misma barra
        self.setFont("Helvetica-Bold", 8.5)
        self.drawRightString(letter[0] - 54, letter[1] - 33, "DIAGNÓSTICO PATRIMONIAL Y PREVISIONAL")

        # Pie de página
        self.setFont("Helvetica", 9)
        self.setFillColor(colors.HexColor("#64748B"))
        self.drawRightString(letter[0] - 54, 30, f"Página {self._pageNumber} de {page_count}")

        self.restoreState()

# --- FUNCIÓN GENERADORA DE PDF ---
def generar_pdf_en_memoria(texto_informe):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=54,
        leftMargin=54,
        topMargin=70,
        bottomMargin=54
    )
    story = []

    styles = getSampleStyleSheet()
    titulo_style = ParagraphStyle(
        'TituloInforme',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        spaceAfter=15,
        textColor=styles['Normal'].textColor
    )
    subtitulo_style = ParagraphStyle(
        'SubtituloInforme',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        spaceBefore=12,
        spaceAfter=6,
        textColor=styles['Normal'].textColor
    )
    normal_style = ParagraphStyle(
        'CuerpoInforme',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5
    )

    texto_limpio = str(texto_informe or "").strip()
    if not texto_limpio:
        texto_limpio = "AVISO: No se generó contenido para la plantilla seleccionada."

    for idx, linea in enumerate(texto_limpio.split('\n')):
        linea_actual = linea.strip()
        if not linea_actual:
            story.append(Spacer(1, 6))
            continue

        linea_segura = (
            linea_actual
            .replace('&', '&amp;')
            .replace('<', '&lt;')
            .replace('>', '&gt;')
        )

        if idx == 0:
            story.append(Paragraph(linea_segura, titulo_style))
        elif (linea_actual[0].isdigit() and (linea_actual[1:3] == ". " or linea_actual[2:3] == ". ")) or "FUNDAMENTO" in linea_actual or "ESTIMACIÓN" in linea_actual or "RESUMEN" in linea_actual or "RECOMENDACIONES" in linea_actual or "PROTECCIÓN" in linea_actual or "AHORRO SOLIDARIO" in linea_actual or "MODALIDAD" in linea_actual or "PROYECCIÓN" in linea_actual:
            story.append(Paragraph(linea_segura, subtitulo_style))
        else:
            story.append(Paragraph(linea_segura, normal_style))

    doc.build(story, canvasmaker=NumberedCanvas)
    buffer.seek(0)
    return buffer.getvalue()

# --- INTEGRACIÓN FINAL PARA LA DESCARGA ---
st.divider()
st.subheader("Generación de Documentación Oficial")

if sistema_pension == "IMSS":
    regimen_display = ley_pension
else:
    regimen_display = regimen_issste

datos_cliente_actuales = {
    "NOMBRE_CLIENTE": "Cliente Evaluado",
    "EDAD_ACTUAL": int(age_current),
    "EDAD_RETIRO": int(age_retirement),
    "ANIOS_PARA_RETIRO": int(anos_para_retiro),
    "SEMANAS_COTIZADAS": int(semanas_cotizadas),
    "ANIOS_COTIZACION": int(years_service),
    "ANIOS_SERVICIO": int(years_service),
    "SALARIO_PROMEDIO_250_SEM": f"{sbc_vp/30:,.2f}",
    "SALARIO_PROMEDIO_500_SEM": f"{sbc_vp/30:,.2f}",
    "SUELDO_BASICO": f"{salario_base:,.2f}",
    "SUELDO_BASICO_ULTIMO_ANIO": f"{salario_base:,.2f}",
    "SALDO_AFORE": f"{saldo_actual_cuenta:,.2f}",
    "SALDO_CUENTA_INDIVIDUAL": f"{saldo_actual_cuenta:,.2f}",
    "SALDO_CUENTA_INDIVIDUAL_PROYECTADO": f"{saldo_cuenta_proyectado:,.2f}",
    "MODALIDAD_RETIRO": modalidad_retiro_ci,
    "TASA_APLICADA_MODALIDAD": f"{tasa_aplicada_modalidad * 100:.2f}%" if es_cuenta_individual else "N/A",
    "PENSION_RENTA_VITALICIA": f"{pension_renta_vitalicia:,.2f}",
    "PENSION_RETIROS_PROGRAMADOS": f"{pension_retiros_programados:,.2f}",
    "SIEFORE_RANGO": fila_siefore["siefore"],
    "TASA_PROMEDIO_SIEFORE": f"{tasa_promedio_siefore * 100:.2f}%",
    "TASA_PROFUTURO_SIEFORE": f"{tasa_profuturo_siefore * 100:.2f}%",
    "PORCENTAJE_AHORRO_SOLIDARIO_TRABAJADOR": f"{porcentaje_ahorro_solidario * 100:.0f}%",
    "PORCENTAJE_AHORRO_SOLIDARIO_COMBINADO": f"{pct_total_solidario:.2f}%",
    "APORTE_MENSUAL_SOLIDARIO_TRABAJADOR": f"{aporte_trab_solidario:,.2f}",
    "APORTE_MENSUAL_SOLIDARIO_DEPENDENCIA": f"{aporte_dep_solidario:,.2f}",
    "APORTE_MENSUAL_SOLIDARIO_TOTAL": f"{aporte_total_solidario:,.2f}",
    "TIPO_PENSION": sistema_pension,
    "REGIMEN_ESPECIFICO": regimen_display,
    "MONTO_ESTIMADO_MENSUAL": f"{pension_estimada:,.2f}",
    "PORCENTAJE_APLICADO": "75",
    "RESUMEN_EJECUTIVO_PERSONALIZADO": (
        f"El perfil evaluado proyecta una pensión mensual estimada de ${pension_estimada:,.2f} MXN"
        + (
            f" bajo la modalidad de {modalidad_retiro_ci} (tasa real {tasa_aplicada_modalidad * 100:.2f}%, esperanza de vida {ESPERANZA_VIDA_REFERENCIA} años; "
            f"Renta Vitalicia 3.70%: ${pension_renta_vitalicia:,.2f} MXN/mes | Retiros Programados 4.48%: ${pension_retiros_programados:,.2f} MXN/mes)"
            if es_cuenta_individual else ""
        )
        + f", con una brecha pensional de ${max(0.0, brecha_mensual):,.2f} MXN respecto al ingreso objetivo. "
        f"El patrimonio final estimado es de ${patrimonio_final_proyectado:,.2f} MXN.\n\n"
        + (
            f"SUBCUENTA DE AHORRO SOLIDARIO (ISSSTE CUENTAS INDIVIDUALES):\n"
            f"• Opción seleccionada del trabajador: {porcentaje_ahorro_solidario * 100:.0f}% del sueldo básico (${aporte_trab_solidario:,.2f} MXN/mes).\n"
            f"• Aportación de la dependencia ($3.25 por cada $1.00): ${aporte_dep_solidario:,.2f} MXN/mes.\n"
            f"• Total acreditado mensualmente: ${aporte_total_solidario:,.2f} MXN/mes ({pct_total_solidario:.2f}% del sueldo básico).\n"
            f"• Saldo proyectado en Cuenta Individual al retiro: ${saldo_cuenta_proyectado:,.2f} MXN.\n\n"
            if es_issste_cuentas_ind else ""
        )
        + f"PROTECCIÓN ANTE RIESGOS:\n"
        f"• Pensión Estimada por Invalidez (Riesgo No Profesional): ${pension_invalidez:,.2f} MXN mensuales.\n"
        f"• Pensión por Incapacidad Permanente Total (Riesgo de Trabajo): ${pension_incapacidad:,.2f} MXN mensuales."
    ),
    "RECOMENDACIONES_PERSONALIZADAS": (
        f"Se recomienda realizar aportaciones mensuales de ${ahorro_mensual_requerido:,.2f} MXN para cerrar el capital faltante. "
        f"Asimismo, se sugiere contratar un seguro de vida con suma asegurada de ${necesidad_seguro_vida:,.2f} MXN para protección familiar y validar el dictamen de invalidez o incapacidad."
    )
}

if es_issste_cuentas_ind:
    texto_final = generar_informe_issste_cuentas_individuales(datos_cliente_actuales)
elif es_imss_ley_97:
    texto_final = generar_informe_ley_97(datos_cliente_actuales)
else:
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
