import asyncio
import asyncpg
import os
import socket

async def test_connection():
    try:
        print("🔍 Testing DNS resolution...")
        hostname = os.getenv('DB_HOST', 'postgres')
        ip_address = socket.gethostbyname(hostname)
        print(f"✅ DNS: {hostname} → {ip_address}")
        
        print("🔌 Testing PostgreSQL connection...")
        conn = await asyncpg.connect(
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD'),
            database=os.getenv('DB_NAME'),
            host=hostname,
            port=os.getenv('DB_PORT')
        )
        print('✅ SUCCESS: Connected to PostgreSQL!')
        print(f'   Host: {hostname} ({ip_address})')
        print(f'   Database: {os.getenv("DB_NAME")}')
        print(f'   User: {os.getenv("DB_USER")}')
        
        # Проверим версию PostgreSQL
        version = await conn.fetchval('SELECT version()')
        print(f'   PostgreSQL version: {version.split(",")[0]}')
        
        await conn.close()
        return True
        
    except Exception as e:
        print(f'❌ ERROR: {e}')
        return False

if __name__ == "__main__":
    print("🚀 Starting connection test...")
    result = asyncio.run(test_connection())
    exit(0 if result else 1)