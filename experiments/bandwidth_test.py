from mininet.net import Mininet
from mininet.topo import SingleSwitchTopo
from mininet.link import TCLink
from mininet.log import setLogLevel
from mininet.node import OVSBridge

def run_test(bw):
    net = Mininet(
        topo=SingleSwitchTopo(k=2),
        link=TCLink,
        switch=OVSBridge,
        controller=None
    )

    net.start()

    h1, h2 = net.get('h1', 'h2')
    s1 = net.get('s1')

    # Apply bandwidth limit
    link = net.linksBetween(h1, s1)[0]
    link.intf1.config(bw=bw)
    link.intf2.config(bw=bw)

    print(f"\nBandwidth = {bw} Mbps")

    h1.cmd('iperf -s &')
    result = h2.cmd(f'iperf -c {h1.IP()} -t 5')

    print(result)

    net.stop()

if __name__ == '__main__':
    setLogLevel('info')

    for bw in [5, 10, 50]:
        run_test(bw)
