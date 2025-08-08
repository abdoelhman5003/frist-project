import socket
import json
import requests
import matplotlib.pyplot as plt
import networkx as nx
import tkinter as tk
from tkinter import messagebox, ttk

# Helper Functions
def add_scrollbar(widget):
    scrollbar = tk.Scrollbar(widget, orient="vertical", command=widget.yview)
    widget["yscrollcommand"] = scrollbar.set
    scrollbar.pack(side="right", fill="y")

# 1. Network Topology Visualizer
def network_topology_visualizer(devices):
    G = nx.Graph()

    for device, connections in devices.items():
        for connection in connections:
            G.add_edge(device, connection)

    plt.figure(figsize=(10, 8))
    nx.draw(G, with_labels=True, node_color='lightgreen', edge_color='gray', node_size=3000, font_size=12, font_weight='bold')
    plt.title("Network Topology", fontsize=16)
    plt.show()

# 2. IP Geolocation Tool
def ip_geolocation(ip):
    url = f"https://ipinfo.io/{ip}/json"
    try:
        response = requests.get(url)
        data = response.json()
        geolocation_result.delete(1.0, tk.END)
        geolocation_result.insert(tk.END, "IP Geolocation Information:\n\n")
        for key, value in data.items():
            geolocation_result.insert(tk.END, f"{key.capitalize()}: {value}\n")
    except requests.exceptions.RequestException as e:
        messagebox.showerror("Error", f"Error fetching geolocation data: {e}")

# 3. Intrusion Detection System (IDS)
def intrusion_detection(packet_data):
    known_signatures = [
        "malicious_pattern_1",
        "suspicious_code",
        "unauthorized_access"
    ]

    alerts = []
    for packet in packet_data:
        for signature in known_signatures:
            if signature in packet:
                alerts.append((packet, signature))

    intrusion_result.delete(1.0, tk.END)
    if alerts:
        intrusion_result.insert(tk.END, "Intrusion Alerts:\n\n")
        for alert in alerts:
            intrusion_result.insert(tk.END, f"Packet: {alert[0]} | Detected Pattern: {alert[1]}\n")
    else:
        intrusion_result.insert(tk.END, "No suspicious activity detected.\n")

# 4. Port Scanner
def port_scanner(ip, start_port, end_port):
    open_ports = []
    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((ip, port))
        if result == 0:
            open_ports.append(port)
        sock.close()
    return open_ports

# 5. Network Speed Test
def network_speed_test():
    import speedtest
    st = speedtest.Speedtest()
    st.get_best_server()
    download_speed = st.download() / 1_000_000  # Convert to Mbps
    upload_speed = st.upload() / 1_000_000  # Convert to Mbps
    return download_speed, upload_speed

# GUI setup
def visualize_topology_gui():
    devices_example = {
        "Router": ["Switch1", "Switch2"],
        "Switch1": ["DeviceA", "DeviceB"],
        "Switch2": ["DeviceC"]
    }
    network_topology_visualizer(devices_example)

def geolocation_gui():
    ip = ip_entry.get()
    if not ip:
        messagebox.showerror("Error", "Please enter an IP address.")
        return
    ip_geolocation(ip)

def intrusion_gui():
    packet_logs = packet_entry.get("1.0", tk.END).strip().splitlines()
    if not packet_logs:
        messagebox.showerror("Error", "Please enter packet data.")
        return
    intrusion_detection(packet_logs)

def port_scanner_gui():
    ip = port_scanner_ip_entry.get()
    start_port = int(port_scanner_start_entry.get())
    end_port = int(port_scanner_end_entry.get())
    open_ports = port_scanner(ip, start_port, end_port)
    port_scanner_result.delete(1.0, tk.END)
    if open_ports:
        port_scanner_result.insert(tk.END, f"Open ports on {ip}:\n")
        for port in open_ports:
            port_scanner_result.insert(tk.END, f"Port {port} is open\n")
    else:
        port_scanner_result.insert(tk.END, f"No open ports found on {ip} in range {start_port}-{end_port}\n")

def network_speed_test_gui():
    download_speed, upload_speed = network_speed_test()
    speed_test_result.delete(1.0, tk.END)
    speed_test_result.insert(tk.END, f"Download Speed: {download_speed:.2f} Mbps\n")
    speed_test_result.insert(tk.END, f"Upload Speed: {upload_speed:.2f} Mbps\n")

