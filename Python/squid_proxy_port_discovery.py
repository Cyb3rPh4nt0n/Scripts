#!/usr/bin/python3

import sys, signal, requests, argparse

def def_handler(sig, frame):
    print("\n\n[!] Saliendo...\n")
    sys.exit(1)

#Ctrl+C 
signal.signal(signal.SIGINT, def_handler)

def portDiscovery(IP, PORT):
    main_url = "http://127.0.0.1"
    proxy = f"http://{IP}:{PORT}"
    squid_proxy = {'http': proxy}

    common_tcp_ports = {21, 22, 23, 25, 53, 80, 88, 110, 111, 135, 139, 143, 389, 443, 445, 465, 587, 636, 873, 993, 995, 1433, 1521, 1723, 2049, 3268, 3269, 3306, 3389, 3690, 4443, 5000, 5432, 5900, 5985, 5986, 6379, 7001, 8000, 8080, 8081, 8443, 8888, 9000, 9200, 9300, 11211, 27017, 50000, 65432}

    for tcp_port in  common_tcp_ports:
        try:
            r = requests.get(main_url + ':' + str(tcp_port), proxies=squid_proxy, timeout=5)

            if r.status_code == 200:
                print(f"\n[+] Port {tcp_port} - OPEN")
        except requests.exceptions.RequestException:
            pass

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Port Discovery for Squid Proxy - Cyb3rPh4nt0n", add_help=True)

    parser.add_argument("-d", "--IPAddress", required=True, help="Dirección IP del Squid Proxy (Obligatorio)")
    parser.add_argument("-p", "--port", required=True, help="Puerto del Squid Proxy (Obligatorio)")

    args = parser.parse_args()

    print(f"\n[+] Objetivo configurado -> IP: {args.IPAddress} | Puerto: {args.port}")

    portDiscovery(args.IPAddress, args.port)