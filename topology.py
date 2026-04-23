from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import RemoteController, OVSKernelSwitch
from mininet.cli import CLI
from mininet.log import setLogLevel

class FirewallTopo(Topo):
    """Custom Topology with 1 Switch and 3 Hosts"""
    
    def build(self):
        # 1. Add a switch to the network
        s1 = self.addSwitch('s1')

        # 2. Add 3 hosts with specific IP addresses
        h1 = self.addHost('h1', ip='10.0.0.1/24', mac='00:00:00:00:00:01')
        h2 = self.addHost('h2', ip='10.0.0.2/24', mac='00:00:00:00:00:02')
        h3 = self.addHost('h3', ip='10.0.0.3/24', mac='00:00:00:00:00:03')

        # 3. Connect hosts to the switch using virtual Ethernet links
        self.addLink(h1, s1)
        self.addLink(h2, s1)
        self.addLink(h3, s1)

def run():
    # Show info-level output when running the script
    setLogLevel('info')
    
    # Instantiate the topology
    topo = FirewallTopo()
    
    # Create the network. IMPORTANT: We specify a RemoteController!
    net = Mininet(topo=topo, 
                  controller=RemoteController, 
                  switch=OVSKernelSwitch)
    
    # Start the network
    net.start()
    
    # Drop the user into the Mininet Command Line Interface (CLI)
    print("\n*** Network Started. Type 'pingall' to test connectivity ***\n")
    CLI(net)
    
    # Stop the network when the user types 'exit'
    net.stop()

if __name__ == '__main__':
    run()
