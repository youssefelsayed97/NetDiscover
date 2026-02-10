import subprocess
import socket
import ipaddress
from concurrent.futures import ThreadPoolExecutor
import logging
import argparse

"""
Network Discovery & Port Scanning Tool
Author: Youssef Elsayed
Description:
- Performs ICMP ping sweep to detect live hosts
- Scans TCP ports on active hosts only
"""

ENABLE_ICMP = False
ENABLE_TCP = False
THREADS = None

logger = logging.getLogger()
logger.setLevel(logging.DEBUG)

# console handler
consoleHandler = logging.StreamHandler()
consoleHandler.setLevel(logging.INFO)
formatter = logging.Formatter('[%(levelname)s] %(asctime)s - %(message)s')
consoleHandler.setFormatter(formatter)
logger.addHandler(consoleHandler)


# file handler
fileHandler = logging.FileHandler('NetDiscover.log', mode='w')
fileHandler.setLevel(logging.DEBUG)
fileHandler.setFormatter(formatter)
logger.addHandler(fileHandler)

# logging.basicConfig(
#     filename='NetDiscover.log',
#     level=logging.DEBUG,
#     format='[%(levelname)s] %(asctime)s - %(message)s',
#     filemode='w'
# )


def is_host_online(ip):
    if ENABLE_ICMP and icmp_check(ip):
        return True
    if ENABLE_TCP and tcp_check(ip):
        return True
    return False


def tcp_check(ip, ports=(80, 443, 22, 3389, 445), timeout=1):
    # TCP probing is used as a fallback method when ICMP is blocked.
    # It does not guarantee service availability, only host reachability.

    for port in ports:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(timeout)
                s.connect((str(ip), port))
                logger.debug(f"TCP response from {ip}:{port}")
                return True

        except(socket.timeout, ConnectionRefusedError, OSError):
            continue

    return False


def icmp_check(ip):
    # Pinging is not always an accurate method for determining whether a host is online.
    # Many devices intentionally block ICMP echo requests and do not respond to ping.
    # Therefore, checking TCP connectivity provides a more reliable approach for host availability detection.
    import platform
    PING_FLAG = '-n' if platform.system().lower() == 'windows' else '-c'
    try:
        result = subprocess.run(['ping', PING_FLAG, '1', str(ip)],
                                stdout=subprocess.PIPE,
                                stderr=subprocess.DEVNULL,
                                text=True, timeout=2)

        if 'ttl' in result.stdout.lower():
            logger.debug(f'ICMP response from {ip}')
            return True

    except subprocess.TimeoutExpired:
        pass

    return False


def ping_sweep(network):

    def worker(ip):

        if is_host_online(ip):
            return ip

        return None

    with ThreadPoolExecutor(max_workers=THREADS) as executor:
        results = executor.map(worker, network.hosts())

    online_hosts = [host for host in results if host]

    if online_hosts:
        logger.info(f"Alive hosts: {', '.join(map(str, online_hosts))}")
    else:
        logger.info('No alive hosts found.')


def main():
    global ENABLE_ICMP, ENABLE_TCP, THREADS

    parser = argparse.ArgumentParser(description='Net Discover')

    parser.add_argument('--network', required=True)
    parser.add_argument('--icmp', action='store_true')
    parser.add_argument('--tcp', action='store_true')
    parser.add_argument('--threads', type=int, default=50)

    args = parser.parse_args()

    network_input = args.network
    ENABLE_ICMP = args.icmp
    ENABLE_TCP = args.tcp
    THREADS = args.threads

    # network_input = "192.168.8.0/24"

    network = ipaddress.ip_network(network_input)

    if ENABLE_ICMP and ENABLE_TCP:
        logger.info(f"[*] Sending ICMP and TCP probes on {network_input} [*]")
    elif ENABLE_ICMP:
        logger.info(f"[*] Sending ICMP probes on {network_input} [*]")
    elif ENABLE_TCP:
        logger.info(f"[*] Sending TCP probes on {network_input} [*]")
    else:
        logger.warning("[*] No discovery method enabled! [*]")
        # parser.error('You must enable at least one discovery method (--icmp or --tcp)')

    try:
        ping_sweep(network)
    except KeyboardInterrupt:
        logger.warning('Scan stopped by user (Ctrl+C)')

    logger.info(f"Scan completed for {network_input}")


if __name__ == '__main__':
    main()



# no2aat mohema
# كل module له named logger
#
# Console + File logging جاهز
#
# Professional وجاهز للـ GitHub