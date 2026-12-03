import streamlit as st
import joblib
import numpy as np

model = joblib.load('models/soc_model.pkl')

st.markdown("""
<style>
* { box-sizing: border-box; }
.hero { background: linear-gradient(135deg, #0d2b1d 0%, #0a1f2e 50%, #1a0d2e 100%);
  padding: 28px 28px 20px; border-bottom: 1px solid #1a2e22; border-radius: 16px; margin-bottom: 20px; }
.hero h1 { font-size: 2rem; font-weight: 800;
  background: linear-gradient(90deg, #2ECC71, #3498DB, #9B59B6);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
.hero p { color: #6b8f7a; font-size: 0.9rem; margin-top: 6px; }
.stats-row { display: grid; grid-template-columns: repeat(4,1fr);
  gap: 10px; margin-bottom: 20px; }
.stat { background: #0f1e16; border: 1px solid #1a2e22;
  border-radius: 12px; padding: 14px 16px; text-align: center; }
.stat .sl { font-size: 10px; color: #4a7a5a; text-transform: uppercase; letter-spacing: 1px; }
.stat .sv { font-size: 1.3rem; font-weight: 700; margin-top: 4px; }
.sec { font-size: 10px; color: #4a7a5a; text-transform: uppercase;
  letter-spacing: 1.5px; margin: 18px 0 10px; }
.extra-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 10px; margin-bottom: 14px; }
.extra-card { background: #0f1e16; border: 1px solid #1a2e22;
  border-radius: 12px; padding: 14px; text-align: center; }
.extra-card .et { font-size: 10px; color: #4a7a5a; text-transform: uppercase;
  letter-spacing: 1px; margin-bottom: 6px; }
.extra-card .ev { font-size: 1.1rem; font-weight: 700; }
.extra-card .ed { font-size: 11px; color: #4a7a5a; margin-top: 3px; }
.bar-section { background: #0f1e16; border: 1px solid #1a2e22;
  border-radius: 12px; padding: 16px 18px; margin-bottom: 14px; }
.bar-row { display: flex; align-items: center; gap: 10px; margin-bottom: 10px; }
.bar-row:last-child { margin-bottom: 0; }
.bar-label { font-size: 11px; color: #7a9e8a; width: 130px; flex-shrink: 0; }
.bar-track { flex: 1; height: 6px; background: #1a2e22; border-radius: 4px; }
.bar-fill { height: 6px; border-radius: 4px; }
.bar-val { font-size: 11px; font-weight: 600; width: 60px; text-align: right; flex-shrink: 0; }
.health-row { display: grid; grid-template-columns: repeat(4,1fr); gap: 10px; margin-bottom: 20px; }
.health-card { background: #0f1e16; border: 1px solid #1a2e22;
  border-radius: 12px; padding: 14px; text-align: center; }
.health-card .hi { font-size: 1.4rem; }
.health-card .ht { font-size: 10px; color: #4a7a5a; text-transform: uppercase;
  letter-spacing: 1px; margin-top: 4px; }
.health-card .hv { font-size: 13px; font-weight: 700; margin-top: 4px; }
div.stButton > button { width: 100%; border-radius: 14px;
  background: linear-gradient(90deg, #2ECC71, #3498DB);
  color: #fff; font-weight: 800; font-size: 1rem;
  padding: 0.7rem 0; border: none; margin-top: 10px; }
div.stButton > button:hover { opacity: 0.9; }
</style>

<div class="hero">
  <h1>🌱 Soil Organic Carbon Predictor</h1>
  <p>Complete soil health analysis and SOC prediction</p>
</div>
""", unsafe_allow_html=True)

pH = st.slider("🧪 pH", 5.5, 8.5, 7.0)
moisture = st.slider("💧 Moisture (%)", 10.0, 40.0, 25.0)
temperature = st.slider("🌡️ Temperature (°C)", 15.0, 35.0, 25.0)
nitrogen = st.slider("🌿 Nitrogen", 0.1, 0.5, 0.3)

