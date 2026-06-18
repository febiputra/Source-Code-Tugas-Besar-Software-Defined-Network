from mininet.topo import Topo

class FullMeshTopo(Topo):
    "Topologi Full-Mesh 6 Switch dan 4 Host sesuai gambar"

    def __init__(self):
        Topo.__init__(self)

        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        h3 = self.addHost('h3')
        h4 = self.addHost('h4')

        s5 = self.addSwitch('s5')
        s6 = self.addSwitch('s6')
        s7 = self.addSwitch('s7')
        s8 = self.addSwitch('s8')
        s9 = self.addSwitch('s9')
        s10 = self.addSwitch('s10')

        self.addLink(h1, s5)
        self.addLink(h2, s6)
        self.addLink(h3, s7)
        self.addLink(h4, s8)

        self.addLink(s5, s6)
        self.addLink(s5, s7)
        self.addLink(s5, s8)
        self.addLink(s5, s9)
        self.addLink(s5, s10)

        self.addLink(s6, s7)
        self.addLink(s6, s8)
        self.addLink(s6, s9)
        self.addLink(s6, s10)

        self.addLink(s7, s8)
        self.addLink(s7, s9)
        self.addLink(s7, s10)

        self.addLink(s8, s9)
        self.addLink(s8, s10)

        self.addLink(s9, s10)

topos = {
    'meshtopo': (lambda: FullMeshTopo())
}