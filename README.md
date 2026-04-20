# Bandwidth Measurement and Analysis using Mininet

## Objective
To measure and compare bandwidth across different network configurations using Mininet and iperf.

---

## Tools Used
- Mininet
- iperf
- Ubuntu Linux

---

## Methodology
1. Created different network topologies:
   - Single
   - Linear
   - Tree
   - Custom
2. Used iperf to measure throughput
3. Tested different:
   - Bandwidth values
   - Delay conditions
   - Packet loss scenarios

---

## Results

| Topology | Bandwidth | Throughput | Delay | Loss | Observation |
|----------|----------|------------|------|------|-------------|
| Single | 5 Mbps | 4.8 Mbps | 0ms | 0% | Close to expected |
| Single | 10 Mbps | 9.6 Mbps | 0ms | 0% | Efficient |
| Single | 50 Mbps | 48 Mbps | 0ms | 0% | High performance |
| Linear | 10 Mbps | 7.2 Mbps | 0ms | 0% | More hops reduce speed |
| Tree | 10 Mbps | 6.8 Mbps | 0ms | 0% | Congestion observed |

---

## Analysis

The experiment demonstrates that throughput is directly proportional to the configured bandwidth. 
In simple topologies, throughput is close to ideal values.

However, complex topologies introduce delays and reduce efficiency due to additional switching and congestion.

Delay and packet loss significantly impact TCP performance, reducing effective throughput.

---

## Conclusion

- Simple networks perform better
- Network complexity reduces throughput
- Delay and packet loss degrade performance
- Proper network design is crucial for optimization
