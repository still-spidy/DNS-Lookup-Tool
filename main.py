import socket

query = input("DO you want to use " \
"1 for Forward Lookup or " \
"2 for Reverse lookup: ").lower().strip()

if query in ("1","fwd"):
    try:
        target = input("Enter domain name: ")
        print("Fetching IP Address....")
        ip = socket.gethostbyname(target)
        print("========================\n" \
"DNS Lookup Result\n"
"========================\n"
f"Domain Name   : {target}\n"
f"IPV4     : {ip}\n"
"========================\n")
    except socket.gaierror as e:
        print(f"Error:{e}")


elif query in ("2","rev"):
    try:
        ip_address = input("Enter IP Address: ")
        print("Fetching Domain Name....")
        hostname = socket.gethostbyaddr(ip_address)
        print("======================== \n" 
"DNS Lookup Result\n"
"========================\n"
f"IPV4   : {ip_address}\n"
f"Domain Name     : {hostname[0]}\n"
"======================== \n")
    except (socket.gaierror,socket.herror) as e:
        print("No PTR record found for this IP.")
        

elif query.strip()=="":
    print("Quitting....")
    print("Bye....")

else:
    print("Invalid choice")    