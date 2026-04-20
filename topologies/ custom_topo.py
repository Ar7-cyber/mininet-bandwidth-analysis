from mininet.topo import Topo

class CustomTopo(Topo):
    def build(self):
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        h3 = self.addHost('h3')

        s1 = self.addSwitch('s1')

        # Different bandwidth links
        self.addLink(h1, s1, bw=10)
        self.addLink(h2, s1, bw=5)
        self.addLink(h3, s1, bw=2)

topos = {'customtopo': (lambda: CustomTopo())}
