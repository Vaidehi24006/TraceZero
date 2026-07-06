"""
====================================================
Communication Detection Module
====================================================
Detects active outbound communication channels
and identifies destination services.
"""

import socket
import psutil

from destination_detector import detect_destination


# ==========================================
# Protocol Inference
# ==========================================

def infer_protocol(remote_port):
    """
    Infer protocol from remote port.
    """

    protocol_map = {

        80: "HTTP",
        443: "HTTPS",
        8080: "HTTP",
        8443: "HTTPS",
        50051: "gRPC"

    }

    return protocol_map.get(remote_port, "TCP")


# ==========================================
# Reverse DNS Lookup
# ==========================================

def resolve_hostname(ip_address):
    """
    Resolve an IP address into a hostname.
    """

    try:

        hostname, _, _ = socket.gethostbyaddr(ip_address)

        return hostname

    except Exception:

        return "Unknown"


# ==========================================
# Communication Context
# ==========================================

def get_communication_context(pid):
    """
    Returns active outbound communication
    metadata for the specified process.
    """

    communication_channels = []

    try:

        process = psutil.Process(pid)

        connections = process.net_connections(kind="inet")

        print(f"\n[Communication] Scanning {len(connections)} connection(s)...")

        for conn in connections:

            # ----------------------------------
            # Ignore sockets without remote endpoint
            # ----------------------------------

            if not conn.raddr:
                continue

            # ----------------------------------
            # Ignore localhost
            # ----------------------------------

            if conn.raddr.ip.startswith("127."):
                continue

            # ----------------------------------
            # Ignore non-established connections
            # ----------------------------------

            if conn.status != psutil.CONN_ESTABLISHED:
                continue

            remote_ip = conn.raddr.ip
            remote_port = conn.raddr.port

            protocol = infer_protocol(remote_port)

            hostname = resolve_hostname(remote_ip)

            destination = detect_destination(hostname)

            communication_channels.append({

                "pid": pid,

                "process_name": process.name(),

                "protocol": protocol,

                "local_address":
                    f"{conn.laddr.ip}:{conn.laddr.port}"
                    if conn.laddr else None,

                "remote_address":
                    f"{remote_ip}:{remote_port}",

                "remote_ip": remote_ip,

                "remote_port": remote_port,

                "hostname": hostname,

                "destination": destination,

                "status": conn.status

            })

        print(f"[Communication] Active connection(s): {len(communication_channels)}")

    except psutil.AccessDenied:

        print("[Communication] Access denied while reading process connections.")

    except psutil.NoSuchProcess:

        print("[Communication] Process no longer exists.")

    except Exception as e:

        print(f"[Communication] Error: {e}")

    return communication_channels


print("✅ Communication Detection Module Ready!")


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    pid = int(input("Enter Process ID: "))

    communication = get_communication_context(pid)

    print("\n========== COMMUNICATION CONTEXT ==========\n")

    if communication:

        for index, channel in enumerate(communication, start=1):

            print(f"\nConnection {index}")

            for key, value in channel.items():

                print(f"{key} : {value}")

            print("-" * 60)

    else:

        print("No Active Communication Channels Found.")