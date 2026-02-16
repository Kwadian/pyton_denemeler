import socket

portlar=[21,22,80,443,3306,8080]
print("port kontrolü başlıyor...")
print("-"*30)


for port in portlar:
    s=socket.socket()
    result=s.connect_ex(("127.0.0.1",port))
    s.close()
    
    durum="AÇIK"if result==0 else "KAPALI"
    print(f"Port {port:5d}-{durum}")
    
    print("-"*30)
    print("tarama tamamlandı")