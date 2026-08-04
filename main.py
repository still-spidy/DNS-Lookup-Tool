import socket
import ipaddress

def dns_lookup(target):
    print("Fetching Details....")
    try:
        version = ipaddress.ip_address(target).version
        if version==4:
            hostname_IPV4 = socket.gethostbyaddr(target)
            print("======================== \n" 
    "DNS Lookup Result\n"
    "========================\n"
    f"IPV4  : {target}\n"
    f"Domain Name     : {hostname_IPV4[0]}\n"
    "======================== \n")
        elif version==6:
            hostname_IPV6 = socket.gethostbyaddr(target)
            print("======================== \n" 
    "DNS Lookup Result\n"
    "========================\n"
    f"IPV6   : {target}\n"
    f"Domain Name     : {hostname_IPV6[0]}\n"
    "======================== \n")
            
    except ValueError:
        try:
            ip = socket.gethostbyname(target)
            print("======================== \n" 
    "DNS Lookup Result\n"
    "========================\n"
    f"Domain Name   : {target}\n"
    f"IPV4     : {ip}\n"
    "======================== \n")
        except socket.gaierror as e:
            print(f"Invalid domain name.")

    except (socket.gaierror,socket.herror) as e:
        print(f"No PTR record found for this IP.")

hostname = input("Enter target: ").strip()
dns_lookup(hostname)
