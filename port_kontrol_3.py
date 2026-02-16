import socket
def port_kontrol_et (ip,port):
    try:
        s=socket.socket()
        socket.setdefaulttimeout(1)
        result=s.connect_ex((ip,port))
        s.close()
        return result==0
    except:
        return False
print("Port Kontrol Programı\n")
hedef="127.0.0.1"
test_portlari=[21,22,80,443,3306,8080]
print(f"hedef:{hedef}")
print("-"*40)
for port in test_portlari:
    if port_kontrol_et(hedef,port):
        print(f"Port{port:5d}- AÇIK")
    else:
        print(f"Port{port:5d}- KAPALI")
print("-"*40)        
    