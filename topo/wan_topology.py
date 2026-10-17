from mininet.topo import Topo
from mininet.link import TCLink


class Project8WANTopo(Topo):
    def build(self, n_hosts=20):
        dca = self.addHost('h_dca', ip='10.0.100.10/8')
        dcb = self.addHost('h_dcb', ip='10.0.200.10/8')

        s1 = self.addSwitch('s1', protocols='OpenFlow13')
        s2 = self.addSwitch('s2', protocols='OpenFlow13')
        s3 = self.addSwitch('s3', protocols='OpenFlow13')
        s4 = self.addSwitch('s4', protocols='OpenFlow13')
        s5 = self.addSwitch('s5', protocols='OpenFlow13')
        s6 = self.addSwitch('s6', protocols='OpenFlow13')

        self.addLink(dca, s5, cls=TCLink, delay='2ms', bw=100)
        self.addLink(dcb, s6, cls=TCLink, delay='2ms', bw=100)

        self.addLink(s3, s5, cls=TCLink, delay='10ms', bw=20)
        self.addLink(s4, s5, cls=TCLink, delay='10ms', bw=20)
        self.addLink(s4, s6, cls=TCLink, delay='10ms', bw=20)

        for gw in [s1, s2]:
            self.addLink(gw, s3, cls=TCLink, delay='10ms', bw=20)
            self.addLink(gw, s4, cls=TCLink, delay='10ms', bw=20)

        for i in range(1, n_hosts + 1):
            h1 = self.addHost(f'h1_{i}', ip=f'10.0.1.{i}/8')
            self.addLink(h1, s1, cls=TCLink, delay='1ms')

            h2 = self.addHost(f'h2_{i}', ip=f'10.0.2.{i}/8')
            self.addLink(h2, s2, cls=TCLink, delay='1ms')


topos = {'wan_topo': (lambda: Project8WANTopo())}
