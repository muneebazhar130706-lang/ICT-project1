import streamlit as st

# ─── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Mechanical Unit Converter | 25-ME-27",
    page_icon="⚙️",
    layout="wide",
)

# ─── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Share+Tech+Mono&family=Exo+2:wght@300;400;600&display=swap');

:root {
    --bg:       #0a0e1a;
    --surface:  #111827;
    --card:     #1a2235;
    --accent:   #00d4ff;
    --accent2:  #ff6b35;
    --text:     #e2e8f0;
    --muted:    #64748b;
    --success:  #10b981;
    --border:   rgba(0,212,255,0.18);
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Exo 2', sans-serif !important;
}

[data-testid="stSidebar"] { display: none; }

/* Header Banner */
.header-banner {
    background: linear-gradient(135deg, #0a0e1a 0%, #111827 40%, #1a2235 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 32px 40px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
    text-align: center;
}
.header-banner::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(0,212,255,0.12) 0%, transparent 70%);
    pointer-events: none;
}
.header-banner::after {
    content: '';
    position: absolute;
    bottom: -60px; left: -60px;
    width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(255,107,53,0.10) 0%, transparent 70%);
    pointer-events: none;
}
.header-title {
    font-family: 'Orbitron', monospace;
    font-size: 2rem;
    font-weight: 900;
    background: linear-gradient(90deg, var(--accent), #7dd3fc, var(--accent2));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 2px;
    margin-bottom: 6px;
}
.header-sub {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.85rem;
    color: var(--muted);
    letter-spacing: 3px;
    text-transform: uppercase;
}
.id-badge {
    display: inline-flex;
    gap: 24px;
    margin-top: 16px;
    background: rgba(0,212,255,0.06);
    border: 1px solid var(--border);
    border-radius: 50px;
    padding: 10px 28px;
}
.id-item { font-family: 'Share Tech Mono', monospace; font-size: 0.9rem; }
.id-label { color: var(--muted); font-size: 0.7rem; letter-spacing: 2px; text-transform: uppercase; display: block; }
.id-value { color: var(--accent); font-weight: 700; }

/* Section cards */
.section-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 28px 32px;
    margin-bottom: 20px;
}
.section-title {
    font-family: 'Orbitron', monospace;
    font-size: 1rem;
    font-weight: 700;
    color: var(--accent);
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 20px;
    border-bottom: 1px solid var(--border);
    padding-bottom: 10px;
}

/* Result box */
.result-box {
    background: linear-gradient(135deg, rgba(0,212,255,0.08), rgba(0,212,255,0.03));
    border: 1.5px solid var(--accent);
    border-radius: 12px;
    padding: 20px 28px;
    text-align: center;
    margin-top: 16px;
}
.result-value {
    font-family: 'Orbitron', monospace;
    font-size: 2.2rem;
    font-weight: 900;
    color: var(--accent);
}
.result-unit {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.9rem;
    color: var(--muted);
    margin-top: 4px;
}

/* Density result */
.density-result {
    background: linear-gradient(135deg, rgba(16,185,129,0.10), rgba(16,185,129,0.03));
    border: 1.5px solid var(--success);
    border-radius: 12px;
    padding: 20px 28px;
    text-align: center;
    margin-top: 16px;
}
.density-value {
    font-family: 'Orbitron', monospace;
    font-size: 2rem;
    font-weight: 900;
    color: var(--success);
}

/* Footer */
.footer {
    text-align: center;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.75rem;
    color: var(--muted);
    margin-top: 40px;
    padding: 16px;
    border-top: 1px solid var(--border);
    letter-spacing: 2px;
}

