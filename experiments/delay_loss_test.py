from mininet.net import Mininet
from mininet.topo import SingleSwitchTopo
from mininet.link import TCLink
from mininet.log import setLogLevel
from mininet.node import OVSBridge

def run_test(delay, loss):
    net = Mininet(
        topo=SingleSwitchTopo(k=2),
        link=TCLink,
        switch=OVSBridge,
        controller=None
    )

    net.start()

    h1, h2 = net.get('h1', 'h2')
    s1 = net.get('s1')

    print(f"\nDelay = {delay}, Loss = {loss}%")

    link1 = net.linksBetween(h1, s1)[0]
    link2 = net.linksBetween(h2, s1)[0]

    link1.intf1.config(delay=delay, loss=loss)
    link2.intf1.config(delay=delay, loss=loss)

    h1.cmd('iperf -s &')
    result = h2.cmd(f'iperf -c {h1.IP()} -t 5')

    print(result)

    net.stop()

if __name__ == '__main__':
    setLogLevel('info')

    run_test('10ms', 0)
    run_test('50ms', 2)
    run_test('100ms', 5)
