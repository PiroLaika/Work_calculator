import socket
import os

def test_dns_resolution():
    hostname = os.getenv('DB_HOST', 'postgres')
    try:
        ip_address = socket.gethostbyname(hostname)
        print(f"✅ DNS resolution: {hostname} → {ip_address}")
        
        # Проверим несколько связанных имен
        services = ['postgres', 'fastapi_app']
        for service in services:
            try:
                ip = socket.gethostbyname(service)
                print(f"   {service} → {ip}")
            except:
                print(f"   {service} → Not found")
                
        return True
    except socket.gaierror as e:
        print(f"❌ DNS resolution failed: {e}")
        return False

if __name__ == "__main__":
    test_dns_resolution()