/* Streamlit widget overrides */
[data-testid="stSelectbox"] > div > div,
[data-testid="stNumberInput"] input {
    background: #0f1624 !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    font-family: 'Exo 2', sans-serif !important;
    border-radius: 8px !important;
}
[data-testid="stTab"] button {
    font-family: 'Exo 2', sans-serif !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    color: var(--muted) !important;
}
[data-testid="stTab"] button[aria-selected="true"] {
    color: var(--accent) !important;
    border-bottom: 2px solid var(--accent) !important;
}
label, .stTextInput label, .stNumberInput label {
    font-family: 'Exo 2', sans-serif !important;
    color: var(--muted) !important;
    font-size: 0.82rem !important;
    letter-spacing: 0.5px !important;
}
div[data-testid="stMarkdownContainer"] p {
    font-family: 'Exo 2', sans-serif !important;
}
</style>
""", unsafe_allow_html=True)


# ─── Header Banner ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-banner">
    <div class="header-title">⚙ Mechanical Unit Converter</div>
    <div class="header-sub">& Material Density Checker</div>
    <div class="id-badge">
        <div class="id-item">
            <span class="id-label">Student</span>
            <span class="id-value">Muneeb Azhar</span>
        </div>
        <div class="id-item">
            <span class="id-label">Roll No</span>
            <span class="id-value">25-ME-27</span>
        </div>
        <div class="id-item">
            <span class="id-label">Department</span>
            <span class="id-value">Mechanical Engineering</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# ─── Conversion Data ─────────────────────────────────────────────────────────────
CONVERSIONS = {
    "Length": {
        "units": ["Meter (m)", "Kilometer (km)", "Centimeter (cm)", "Millimeter (mm)",
                  "Mile (mi)", "Yard (yd)", "Foot (ft)", "Inch (in)"],
        "to_base": [1, 1000, 0.01, 0.001, 1609.344, 0.9144, 0.3048, 0.0254],
        "base_unit": "Meters",
    },
    "Mass": {
        "units": ["Kilogram (kg)", "Gram (g)", "Milligram (mg)", "Tonne (t)",
                  "Pound (lb)", "Ounce (oz)", "Slug"],
        "to_base": [1, 0.001, 1e-6, 1000, 0.453592, 0.0283495, 14.5939],
        "base_unit": "Kilograms",
    },
    "Force": {
        "units": ["Newton (N)", "Kilonewton (kN)", "Pound-force (lbf)",
                  "Dyne (dyn)", "Kilogram-force (kgf)"],
        "to_base": [1, 1000, 4.44822, 1e-5, 9.80665],
        "base_unit": "Newtons",
    },
    "Pressure": {
        "units": ["Pascal (Pa)", "Kilopascal (kPa)", "Megapascal (MPa)",
                  "Bar", "PSI (psi)", "Atmosphere (atm)", "mmHg"],
        "to_base": [1, 1000, 1e6, 1e5, 6894.76, 101325, 133.322],
        "base_unit": "Pascals",
    },
    "Energy": {
        "units": ["Joule (J)", "Kilojoule (kJ)", "Calorie (cal)",
                  "Kilocalorie (kcal)", "kWh", "BTU", "Foot-pound (ft·lbf)"],
        "to_base": [1, 1000, 4.184, 4184, 3.6e6, 1055.06, 1.35582],
        "base_unit": "Joules",
    },
    "Power": {
        "units": ["Watt (W)", "Kilowatt (kW)", "Megawatt (MW)",
                  "Horsepower (hp)", "BTU/hr"],
        "to_base": [1, 1000, 1e6, 745.7, 0.293071],
        "base_unit": "Watts",
    },
    "Temperature": {
        "units": ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)", "Rankine (°R)"],
        "to_base": None,   # handled separately
        "base_unit": "°C",
    },
    "Velocity": {
        "units": ["m/s", "km/h", "mph", "ft/s", "knot"],
        "to_base": [1, 1/3.6, 0.44704, 0.3048, 0.514444],
        "base_unit": "m/s",
    },
    "Torque": {
        "units": ["Newton-meter (N·m)", "Kilonewton-meter (kN·m)",
                  "Pound-foot (lbf·ft)", "Pound-inch (lbf·in)"],
        "to_base": [1, 1000, 1.35582, 0.112985],
        "base_unit": "N·m",
    },
    "Stress / Young's Modulus": {
        "units": ["Pascal (Pa)", "Kilopascal (kPa)", "Megapascal (MPa)",
                  "Gigapascal (GPa)", "PSI", "ksi"],
        "to_base": [1, 1e3, 1e6, 1e9, 6894.76, 6.895e6],
        "base_unit": "Pascals",
    },
}

# Material density database (kg/m³)
MATERIALS = {
    "── Metals ──": None,
    "Aluminum (pure)":          2700,
    "Aluminum alloy (6061)":    2700,
    "Copper":                   8960,
    "Brass (70/30)":            8520,
    "Steel (carbon, mild)":     7850,
    "Steel (stainless 304)":    8000,
    "Steel (stainless 316)":    8027,
    "Cast iron (gray)":         7200,
    "Titanium (Grade 2)":       4510,
    "Titanium alloy (Ti-6Al-4V)": 4430,
    "Nickel":                   8908,
    "Zinc":                     7133,
    "Lead":                    11340,
    "Gold":                    19320,
    "Silver":                  10490,
    "Tungsten":                19300,
    "Magnesium":                1738,
    "── Polymers ──": None,
    "Polyethylene (HDPE)":       955,
    "Polyethylene (LDPE)":       925,
    "Polypropylene (PP)":        905,
    "PVC (rigid)":              1380,
    "Nylon 6/6":                1140,
    "ABS":                      1050,
    "Polycarbonate (PC)":       1200,
    "PTFE (Teflon)":            2200,
    "Epoxy (cured)":            1250,
    "Polyurethane (rigid)":     1200,
    "── Ceramics & Glass ──": None,
    "Alumina (Al₂O₃)":         3960,
    "Silicon carbide (SiC)":   3210,
    "Silicon nitride (Si₃N₄)": 3200,
    "Borosilicate glass":       2230,
    "Soda-lime glass":          2500,
    "Concrete (normal)":        2300,
    "── Composites & Other ──": None,
    "Carbon fiber composite (CFRP)": 1600,
    "Glass fiber composite (GFRP)":  2000,
    "Wood (oak, dry)":           750,
    "Wood (pine, dry)":          530,
    "Rubber (natural)":          920,
    "Water (20°C)":             1000,
    "Air (20°C, 1 atm)":       1.204,
}


def convert_temperature(value, from_unit, to_unit):
    # Convert to Celsius first
    if from_unit == "Celsius (°C)":      celsius = value
    elif from_unit == "Fahrenheit (°F)": celsius = (value - 32) * 5/9
    elif from_unit == "Kelvin (K)":      celsius = value - 273.15
    elif from_unit == "Rankine (°R)":    celsius = (value - 491.67) * 5/9
    else:                                celsius = value

    if to_unit == "Celsius (°C)":      return celsius
    elif to_unit == "Fahrenheit (°F)": return celsius * 9/5 + 32
    elif to_unit == "Kelvin (K)":      return celsius + 273.15
    elif to_unit == "Rankine (°R)":    return (celsius + 273.15) * 9/5
    return celsius


def convert_units(value, category, from_unit, to_unit):
    data = CONVERSIONS[category]
    if category == "Temperature":
        return convert_temperature(value, from_unit, to_unit)
    units = data["units"]
    factors = data["to_base"]
    fi = units.index(from_unit)
    ti = units.index(to_unit)
    base_value = value * factors[fi]
    return base_value / factors[ti]


# ─── Main Tabs ───────────────────────────────────────────────────────────────────
tab1, tab2 = st.tabs(["⚙️  Unit Converter", "🔬  Material Density Checker"])


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 1 — UNIT CONVERTER
# ═══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">⚙ Unit Conversion Engine</div>', unsafe_allow_html=True)

    col_cat, _ = st.columns([1, 1])
    with col_cat:
        category = st.selectbox("Select Category", list(CONVERSIONS.keys()), key="cat")

    data = CONVERSIONS[category]
    units_list = data["units"]

    col_a, col_arrow, col_b = st.columns([5, 1, 5])
    with col_a:
        from_unit = st.selectbox("From", units_list, key="from_u")
        input_val = st.number_input("Enter Value", value=1.0, format="%g", key="in_val")
    with col_arrow:
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        st.markdown("<h2 style='text-align:center;color:#00d4ff;margin-top:12px'>→</h2>", unsafe_allow_html=True)
    with col_b:
        default_idx = 1 if len(units_list) > 1 else 0
        to_unit = st.selectbox("To", units_list, index=default_idx, key="to_u")

    result = convert_units(input_val, category, from_unit, to_unit)

    from_label = from_unit.split("(")[0].strip()
    to_label   = to_unit.split("(")[0].strip()

    st.markdown(f"""
    <div class="result-box">
        <div style="font-family:'Share Tech Mono',monospace;font-size:0.8rem;color:#64748b;
                    letter-spacing:2px;text-transform:uppercase;margin-bottom:8px">Result</div>
        <div class="result-value">{result:,.6g}</div>
        <div class="result-unit">{input_val:g} {from_label} = {result:,.6g} {to_label}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Quick reference table
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📋 Conversion Reference Table</div>', unsafe_allow_html=True)
    if len(units_list) > 1:
        import pandas as pd
        rows = []
        for u in units_list:
            if u != from_unit:
                val = convert_units(input_val, category, from_unit, u)
                rows.append({"Unit": u, "Value": f"{val:,.6g}"})
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# TAB 2 — MATERIAL DENSITY CHECKER
# ═══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🔬 Material Density Database</div>', unsafe_allow_html=True)

    # Filter out section headers for selectbox
    material_options = [k for k, v in MATERIALS.items() if v is not None]
    selected = st.selectbox("Select Material", material_options, key="mat")
    density_kgm3 = MATERIALS[selected]

    # Derived units
    density_gcm3  = density_kgm3 / 1000
    density_lbft3 = density_kgm3 * 0.0624279
    density_lbin3 = density_kgm3 * 0.0000361273

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="density-result">
            <div style="font-family:'Share Tech Mono',monospace;font-size:0.7rem;
                        color:#64748b;letter-spacing:2px;margin-bottom:6px">SI UNIT</div>
            <div class="density-value">{density_kgm3:,}</div>
            <div style="font-family:'Share Tech Mono',monospace;font-size:0.8rem;
                        color:#64748b;margin-top:4px">kg/m³</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="density-result">
            <div style="font-family:'Share Tech Mono',monospace;font-size:0.7rem;
                        color:#64748b;letter-spacing:2px;margin-bottom:6px">CGS</div>
            <div class="density-value">{density_gcm3:.4g}</div>
            <div style="font-family:'Share Tech Mono',monospace;font-size:0.8rem;
                        color:#64748b;margin-top:4px">g/cm³</div>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="density-result">
            <div style="font-family:'Share Tech Mono',monospace;font-size:0.7rem;
                        color:#64748b;letter-spacing:2px;margin-bottom:6px">IMPERIAL</div>
            <div class="density-value">{density_lbft3:.4g}</div>
            <div style="font-family:'Share Tech Mono',monospace;font-size:0.8rem;
                        color:#64748b;margin-top:4px">lb/ft³</div>
        </div>""", unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="density-result">
            <div style="font-family:'Share Tech Mono',monospace;font-size:0.7rem;
                        color:#64748b;letter-spacing:2px;margin-bottom:6px">IN³</div>
            <div class="density-value">{density_lbin3:.5g}</div>
            <div style="font-family:'Share Tech Mono',monospace;font-size:0.8rem;
                        color:#64748b;margin-top:4px">lb/in³</div>
        </div>""", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Mass calculator
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">⚖ Mass Calculator (ρ × V)</div>', unsafe_allow_html=True)

    col_v, col_u = st.columns([3, 2])
    with col_v:
        volume = st.number_input("Enter Volume", min_value=0.0, value=0.001, format="%g", key="vol")
    with col_u:
        vol_unit = st.selectbox("Volume Unit", ["m³", "cm³", "mm³", "Liters", "ft³", "in³"], key="vunit")

    vol_to_m3 = {"m³": 1, "cm³": 1e-6, "mm³": 1e-9, "Liters": 0.001, "ft³": 0.0283168, "in³": 0.0000163871}
    volume_m3 = volume * vol_to_m3[vol_unit]
    mass_kg   = density_kgm3 * volume_m3
    mass_g    = mass_kg * 1000
    mass_lb   = mass_kg * 2.20462

    st.markdown(f"""
    <div class="result-box">
        <div style="font-family:'Share Tech Mono',monospace;font-size:0.75rem;
                    color:#64748b;letter-spacing:2px;text-transform:uppercase;margin-bottom:8px">
            Mass of {selected} — Volume: {volume:g} {vol_unit}
        </div>
        <div class="result-value">{mass_kg:,.4g} kg</div>
        <div class="result-unit" style="margin-top:6px">
            = {mass_g:,.4g} g &nbsp;|&nbsp; {mass_lb:,.4g} lb
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Full density table
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📊 Full Material Reference Table</div>', unsafe_allow_html=True)
    import pandas as pd
    table_data = [
        {"Material": k, "kg/m³": f"{v:,}", "g/cm³": f"{v/1000:.4g}", "lb/ft³": f"{v*0.0624279:.4g}"}
        for k, v in MATERIALS.items() if v is not None
    ]
    st.dataframe(pd.DataFrame(table_data), use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ─── Footer ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    ⚙ Mechanical Unit Converter &amp; Material Density Checker &nbsp;|&nbsp;
    Muneeb Azhar &nbsp;|&nbsp; Roll No: 25-ME-27 &nbsp;|&nbsp; Mechanical Engineering
</div>
""", unsafe_allow_html=True)
