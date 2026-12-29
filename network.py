import platform
import socket
import subprocess
import argparse



def get_os_name():
    """returns the name of the operating system"""
    return platform.system()


def get_hostname():
    """returns the hostname of the machine"""
    return socket.gethostname()


def get_local_ip():
    """returns the local ip address of the machine"""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except OSError:
        ip = None
    s.close()
    return ip

def resolve_domain(domain):
    """returns the IP address of a given domain name"""
    try:
        ip = socket.gethostbyname(domain)
    except socket.gaierror:
        ip = None
    return ip

def ping_host(host):
    """returns True if the host is reachable, False otherwise"""
    if get_os_name() == "Windows":
        command = ["ping", "-n", "2", host]
    else:
        command = ["ping", "-c", "2", host]
    result = subprocess.run(command, capture_output=True)
    return result.returncode == 0



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Basic network diagnostics")
    parser.add_argument("--domain", default="google.com", help="domain to resolve")
    parser.add_argument("--host", default="8.8.8.8", help="host to ping")
    args = parser.parse_args()
    print(f"Hostname: {get_hostname()}")
    print(f"Operating System: {get_os_name()}")
    ip = get_local_ip()
    if ip is None:
        print("Unable to determine local IP address")
    else:
        print(f"Local IP address: {ip}")
    domain = args.domain
    domain_ip = resolve_domain(domain)
    if domain_ip is None:
        print(f"Unable to resolve domain: {domain}")
    else:
        print(f"IP address of {domain}: {domain_ip}")
    host = args.host
    if ping_host(host):
        print(f"{host} is reachable")
    else:
        print(f"{host} is not reachable")