import networkx as nx

def create_network():
    G = nx.Graph()

    # --- NODES ---
    nodes = [
        ("Cloud_Internet", {"type": "internet",  "ip": "203.0.113.1",  "vlan": "External",      "state": "healthy"}),
        ("Firewall",       {"type": "firewall",  "ip": "192.168.1.2",  "vlan": "External",      "state": "healthy"}),
        ("Web_Server",     {"type": "server",    "ip": "192.168.10.1", "vlan": "VLAN10_DMZ",    "state": "healthy"}),
        ("Core_Router",    {"type": "router",    "ip": "192.168.1.1",  "vlan": "Core",          "state": "healthy"}),
        ("Core_Switch",    {"type": "switch",    "ip": "192.168.1.2",  "vlan": "Core",          "state": "healthy"}),
        ("PC_1",           {"type": "pc",        "ip": "192.168.20.1", "vlan": "VLAN20_LAN",    "state": "healthy"}),
        ("PC_2",           {"type": "pc",        "ip": "192.168.20.2", "vlan": "VLAN20_LAN",    "state": "healthy"}),
        ("PC_3",           {"type": "pc",        "ip": "192.168.20.3", "vlan": "VLAN20_LAN",    "state": "healthy"}),
        ("DB_Server",      {"type": "server",    "ip": "192.168.30.1", "vlan": "VLAN30_Server", "state": "healthy"}),
        ("File_Server",    {"type": "server",    "ip": "192.168.30.2", "vlan": "VLAN30_Server", "state": "healthy"}),
        ("Backup_Server",  {"type": "backup",    "ip": "192.168.40.1", "vlan": "VLAN40_Backup", "state": "healthy"}),
        ("Honeypot",       {"type": "honeypot",  "ip": "192.168.50.1", "vlan": "VLAN50_Trap",   "state": "healthy"}),
    ]

    G.add_nodes_from(nodes)

    # --- EDGES ---
    edges = [
        ("Cloud_Internet", "Firewall"),
        ("Firewall",       "Web_Server"),
        ("Firewall",       "Core_Router"),
        ("Core_Router",    "Core_Switch"),
        ("Core_Switch",    "PC_1"),
        ("Core_Switch",    "PC_2"),
        ("Core_Switch",    "PC_3"),
        ("Core_Switch",    "DB_Server"),
        ("Core_Switch",    "File_Server"),
        ("Core_Switch",    "Backup_Server"),
        ("Core_Switch",    "Honeypot"),
    ]

    G.add_edges_from(edges)

    return G

def get_neighbors(G, node):
    return list(G.neighbors(node))

def get_all_nodes(G):
    return list(G.nodes(data=True))