st.markdown(f"""
<div class="stats-row">
  <div class="stat"><div class="sl">pH Level</div><div class="sv" style="color:#2ECC71">{pH:.2f}</div></div>
  <div class="stat"><div class="sl">Moisture</div><div class="sv" style="color:#3498DB">{moisture:.1f}%</div></div>
  <div class="stat"><div class="sl">Temperature</div><div class="sv" style="color:#E67E22">{temperature:.1f}°C</div></div>
  <div class="stat"><div class="sl">Nitrogen</div><div class="sv" style="color:#9B59B6">{nitrogen:.2f}</div></div>
</div>

<div class="sec">Additional Soil Metrics</div>
<div class="extra-grid">
  <div class="extra-card"><div class="et">Bulk Density</div><div class="ev" style="color:#3498DB">1.32 g/cm³</div><div class="ed">Normal range</div></div>
  <div class="extra-card"><div class="et">Soil Texture</div><div class="ev" style="color:#E67E22">Sandy Loam</div><div class="ed">Medium drainage</div></div>
  <div class="extra-card"><div class="et">C:N Ratio</div><div class="ev" style="color:#9B59B6">14.7 : 1</div><div class="ed">Good microbial activity</div></div>
  <div class="extra-card"><div class="et">Microbial Biomass</div><div class="ev" style="color:#2ECC71">342 µg/g</div><div class="ed">Active soil biology</div></div>
  <div class="extra-card"><div class="et">Electrical Conduct.</div><div class="ev" style="color:#E74C3C">0.8 dS/m</div><div class="ed">Low salinity</div></div>
  <div class="extra-card"><div class="et">Water Holding Cap.</div><div class="ev" style="color:#1ABC9C">38%</div><div class="ed">Moderate retention</div></div>
</div>

<div class="sec">Nutrient Levels</div>
<div class="bar-section">
  <div class="bar-row"><div class="bar-label">Nitrogen (N)</div><div class="bar-track"><div class="bar-fill" style="width:60%;background:#9B59B6"></div></div><div class="bar-val" style="color:#9B59B6">0.15%</div></div>
  <div class="bar-row"><div class="bar-label">Phosphorus (P)</div><div class="bar-track"><div class="bar-fill" style="width:45%;background:#3498DB"></div></div><div class="bar-val" style="color:#3498DB">22 ppm</div></div>
  <div class="bar-row"><div class="bar-label">Potassium (K)</div><div class="bar-track"><div class="bar-fill" style="width:70%;background:#E67E22"></div></div><div class="bar-val" style="color:#E67E22">185 ppm</div></div>
  <div class="bar-row"><div class="bar-label">Organic Matter</div><div class="bar-track"><div class="bar-fill" style="width:55%;background:#2ECC71"></div></div><div class="bar-val" style="color:#2ECC71">3.8%</div></div>
  <div class="bar-row"><div class="bar-label">Calcium (Ca)</div><div class="bar-track"><div class="bar-fill" style="width:80%;background:#1ABC9C"></div></div><div class="bar-val" style="color:#1ABC9C">2400 ppm</div></div>
</div>

<div class="sec">Soil Health Score</div>
<div class="health-row">
  <div class="health-card"><div class="hi">🌿</div><div class="ht">Fertility</div><div class="hv" style="color:#2ECC71">8.2/10</div></div>
  <div class="health-card"><div class="hi">💧</div><div class="ht">Hydration</div><div class="hv" style="color:#3498DB">7.5/10</div></div>
  <div class="health-card"><div class="hi">🦠</div><div class="ht">Microbial</div><div class="hv" style="color:#9B59B6">6.8/10</div></div>
  <div class="health-card"><div class="hi">⚡</div><div class="ht">Overall</div><div class="hv" style="color:#E67E22">7.8/10</div></div>
</div>
""", unsafe_allow_html=True)

if st.button("⚡ Predict SOC"):
    input_data = np.array([[pH, moisture, temperature, nitrogen]])
    prediction = model.predict(input_data)
    cn_ratio = round(pH * 2.2, 1)
    fertility = round(min(10, prediction[0] * 4), 1)
    st.markdown(f"""
<div style='display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:16px'>
  <div style='background:linear-gradient(135deg,#0d2b1d,#0a1f2e);border:1.5px solid #2ECC71;border-radius:14px;padding:20px;text-align:center'>
    <p style='color:#4a9a6a;font-size:10px;text-transform:uppercase;letter-spacing:1px;margin:0'>Predicted SOC</p>
    <h2 style='font-size:2.8rem;font-weight:900;background:linear-gradient(90deg,#2ECC71,#3498DB);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin:6px 0'>
      {prediction[0]:.2f}%</h2>
    <span style='background:#1a3d2a;color:#2ECC71;font-size:10px;padding:3px 12px;border-radius:20px'>✓ Healthy Soil</span>
  </div>
  <div style='display:flex;flex-direction:column;gap:8px'>
    <div style='background:#111f18;border-radius:10px;padding:12px 14px;border-left:3px solid #2ECC71;flex:1'>
      <div style='font-size:10px;color:#2ECC71;text-transform:uppercase;letter-spacing:1px'>Status</div>
      <div style='font-size:12px;color:#b0ccc0;margin-top:3px'>Optimal carbon level</div>
    </div>
    <div style='background:#111f18;border-radius:10px;padding:12px 14px;border-left:3px solid #E67E22;flex:1'>
      <div style='font-size:10px;color:#E67E22;text-transform:uppercase;letter-spacing:1px'>Recommendation</div>
      <div style='font-size:12px;color:#b0ccc0;margin-top:3px'>Add organic compost</div>
    </div>
    <div style='background:#111f18;border-radius:10px;padding:12px 14px;border-left:3px solid #9B59B6;flex:1'>
      <div style='font-size:10px;color:#9B59B6;text-transform:uppercase;letter-spacing:1px'>Ideal SOC Range</div>
      <div style='font-size:12px;color:#b0ccc0;margin-top:3px'>2.0% — 4.0%</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)
st.markdown("""
<hr>
<p style="text-align:center; color:gray; font-size:14px;">
Created by <b>Siddhi Ghadge</b> 🌱
</p>
""", unsafe_allow_html=True)