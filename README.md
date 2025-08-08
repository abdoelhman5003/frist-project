### README: Advanced Network Tools  

**Advanced Network Tools** is a Python-based GUI application that provides a variety of network-related utilities. The tools are built using libraries like `Tkinter`, `networkx`, `matplotlib`, and `requests`. Below is an overview of its features, setup instructions, and how to use it.

---

### Features

1. **Network Topology Visualizer**
   - Visualize a network's structure using nodes and edges.
   - Helps in understanding device connections in a network.

2. **IP Geolocation Tool**
   - Fetch geolocation information of an IP address using the `ipinfo.io` API.

3. **Intrusion Detection System (IDS)**
   - Analyze packet logs for suspicious patterns or known attack signatures.

4. **Port Scanner**
   - Scan a range of ports on a given IP address to identify open ports.

5. **Network Speed Test**
   - Measure your network's download and upload speeds.

---

### Setup Instructions  

1. **Install Python**  
   - Ensure Python 3.8 or later is installed on your system. Download it from [python.org](https://www.python.org/).

2. **Install Required Libraries**  
   - Run the following command to install dependencies:  
     ```bash
     pip install networkx matplotlib requests speedtest-cli
     ```

3. **Run the Application**  
   - Save the script as `advanced_network_tools.py`.
   - Execute the script:  
     ```bash
     python advanced_network_tools.py
     ```

---

### How to Use

1. **Network Topology Visualizer**  
   - Navigate to the "Network Topology" tab.
   - Click the "Visualize Topology" button to view a sample network.

2. **IP Geolocation Tool**  
   - Go to the "IP Geolocation" tab.
   - Enter an IP address in the input box and click "Fetch Geolocation."

3. **Intrusion Detection System (IDS)**  
   - Open the "Intrusion Detection" tab.
   - Enter packet logs (one per line) and click "Run IDS" to detect suspicious activity.

4. **Port Scanner**  
   - Switch to the "Port Scanner" tab.
   - Enter an IP address and a port range, then click "Scan Ports" to identify open ports.

5. **Network Speed Test**  
   - In the "Speed Test" tab, click "Run Speed Test" to measure download and upload speeds.

---

### Example Outputs  

- **Network Topology Visualization**  
  A graphical representation of devices and their connections.  

- **IP Geolocation**  
  ```  
  IP Geolocation Information:  
  City: New York  
  Region: New York  
  Country: US  
  Organization: AS12345 Example Organization  
  ```

- **Intrusion Alerts**  
  ```
  Packet: unauthorized_access_detected | Detected Pattern: unauthorized_access
  ```

- **Port Scanner Results**  
  ```
  Open ports on 192.168.1.1:
  Port 80 is open
  Port 443 is open
  ```

- **Speed Test Results**  
  ```
  Download Speed: 125.45 Mbps
  Upload Speed: 85.32 Mbps
  ```

---

### Notes

- Ensure an active internet connection for IP Geolocation and Speed Test.
- Administrator privileges may be required for accurate port scanning.
- The application is for educational purposes and should not be used maliciously.

--- 

Enjoy using **Advanced Network Tools** to analyze and manage your network! 🚀