import socket
from datetime import datetime

def banner_goster():
    """Programın başında banner göster"""
    print("=" * 50)
    print("PORT SCANNER v1.0")
    print("=" * 50)
    print("Kendi port scanner'imi yaziyorum!")
    print("=" * 50)

def ip_al():
    """Kullanıcıdan IP adresi al"""
    print("\nTaranacak hedefi girin:")
    print("   Ornekler: 127.0.0.1 (kendi bilgisayarin)")
    print("             scanme.nmap.org (test sunucusu)")
    
    hedef = input("\n   Hedef: ").strip()
    
    try:
        ip = socket.gethostbyname(hedef)
        print(f"OK - IP cozumlendi: {ip}")
        return ip
    except:
        print("HATA: Gecersiz IP/hostname!")
        return None

def port_araligini_al():
    """Kullanıcıdan port aralığı al"""
    print("\nTarama modunu secin:")
    print("   1. Hizli tarama (10 yaygin port)")
    print("   2. Standart tarama (100 port)")
    print("   3. Ozel aralik (orn: 1-100)")
    
    secim = input("\n   Secim (1/2/3): ").strip()
    
    if secim == "1":
        return [21, 22, 23, 80, 443, 3306, 3389, 8080, 8443, 9090]
    elif secim == "2":
        return list(range(1, 101))
    elif secim == "3":
        aralik = input("   Port araligi (orn: 1-100): ").strip()
        try:
            baslangic, bitis = map(int, aralik.split('-'))
            return list(range(baslangic, bitis + 1))
        except:
            print("Gecersiz aralik! Varsayilan kullaniliyor.")
            return [21, 22, 80, 443, 3306, 8080, 8443, 3389, 9090, 9091]
    else:
        print("Gecersiz secim! Varsayilan kullaniliyor.")
        return [21, 22, 80, 443, 3306, 8080, 8443, 3389, 9090, 9091]

def port_tara(ip, port):
    """Tek bir portu tara"""
    try:
        s = socket.socket()
        socket.setdefaulttimeout(1)
        result = s.connect_ex((ip, port))
        s.close()
        return result == 0
    except:
        return False

# =====================================================
# PROGRAM BURADAN BASLAR
# =====================================================

# Banner göster
banner_goster()

# IP al
hedef_ip = ip_al()
if hedef_ip is None:
    print("Program sonlandirildi.")
    exit()

# Port aralığını al
portlar = port_araligini_al()
print(f"OK - {len(portlar)} port taranacak")

# Taramayı başlat
print("\n" + "=" * 50)
print("Tarama Basliyor...")
print("=" * 50)

baslangic_zamani = datetime.now()
acik_portlar = []

for port in portlar:
    print(f"Port {port:5d} taranıyor...", end=" ")
    
    if port_tara(hedef_ip, port):
        print("ACIK")
        acik_portlar.append(port)
    else:
        print("X")

# Sonuçlar
bitis_zamani = datetime.now()
sure = (bitis_zamani - baslangic_zamani).total_seconds()

print("\n" + "=" * 50)
print("TARAMA SONUCLARI")
print("=" * 50)
print(f"Hedef: {hedef_ip}")
print(f"Sure: {sure:.2f} saniye")
print(f"Taranan: {len(portlar)} port")
print(f"Acik: {len(acik_portlar)} port")

if acik_portlar:
    print(f"\nAcik portlar: {acik_portlar}")
else:
    print("\nHic acik port bulunamadi")

print("=" * 50)
print("Tarama tamamlandi!")