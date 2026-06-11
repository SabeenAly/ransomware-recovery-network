import random


def start_attack(G, entry_node=None):
    """Initial attack — entry node infect karo"""
    if entry_node is None:
        entry_node = "Web_Server"
    G.nodes[entry_node]["state"] = "infected"
    log = [f"🦠 ATTACK STARTED: {entry_node} ({G.nodes[entry_node]['ip']}) targeted by attacker!"]
    return G, log


def scenario_trap(G):
    """
    SCENARIO 1 — Attacker Trapped:
    Honeypot attacker ko detect kare.
    Firewall + ACL real servers hide kar de.
    Network SAFE.
    """
    log = []

    # Honeypot detect karta hai
    G.nodes["Honeypot"]["state"] = "quarantine"
    log.append("🍯 HONEYPOT DETECTED: Attacker hit the decoy node!")
    log.append(f"📍 Trap IP: {G.nodes['Honeypot']['ip']} (VLAN50_Trap) — Attacker is inside the trap!")
    log.append("📝 FORENSIC LOG: Attacker behavior recorded and analyzed.")

    # Firewall + ACL real servers hide kar deta hai
    log.append("🔥 FIREWALL ACTIVATED: ACL rules applied — real servers hidden!")
    log.append("🛡️  ACL RULE: Deny all traffic to VLAN10_DMZ, VLAN30_Server, VLAN40_Backup")
    log.append(f"🔒 Web_Server  ({G.nodes['Web_Server']['ip']})  — HIDDEN behind Firewall")
    log.append(f"🔒 DB_Server   ({G.nodes['DB_Server']['ip']})   — HIDDEN behind Firewall")
    log.append(f"🔒 File_Server ({G.nodes['File_Server']['ip']}) — HIDDEN behind Firewall")
    log.append("✅ NETWORK SAFE: Attacker is trapped. No real server was touched!")

    return G, log


def scenario_bypass(G, entry_node="Web_Server"):
    """
    SCENARIO 2 — Attacker Bypasses Honeypot:
    Attacker honeypot ko samajh jaata hai.
    Firewall pass karta hai.
    Web server ko attack karta hai.
    Phir spread hota hai.
    """
    log = []

    # Honeypot infected dikhao — attacker ne notice kiya aur skip kiya
    G.nodes["Honeypot"]["state"] = "infected"
    log.append("⚠️  HONEYPOT BYPASSED: Smart attacker detected the decoy!")
    log.append(f"🚨 Attacker analysed {G.nodes['Honeypot']['ip']} — identified as trap, moved past it!")

    # Firewall bypass
    log.append("🔓 FIREWALL BREACHED: Attacker found exploit in ACL rules!")
    log.append("💥 ACL BYPASSED: Real network is now exposed!")

    # Web server hit
    G.nodes[entry_node]["state"] = "infected"
    log.append(f"🦠 WEB SERVER HIT: {entry_node} ({G.nodes[entry_node]['ip']}) compromised!")
    log.append("➡️  Ransomware deployed — Click 'Spread Attack' to simulate propagation.")

    return G, log


def spread_attack(G):
    log = []
    infected_nodes = [n for n, d in G.nodes(data=True) if d["state"] == "infected"]

    for node in infected_nodes:
        neighbors = list(G.neighbors(node))
        for neighbor in neighbors:
            if G.nodes[neighbor]["state"] == "healthy" and neighbor not in ["Backup_Server", "Honeypot"]:
                G.nodes[neighbor]["state"] = "infected"
                log.append(f"🦠 SPREAD: {neighbor} ({G.nodes[neighbor]['ip']}) infected!")

    return G, log


def detect_attack(G):
    infected = [n for n, d in G.nodes(data=True) if d["state"] == "infected"]
    total = len(G.nodes)
    percentage = (len(infected) / total) * 100

    if percentage >= 30:
        return True, f"🚨 IDS ALERT: {percentage:.1f}% nodes infected! Attack detected!"
    return False, ""


def isolate_infected(G):
    log = []
    infected_nodes = [n for n, d in G.nodes(data=True) if d["state"] == "infected"]

    for node in infected_nodes:
        G.nodes[node]["state"] = "quarantine"
        log.append(f"🔒 ISOLATED: {node} ({G.nodes[node]['ip']}) quarantined!")

    return G, log


def recover_network(G):
    log = []
    quarantined = [n for n, d in G.nodes(data=True) if d["state"] == "quarantine"]

    for node in quarantined:
        G.nodes[node]["state"] = "recovered"
        log.append(f"✅ RECOVERED: {node} ({G.nodes[node]['ip']}) restored from Backup!")

    return G, log
