import streamlit as st
from network import create_network
from attack import scenario_trap, scenario_bypass, spread_attack, detect_attack, isolate_infected, recover_network
from visualize import draw_network

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Ransomware Recovery Network",
    page_icon="🛡️",
    layout="wide"
)

# --- CUSTOM CSS ---
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0a0f1e 0%, #0d1528 50%, #0a0f1e 100%);
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1528 0%, #0a1020 100%);
        border-right: 1px solid #1a3a6a;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #4a9eff !important;
        letter-spacing: 2px;
    }
    .stButton > button {
        background: linear-gradient(135deg, #0d2550 0%, #0a1a3a 100%) !important;
        color: #4a9eff !important;
        border: 1px solid #1a4a8a !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
        letter-spacing: 1px !important;
        transition: all 0.2s !important;
        width: 100% !important;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #1a3a6a 0%, #0d2550 100%) !important;
        border-color: #4a9eff !important;
        box-shadow: 0 0 10px #4a9eff44 !important;
    }
    .stButton > button:disabled {
        opacity: 0.3 !important;
        cursor: not-allowed !important;
    }
    [data-testid="stMetric"] {
        background: #0d1a2e;
        border: 1px solid #1a3a6a;
        border-radius: 8px;
        padding: 12px !important;
    }
    [data-testid="stMetricLabel"] {
        color: #4a9eff !important;
        font-size: 12px !important;
        letter-spacing: 1px !important;
    }
    [data-testid="stMetricValue"] {
        color: white !important;
        font-size: 28px !important;
        font-weight: 800 !important;
    }
    hr { border-color: #1a3a6a !important; }
    .stMarkdown p { color: #a0b4cc !important; }
    .stSelectbox > div > div {
        background: #0d1a2e !important;
        border: 1px solid #1a3a6a !important;
        color: #4a9eff !important;
        border-radius: 6px !important;
    }
    .stText {
        color: #a0b4cc !important;
        font-family: monospace !important;
        font-size: 12px !important;
    }
    h1, h2, h3 { color: #4a9eff !important; }
    img {
        border: 1px solid #1a3a6a !important;
        border-radius: 8px !important;
    }
</style>
""", unsafe_allow_html=True)

# --- SESSION STATE ---
if "G" not in st.session_state:
    st.session_state.G = create_network()
if "log" not in st.session_state:
    st.session_state.log = []
if "phase" not in st.session_state:
    st.session_state.phase = "normal"
    # phases: normal | trapped | bypassed | spreading | isolated | recovered

# --- HEADER ---
st.markdown("""
<div style="
    background: linear-gradient(135deg, #0d1a2e 0%, #0a1528 100%);
    border: 1px solid #1a3a6a;
    border-radius: 12px;
    padding: 20px 30px;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 16px;
">
    <div style="font-size: 40px">🛡️</div>
    <div>
        <div style="font-size: 26px; font-weight: 800; color: #4a9eff; letter-spacing: 2px">
            SECURE RANSOMWARE RECOVERY NETWORK
        </div>
        <div style="font-size: 12px; color: #4a7aaa; letter-spacing: 2px; margin-top: 4px">
            CISCO NETWORK TOPOLOGY + PYTHON SIMULATION
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- STATS ---
def show_stats(G):
    healthy    = len([n for n, d in G.nodes(data=True) if d["state"] == "healthy"])
    infected   = len([n for n, d in G.nodes(data=True) if d["state"] == "infected"])
    quarantine = len([n for n, d in G.nodes(data=True) if d["state"] == "quarantine"])
    recovered  = len([n for n, d in G.nodes(data=True) if d["state"] == "recovered"])
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("🟢 Healthy",    healthy)
    col2.metric("🔴 Infected",   infected)
    col3.metric("🟡 Quarantine", quarantine)
    col4.metric("🔵 Recovered",  recovered)

# --- SIDEBAR ---
st.sidebar.markdown("""
<div style="
    text-align: center;
    padding: 10px 0 20px 0;
    border-bottom: 1px solid #1a3a6a;
    margin-bottom: 20px;
">
    <div style="font-size: 30px">⚙️</div>
    <div style="font-size: 14px; font-weight: 800; color: #4a9eff; letter-spacing: 3px">CONTROLS</div>
</div>
""", unsafe_allow_html=True)

vector = st.sidebar.selectbox("🎯 Attack Entry Point", ["Web_Server", "PC_1", "PC_2", "DB_Server"])

phase = st.session_state.phase

# --- SCENARIO 1 BUTTON ---
st.sidebar.markdown("""
<div style="font-size: 11px; color: #4a6a8a; letter-spacing: 2px; margin: 14px 0 6px 0">
    SCENARIO 1 — HONEYPOT TRAPS
</div>""", unsafe_allow_html=True)
trap_btn = st.sidebar.button(
    "🍯 Simulate Trap",
    use_container_width=True,
    disabled=(phase != "normal")
)

# --- SCENARIO 2 BUTTONS ---
st.sidebar.markdown("""
<div style="font-size: 11px; color: #4a6a8a; letter-spacing: 2px; margin: 14px 0 6px 0">
    SCENARIO 2 — HONEYPOT BYPASSED
</div>""", unsafe_allow_html=True)
bypass_btn  = st.sidebar.button(
    "💀 Simulate Bypass",
    use_container_width=True,
    disabled=(phase != "normal")
)
spread_btn  = st.sidebar.button(
    "➡️ Spread Attack",
    use_container_width=True,
    disabled=(phase != "bypassed")
)
isolate_btn = st.sidebar.button(
    "🔒 Isolate Nodes",
    use_container_width=True,
    disabled=(phase not in ["bypassed", "spreading"])
)
recover_btn = st.sidebar.button(
    "💾 Start Recovery",
    use_container_width=True,
    disabled=(phase != "isolated")
)

st.sidebar.markdown("<div style='margin-top:10px'></div>", unsafe_allow_html=True)
reset_btn = st.sidebar.button("↺  Reset Network", use_container_width=True)

# --- LEGEND ---
st.sidebar.markdown("""
<div style="
    margin-top: 24px;
    padding-top: 16px;
    border-top: 1px solid #1a3a6a;
">
    <div style="font-size: 11px; color: #4a6a8a; letter-spacing: 2px; margin-bottom: 10px">LEGEND</div>
    <div style="font-size: 12px; color: #a0b4cc; line-height: 2.2">
        🟢 &nbsp; Healthy Node<br>
        🔴 &nbsp; Infected Node<br>
        🟡 &nbsp; Quarantined Node<br>
        🔵 &nbsp; Recovered Node<br>
        🟠 &nbsp; Honeypot (Trap)
    </div>
</div>
""", unsafe_allow_html=True)

# --- CISCO IMAGE ---
st.markdown("### 📡 Cisco Network Topology")
try:
    st.image("ciscoransome.PNG", caption="Cisco Packet Tracer — Real Network Design", use_container_width=True)
except:
    st.info("Cisco topology image not found")

st.divider()

# --- SCENARIO STATUS BANNER ---
st.markdown("### 🍯 Honeypot & Attack Status")

if phase == "normal":
    st.info("🟠 Honeypot ACTIVE — Choose a scenario from the sidebar to begin.")

elif phase == "trapped":
    st.success("✅ SCENARIO 1: Attacker successfully TRAPPED by Honeypot!")
    st.markdown("""
    <div style="
        background: #0d1a0d;
        border: 1px solid #4af0c4;
        border-radius: 8px;
        padding: 14px 18px;
        font-size: 13px;
        color: #4af0c4;
        line-height: 2.2;
        margin-top: 8px;
    ">
        🍯 &nbsp;<b>Honeypot (192.168.50.1)</b> detected the attacker on first contact!<br>
        🔥 &nbsp;<b>Firewall + ACL</b> hid all real servers — Web, DB, File Server unreachable!<br>
        📝 &nbsp;Attacker behavior logged for forensic analysis.<br>
        🔒 &nbsp;<b>Network is FULLY SAFE.</b> No real node was compromised.
    </div>
    """, unsafe_allow_html=True)

elif phase == "bypassed":
    st.error("⚠️ SCENARIO 2: Honeypot BYPASSED — Attacker is in the network!")
    st.markdown("""
    <div style="
        background: #1a0d00;
        border: 1px solid #ff6b6b;
        border-radius: 8px;
        padding: 14px 18px;
        font-size: 13px;
        color: #ff9f43;
        line-height: 2.2;
        margin-top: 8px;
    ">
        ⚠️ &nbsp;Attacker identified Honeypot as a trap — skipped it!<br>
        💥 &nbsp;<b>Firewall ACL breached</b> — real servers are exposed!<br>
        🦠 &nbsp;Web Server has been compromised.<br>
        ➡️ &nbsp;Click <b>Spread Attack</b> to simulate ransomware propagation.
    </div>
    """, unsafe_allow_html=True)

elif phase == "spreading":
    st.error("🔴 Ransomware is spreading across the network!")
    st.markdown("""
    <div style="
        background: #1a0505;
        border: 1px solid #ff4757;
        border-radius: 8px;
        padding: 14px 18px;
        font-size: 13px;
        color: #ff6b81;
        line-height: 2.2;
        margin-top: 8px;
    ">
        🦠 &nbsp;Ransomware has spread to multiple nodes!<br>
        🔒 &nbsp;Click <b>Isolate Nodes</b> to quarantine infected machines.
    </div>
    """, unsafe_allow_html=True)

elif phase == "isolated":
    st.warning("🟡 Infected nodes isolated — Ready for recovery.")
    st.markdown("""
    <div style="
        background: #1a1200;
        border: 1px solid #ffa502;
        border-radius: 8px;
        padding: 14px 18px;
        font-size: 13px;
        color: #ffa502;
        line-height: 2.2;
        margin-top: 8px;
    ">
        🔒 &nbsp;All infected nodes quarantined successfully!<br>
        💾 &nbsp;Click <b>Start Recovery</b> to restore from Backup Server.
    </div>
    """, unsafe_allow_html=True)

elif phase == "recovered":
    st.success("✅ SCENARIO 2 COMPLETE: Network fully recovered!")
    st.markdown("""
    <div style="
        background: #0d1a0d;
        border: 1px solid #4af0c4;
        border-radius: 8px;
        padding: 14px 18px;
        font-size: 13px;
        color: #4af0c4;
        line-height: 2.2;
        margin-top: 8px;
    ">
        ✅ &nbsp;All nodes restored from Backup Server (192.168.40.1)!<br>
        🛡️ &nbsp;Network is back to normal. Click <b>Reset</b> to run again.
    </div>
    """, unsafe_allow_html=True)

st.divider()

# --- NETWORK GRAPH ---
st.markdown("### 🕸️ Live Network Simulation")
show_stats(st.session_state.G)
st.markdown("<div style='margin-top:16px'></div>", unsafe_allow_html=True)
draw_network(st.session_state.G)

# --- BUTTON LOGIC ---

# SCENARIO 1 — Honeypot Traps
if trap_btn:
    G, logs = scenario_trap(st.session_state.G)
    st.session_state.G = G
    st.session_state.log.extend(logs)
    st.session_state.phase = "trapped"
    st.rerun()

# SCENARIO 2 — Bypass starts
if bypass_btn:
    G, logs = scenario_bypass(st.session_state.G, vector)
    st.session_state.G = G
    st.session_state.log.extend(logs)
    st.session_state.phase = "bypassed"
    st.rerun()

# Spread
if spread_btn:
    G, logs = spread_attack(st.session_state.G)
    detected, alert = detect_attack(st.session_state.G)
    st.session_state.G = G
    st.session_state.log.extend(logs)
    if detected:
        st.session_state.log.append(alert)
    st.session_state.phase = "spreading"
    st.rerun()

# Isolate
if isolate_btn:
    G, logs = isolate_infected(st.session_state.G)
    st.session_state.G = G
    st.session_state.log.extend(logs)
    st.session_state.phase = "isolated"
    st.rerun()

# Recover
if recover_btn:
    G, logs = recover_network(st.session_state.G)
    st.session_state.G = G
    st.session_state.log.extend(logs)
    st.session_state.phase = "recovered"
    st.rerun()

# Reset
if reset_btn:
    st.session_state.G = create_network()
    st.session_state.log = []
    st.session_state.phase = "normal"
    st.rerun()

# --- EVENT LOG ---
st.divider()
st.markdown("### 📋 Event Log")
if st.session_state.log:
    for entry in reversed(st.session_state.log):
        st.text(entry)
else:
    st.info("No events yet — Choose a scenario to start!")
