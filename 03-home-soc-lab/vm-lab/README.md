# VM Lab (VirtualBox)

A small, isolated lab on one laptop: an attacker, a monitored Windows endpoint, and a Wazuh SIEM.

## Host

| Item | Value |
|------|-------|
| CPU | Intel Core i9-13900H (14 cores, 20 threads) |
| RAM | 16 GB |
| Disk | ~250 GB free |
| OS | Windows 11 Home |
| Hypervisor | VirtualBox 7 (free, no account needed) |

Windows 11 Home has no Hyper-V Manager, but the Hyper-V platform runs because of WSL2. VirtualBox 7 works on top of it, a little slower than on bare metal. If a VM shows a green turtle icon in its status bar, VirtualBox is running through Hyper-V; this is expected.

## VMs and resource budget

16 GB RAM is tight, so run only the VMs an exercise needs and close Docker Desktop and other heavy apps first.

| VM | OS | vCPU | RAM | Disk | Role |
|----|----|------|-----|------|------|
| `wazuh` | Wazuh OVA (all-in-one) | 4 | 4 GB | 50 GB | SIEM: manager, indexer, dashboard |
| `win-endpoint` | Windows 11 Enterprise evaluation | 2 | 4 GB | 64 GB | Monitored victim with Sysmon and Wazuh agent |
| `kali` | Kali Linux (VirtualBox image) | 2 | 2 GB | 40 GB | Attacker |
| **Total** | | 8 | 10 GB | ~155 GB | Leaves ~6 GB for the host |

Wazuh recommends 8 GB for the all-in-one server. 4 GB is enough for a lab with one or two agents; raise it if the dashboard is slow and Kali is off.

## Network

All lab VMs use one VirtualBox **NAT Network** called `soc-lab`, subnet `10.10.10.0/24`.

- VMs can reach each other and the internet (for updates and agent installs).
- VMs are **not** reachable from the home network, and no VM uses bridged mode.
- The `wazuh` VM always gets **`10.10.10.10`** through a DHCP reservation. The agent and the port-forward point at this address, so they keep working after reboots.
- Port forwarding from the host to the Wazuh dashboard: host `127.0.0.1:8443` to `10.10.10.10:443`.

Create the network once:

```powershell
& "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" natnetwork add --netname soc-lab --network "10.10.10.0/24" --enable --dhcp on
```

After importing the `wazuh` VM (step 3 below), reserve its address and add the dashboard port-forward. Run these while the VM is powered off:

```powershell
& "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" dhcpserver modify --network=soc-lab --vm=wazuh --nic=1 --fixed-address=10.10.10.10
& "C:\Program Files\Oracle\VirtualBox\VBoxManage.exe" natnetwork modify --netname soc-lab --port-forward-4 "wazuh-dash:tcp:[127.0.0.1]:8443:[10.10.10.10]:443"
```

Safety rules:

- Never run attack tools against anything outside `10.10.10.0/24`.
- Do not store personal files or real credentials in any lab VM.
- Take a snapshot of each VM after setup, and restore it after attack exercises.

## Setup steps

Do these in order. Download images only from the official sources listed.

1. **VirtualBox 7** from https://www.virtualbox.org/wiki/Downloads, or with `winget install Oracle.VirtualBox`.
2. **NAT Network**: run the `natnetwork` command above.
3. **Wazuh VM**: download the Wazuh OVA from https://documentation.wazuh.com/current/deployment-options/virtual-machine/virtual-machine.html. In VirtualBox use File > Import Appliance, set 4 vCPU and 4 GB RAM, and attach it to `soc-lab`. Run the two `dhcpserver` and `natnetwork modify` commands from the Network section, then start the VM and confirm `ip a` shows `10.10.10.10`. Open `https://127.0.0.1:8443`. Change the default dashboard password on first login.
4. **Windows endpoint**: download the Windows 11 Enterprise evaluation ISO (90 days) from https://www.microsoft.com/evalcenter. Create a VM with 2 vCPU, 4 GB RAM, 64 GB disk, TPM 2.0 and Secure Boot enabled, attached to `soc-lab`. Use a local account.
5. **Sysmon on Windows**: install Sysmon from Microsoft Sysinternals with a community config (for example SwiftOnSecurity `sysmon-config` or Olaf Hartong `sysmon-modular`).
6. **Wazuh agent on Windows**: in the Wazuh dashboard use Agents > Deploy new agent, pick Windows, enter `10.10.10.10` as the server address, and run the generated command on the endpoint. Add the Sysmon event channel (`Microsoft-Windows-Sysmon/Operational`) to the agent's `ossec.conf`, then restart the agent.
7. **Kali**: download the VirtualBox image from https://www.kali.org/get-kali/#kali-virtual-machines, import it, set 2 vCPU and 2 GB RAM, attach it to `soc-lab`, and change the default password.
8. **Snapshots**: take a clean snapshot of all three VMs.

## First exercise

Goal: confirm the pipeline works from attack to alert.

1. On `win-endpoint`, in an admin PowerShell, create a local account (MITRE ATT&CK T1136.001):

   ```powershell
   net user labtest P@ssw0rd-Lab1 /add
   ```

2. In the Wazuh dashboard, find the alert for Windows Security event 4720 ("A user account was created").
3. Delete the account (`net user labtest /delete`) and confirm event 4726 also appears.
4. Write up what was run, what was detected, and the rule that fired, using the format in the [project README](../README.md#deliverables).

Next exercises: Atomic Red Team tests run on the endpoint, and attacks from `kali` (port scans, brute force against RDP or SMB), each with a detection rule mapped to ATT&CK.
