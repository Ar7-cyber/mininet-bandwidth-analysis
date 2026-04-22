# Bandwidth Measurement and Analysis using Mininet

##  Project Overview
This project focuses on measuring and analyzing network performance using Mininet, a network emulator. The goal is to evaluate how different network configurations—such as bandwidth, delay, and packet loss—affect overall performance.

We simulate a simple network topology and use iperf to generate traffic and measure throughput. The results are stored and visualized for analysis.

---

## Objectives
- Measure bandwidth across different configurations
- Analyze the effect of delay and packet loss
- Record throughput using iperf
- Visualize results using graphs
- Understand SDN concepts like flow rules and match-action logic

---

## Network Topology
- 2 Hosts (h1, h2)
- 1 Switch (s1)
- Single switch topology using Mininet

h1 ---- s1 ---- h2

---

## Tools & Technologies
- Mininet
- Open vSwitch (OVS)
- iperf
- Python (Mininet API)
- matplotlib (for graph visualization)

---

## Setup Instructions

### 1. Clean previous Mininet instances
bash sudo mn -c 

### 2. Run experiments
bash sudo python3 experiments/run_experiments.py 

### 3. View results
bash cat results/results.csv 

### 4. Generate graph
bash python3 analysis/plot_graph.py 

---

## Experiments Conducted

### Bandwidth Analysis
- Tested with different bandwidth values (e.g., 5 Mbps, 10 Mbps, 50 Mbps)
- Measured throughput using iperf

### Delay and Packet Loss Analysis
- Simulated delay (e.g., 10ms, 50ms, 100ms)
- Simulated packet loss (e.g., 0%, 2%, 5%)
- Observed impact on throughput

---

## Sample Results

| Bandwidth (Mbps) | Throughput (Mbps) |
|-----------------|------------------|
| 5               | ~4.8             |
| 10              | ~9.5             |
| 50              | ~45+             |

Observation: Throughput closely follows configured bandwidth under ideal conditions.

---

## Graphical Analysis
The project includes a graph showing the relationship between:
- X-axis: Bandwidth  
- Y-axis: Throughput  

This helps visualize how performance scales with bandwidth.

---

## SDN Concept Demonstration

Although no external SDN controller (Ryu/POX) is used, the project still demonstrates key SDN concepts:

### Flow Rules (Match-Action)
Flow entries can be viewed using:
bash sudo ovs-ofctl dump-flows s1 

These rules follow:
- Match: Packet fields (e.g., destination MAC)
- Action: Forwarding decision (output port)

---

## Why Ryu / POX Not Used

Ryu and POX controllers require older Python versions (≤ 3.10).  
The current system uses Python 3.13, which causes compatibility issues during installation.

### Justification
Despite not using an external controller:
- Open vSwitch still maintains flow tables
- Match-action logic is demonstrated
- Network behavior is observable and analyzable

Therefore, SDN principles are still effectively implemented.

---

## Key Learnings
- Impact of bandwidth, delay, and loss on network performance
- How iperf measures throughput
- Basics of Software Defined Networking (SDN)
- Flow table behavior in Open vSwitch
- Network simulation using Mininet

---

## Project Structure
bandwidth-analysis-mininet/ │ ├── experiments/ │   ├── bandwidth_test.py │   ├── delay_loss_test.py │   └── run_experiments.py │ ├── analysis/ │   └── plot_graph.py │ ├── results/ │   ├── results.csv │   └── graph.png │ └── README.md

---

## Conclusion
This project successfully demonstrates how network performance varies under different conditions using Mininet. Even without an external SDN controller, the system effectively showcases SDN concepts such as flow-based forwarding and match-action rules.

---

## Author
Amrit Raj

--