# Main GUI window
root = tk.Tk()
root.title("Advanced Network Tools")
root.geometry("700x800")
style = ttk.Style()
style.configure("TButton", font=("Helvetica", 12))
style.configure("TLabel", font=("Helvetica", 12))

# Tab Control
tab_control = ttk.Notebook(root)

topology_tab = ttk.Frame(tab_control)
geolocation_tab = ttk.Frame(tab_control)
intrusion_tab = ttk.Frame(tab_control)
port_scanner_tab = ttk.Frame(tab_control)
speed_test_tab = ttk.Frame(tab_control)

tab_control.add(topology_tab, text="Network Topology")
tab_control.add(geolocation_tab, text="IP Geolocation")
tab_control.add(intrusion_tab, text="Intrusion Detection")
tab_control.add(port_scanner_tab, text="Port Scanner")
tab_control.add(speed_test_tab, text="Speed Test")
tab_control.pack(expand=1, fill="both")

# Network Topology Tab
tk.Label(topology_tab, text="Visualize Your Network Topology:", font=("Helvetica", 14)).pack(pady=10)
tk.Button(topology_tab, text="Visualize Topology", command=visualize_topology_gui).pack(pady=20)

# IP Geolocation Tab
tk.Label(geolocation_tab, text="Enter an IP Address to Geolocate:", font=("Helvetica", 14)).pack(pady=10)
ip_entry = ttk.Entry(geolocation_tab, width=30, font=("Helvetica", 12))
ip_entry.pack(pady=10)
tk.Button(geolocation_tab, text="Fetch Geolocation", command=geolocation_gui).pack(pady=10)

geolocation_result_frame = tk.Frame(geolocation_tab)
geolocation_result_frame.pack(pady=10, fill="both", expand=True)
geolocation_result = tk.Text(geolocation_result_frame, height=20, font=("Courier", 10), wrap="word")
add_scrollbar(geolocation_result)
geolocation_result.pack(padx=5, pady=5, fill="both", expand=True)

# Intrusion Detection Tab
tk.Label(intrusion_tab, text="Enter Packet Data (one per line):", font=("Helvetica", 14)).pack(pady=10)
packet_entry = tk.Text(intrusion_tab, height=10, font=("Courier", 12), wrap="word")
packet_entry.pack(padx=5, pady=5, fill="x")
tk.Button(intrusion_tab, text="Run IDS", command=intrusion_gui).pack(pady=10)

intrusion_result_frame = tk.Frame(intrusion_tab)
intrusion_result_frame.pack(pady=10, fill="both", expand=True)
intrusion_result = tk.Text(intrusion_result_frame, height=20, font=("Courier", 10), wrap="word")
add_scrollbar(intrusion_result)
intrusion_result.pack(padx=5, pady=5, fill="both", expand=True)

# Port Scanner Tab
tk.Label(port_scanner_tab, text="Enter IP and Port Range:", font=("Helvetica", 14)).pack(pady=10)
port_scanner_ip_entry = ttk.Entry(port_scanner_tab, width=30, font=("Helvetica", 12))
port_scanner_ip_entry.pack(pady=5)
port_scanner_start_entry = ttk.Entry(port_scanner_tab, width=10, font=("Helvetica", 12))
port_scanner_start_entry.pack(pady=5)
port_scanner_end_entry = ttk.Entry(port_scanner_tab, width=10, font=("Helvetica", 12))
port_scanner_end_entry.pack(pady=5)
tk.Button(port_scanner_tab, text="Scan Ports", command=port_scanner_gui).pack(pady=10)

port_scanner_result_frame = tk.Frame(port_scanner_tab)
port_scanner_result_frame.pack(pady=10, fill="both", expand=True)
port_scanner_result = tk.Text(port_scanner_result_frame, height=20, font=("Courier", 10), wrap="word")
add_scrollbar(port_scanner_result)
port_scanner_result.pack(padx=5, pady=5, fill="both", expand=True)

# Speed Test Tab
tk.Label(speed_test_tab, text="Test Your Network Speed:", font=("Helvetica", 14)).pack(pady=10)
tk.Button(speed_test_tab, text="Run Speed Test", command=network_speed_test_gui).pack(pady=10)

speed_test_result_frame = tk.Frame(speed_test_tab)
speed_test_result_frame.pack(pady=10, fill="both", expand=True)
speed_test_result = tk.Text(speed_test_result_frame, height=20, font=("Courier", 10), wrap="word")
add_scrollbar(speed_test_result)
speed_test_result.pack(padx=5, pady=5, fill="both", expand=True)

# Start the GUI main loop
root.mainloop()