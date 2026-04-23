## Completed by Abhirup Roy (PES2UG24CS026)

# SDN Firewall with POX Controller

An OpenFlow-based SDN firewall using POX controller and Mininet. Demonstrates how to install and enforce layer 3 firewall rules on network switches.

## Quick Start

### Prerequisites

```bash
sudo apt-get install mininet openvswitch-switch
```

### Run

**Terminal 1** - Start controller:

```bash
cd pox
python pox.py openflow.discovery forwarding.l2_learning ext.sdn_firewall
```

**Terminal 2** - Start network:

```bash
sudo python topology.py
```

### Test

In Mininet CLI:

```bash
mininet> pingall           # Test all connections
mininet> h1 ping -c 1 h3   # Should fail (blocked)
mininet> h1 ping -c 1 h2   # Should succeed
mininet> exit
```

## Network

- 1 OpenFlow switch (s1)
- 3 hosts: h1 (10.0.0.1), h2 (10.0.0.2), h3 (10.0.0.3)
- All hosts on same 10.0.0.0/24 network

## Firewall Rules

Blocks traffic between:

- h1 ↔ h3
- h2 ↔ h3

Allows:

- h1 ↔ h2

## Project Structure

- `topology.py` - Mininet network topology definition
- `pox/ext/sdn_firewall.py` - Firewall module (installs DROP rules on switch connection)
- `firewall.log` - Generated logs of installed rules

## How It Works

1. POX controller starts and loads firewall module
2. Mininet switch connects to controller and sends `ConnectionUp` event
3. Firewall installs OpenFlow flow rules (priority 100) that match IPv4 packets between blocked IPs
4. Rules with no actions default to DROP, blocking the traffic
5. All rule installations are logged to `firewall.log`
