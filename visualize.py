from pyvis.network import Network
import streamlit as st

def get_node_color(state):
    colors = {
        "healthy":    "#4af0c4",
        "infected":   "#ff4757",
        "quarantine": "#ffa502",
        "recovered":  "#70a1ff",
    }
    return colors.get(state, "#4af0c4")

def draw_network(G):
    net = Network(
        height="500px",
        width="100%",
        bgcolor="#0d1221",
        font_color="white"
    )

    # Fixed positions — Cisco style layout
    positions = {
        "Cloud_Internet": {"x": 0,    "y": -400},
        "Firewall":       {"x": 0,    "y": -250},
        "Web_Server":     {"x": 300,  "y": -250},
        "Core_Router":    {"x": 0,    "y": -100},
        "Core_Switch":    {"x": 0,    "y": 50},
        "PC_1":           {"x": -300, "y": 200},
        "PC_2":           {"x": -150, "y": 200},
        "PC_3":           {"x": 0,    "y": 200},
        "DB_Server":      {"x": 150,  "y": 200},
        "File_Server":    {"x": 300,  "y": 200},
        "Backup_Server":  {"x": 400,  "y": 50},
        "Honeypot":       {"x": 400,  "y": 200},
    }

    for node, data in G.nodes(data=True):
        is_honeypot = data.get("type") == "honeypot"
        color = "#ff9f43" if is_honeypot else get_node_color(data["state"])
        label = f"{node}\n{data['ip']}\n{data['vlan']}"
        pos = positions.get(node, {"x": 0, "y": 0})

        tooltip = f"IP: {data['ip']}\nVLAN: {data['vlan']}\nState: {data['state']}"
        if is_honeypot:
            tooltip += "\n⚠️ HONEYPOT — Decoy Trap Node"

        net.add_node(
            node,
            label=label,
            color=color,
            size=35 if is_honeypot else 25,
            x=pos["x"],
            y=pos["y"],
            physics=False,
            shape="diamond" if is_honeypot else "dot",
            title=tooltip
        )

    for edge in G.edges():
        net.add_edge(edge[0], edge[1], color="#2a3a5a")

    path = "network_graph.html"
    net.save_graph(path)

    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    st.components.v1.html(html, height=520)
