import matplotlib.pyplot as plt

bandwidth = [5, 10, 50]
throughput = [4.8, 9.6, 48]

plt.plot(bandwidth, throughput, marker='o')
plt.xlabel("Configured Bandwidth (Mbps)")
plt.ylabel("Measured Throughput (Mbps)")
plt.title("Bandwidth vs Throughput")
plt.grid()

plt.savefig("results/graph.png")
plt.show()
