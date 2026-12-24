# (هذا مشروع التدريب التعاوني مع مدينة الملك عبد الله الطبية في مركز الأورام في جدة *.*)

import streamlit as st

st.set_page_config(page_title="Thamer Calculator the Dosimeter >.<", layout="wide")
import streamlit.components.v1 as components

GTM_ID = "GTM-N8XHHZ77"
components.html(
    f"""
    <script async src="https://www.googletagmanager.com/gtm.js?id={GTM_ID}"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
    </script>
    """,
    height=0,
)
#(هذا عشان أعرف مين شاف المشروع ٨.٨)

st.title("Thamer Calculator the Dosimeter - TRS-398 Worksheet (Photon Beam)")
st.markdown("a good thing to help the physicists in their work ^.^")

# --- القسم الأول: ظروف القياس المرجعية ووحدة المعالجة ---
st.header("1. Radiation Treatment Unit & Reference Conditions")
col1, col2, col3 = st.columns(3)

with col1:
    accelerator = st.text_input("Accelerator Model", value="true_beam1")
    nominal_mv = st.number_input("Nominal MV Potential", value=6.0)
    mu_min = st.number_input("Nominal Dose Rate (MU/min)", value=300.0)

with col2:
    beam_quality = st.number_input("Beam Quality Q (TPR20,10)", value=0.668, format="%.3f")
    setup_type = st.selectbox("Setup Type", ["SSD", "SAD"])
    field_size = st.text_input("Reference Field Size", value="10 x 10 cm")

with col3:
    ref_distance = st.number_input("Reference Distance (cm)", value=100.0)
    z_ref = st.number_input("Reference Depth z_ref (g/cm²)", value=10.0)

st.markdown("---")

# --- القسم الثاني: غرفة التأين والإلكتروميتر ---
st.header("2. Ionization Chamber and Electrometer")
q_col1, q_col2 = st.columns(2)

with q_col1:
    q0_type = st.radio(
        "Calibration quality $Q_0$:",
        options=["60Co", "photon beam"],
        index=0,
        horizontal=True,
    )
    if q0_type == "photon beam":
        tpr_20_10 = st.number_input(
            "If $Q_0$ is photon beam, $\\text{TPR}_{20,10}$ =",
            min_value=0.0,
            max_value=1.2,
            value=0.668,
            step=0.001,
            format="%.3f",
        )
    else:
        tpr_20_10 = None

with q_col2:
    cal_depth = st.number_input(
        "Calibration depth ($\\text{g/cm}^2$):",
        min_value=0.0,
        value=5.0,
        step=0.5,
        format="%.2f",
    )

col1, col2 = st.columns(2)

with col1:
    chamber_model = st.text_input("Chamber Model", value="NE 2571")
    chamber_Serial_No = st.text_input("Serial No", value="123farmer")
    ndw = st.number_input("Calibration Coefficient N_D,w,Qo (Gy/nC or Gy/rdg)", value=0.0485, format="%.4f")
    t_zero = st.number_input("Calibration Temperature To (°C)", value=20.0)
    p_zero = st.number_input("Calibration Pressure Po (kPa)", value=101.3)

with col2:
    electrometer_model = st.text_input("Electrometer Model", value="Standard Electrometer")
    k_elec = st.number_input("Electrometer Calibration Factor (k_elec)", value=1.000, format="%.4f")
    temp = st.number_input("User Temperature T (°C)", value=22.5)
    pressure = st.number_input("User Pressure P (kPa)", value=100.2)

st.markdown("---")

# --- القسم الثالث: قراءات الدوزيمتر ومعاملات التصحيح ---
st.header("3. Dosimeter Reading and Correction Factors")
col1, col2, col3 = st.columns(3)

with col1:
    m_1 = st.number_input("Uncorrected Reading M1 (nC or rdg)", value=15.420, format="%.4f")
    mu = st.number_input("Corresponding Monitor Units (MU)", value=200.0)
    k_tp = ((273.15 + temp) / (273.15 + t_zero)) * (p_zero / pressure) if pressure != 0 else 1.000
    st.info(f"Calculated k_TP: **{k_tp:.4f}**")

with col2:
    m_plus = st.number_input("Reading at +V1 (M+)", value=15.430, format="%.4f")
    m_minus = st.number_input("Reading at -V1 (M-)", value=15.410, format="%.4f")
    k_pol = (abs(m_plus) + abs(m_minus)) / (2.0 * abs(m_1)) if m_1 != 0 else 1.000
    st.info(f"Calculated k_pol: **{k_pol:.4f}**")

