import socket

s=socket.socket()
result=s.connect_ex(("127.0.0.1",443))
s.close()
print("port:80","AÇIK" if result== 0 else "KAPALI")