with col3:
    m_v1 = st.number_input("Reading at Normal Voltage V1 (M1)", value=15.420, format="%.4f")
    m_v2 = st.number_input("Reading at Reduced Voltage V2 (M2)", value=15.350, format="%.4f")
    v_ratio = st.number_input("Voltage Ratio (V1 / V2)", value=3.0)
    m_ratio = m_v1 / m_v2 if m_v2 != 0 else 1.0
    k_s = 1.0 + (m_ratio - 1.0) / (v_ratio - 1.0) if v_ratio != 1.0 else 1.000
    st.info(f"Estimated k_s: **{k_s:.4f}**")

k_vol = st.number_input("Volume Averaging Correction (k_vol)", value=1.000, format="%.4f")

m_q = m_1 * k_tp * k_elec * k_pol * k_s * k_vol
st.success(f"**Corrected Dosimeter Reading (M_Q):** `{m_q:.4f}` nC")

st.markdown("---")

# --- القسم الرابع: الجرعة الممتصة للماء عند العمق المرجعي z_ref ---
st.header("4. Absorbed Dose to Water at Reference Depth z_ref")
k_q = st.number_input("Beam Quality Correction Factor (k_Q,Qo)", value=0.992, format="%.4f")
dw_q_zref = m_q * ndw * k_q
st.metric(label="Absorbed Dose at z_ref [ D_w,Q(z_ref) ] (Gy)", value=f"{dw_q_zref:.4f} Gy")

st.markdown("---")

# --- القسم الخامس: الجرعة الممتصة للماء عند عمق أقصى جرعة z_max ---
st.header("5. Absorbed Dose to Water at z_max")

if setup_type == "SSD":
    pdd_zref = st.number_input("PDD at z_ref (%)", value=65.5, format="%.2f")
    dw_q_zmax = (100.0 * dw_q_zref) / pdd_zref if pdd_zref != 0 else 0.0
else:
    tmr_zref = st.number_input("TMR at z_ref", value=0.750, format="%.4f")
    dw_q_zmax = dw_q_zref / tmr_zref if tmr_zref != 0 else 0.0

dw_per_mu = dw_q_zmax / mu if mu != 0 else 0.0

st.markdown("### ^.^ النتيجة النهائية")
st.success(
    f"### Absorbed Dose at z_max [ D_w,Q(z_max) ] = **{dw_q_zmax:.4f} Gy** "
    f"(`{dw_per_mu * 100:.4f}` cGy/MU)"
)

summary_text = f"""TRS-398 Photon Beam Dosimetry Summary
======================================
Accelerator: {accelerator} ({nominal_mv} MV)
Beam Quality Q (TPR20,10): {beam_quality:.3f}
Setup Type: {setup_type}
Reference Field Size: {field_size}
Reference Distance: {ref_distance} cm
Reference Depth (z_ref): {z_ref} g/cm^2

Chamber Model: {chamber_model} (S/N: {chamber_Serial_No})
Electrometer: {electrometer_model} (k_elec: {k_elec:.4f})
N_D,w,Qo: {ndw:.4f} Gy/nC

Correction Factors:
- k_TP: {k_tp:.4f}
- k_pol: {k_pol:.4f}
- k_s: {k_s:.4f}
- k_vol: {k_vol:.4f}
- k_Q,Qo: {k_q:.4f}

Results:
- Uncorrected Reading (M1): {m_1:.4f} nC (MU = {mu})
- Corrected Reading (M_Q): {m_q:.4f} nC
- Absorbed Dose at z_ref [Dw,Q(z_ref)]: {dw_q_zref:.4f} Gy
- Absorbed Dose at z_max [Dw,Q(z_max)]: {dw_q_zmax:.4f} Gy ({dw_per_mu * 100:.4f} cGy/MU)
"""

if st.button("عرض ملخص الحسابات (Summary)"):
    st.balloons()
    st.write(f"""
- **المعجل:** {accelerator} ({nominal_mv} MV)
- **نوع الإعداد:** {setup_type}
- **القراءة المصححة (M_Q):** {m_q:.4f} nC
- **الجرعة عند العمق المرجعي (Dw,z_ref):** {dw_q_zref:.4f} Gy
- **الجرعة النهائية عند أقصى عمق (Dw,z_max):** {dw_q_zmax:.4f} Gy ({dw_per_mu * 100:.4f} cGy/MU)
""")

st.download_button(
    label="📥 تحميل الملخص كملف (TXT)",
    data=summary_text,
    file_name=f"TRS398_{accelerator}_{nominal_mv}MV.txt",
    mime="text/plain",
)
