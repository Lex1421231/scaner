import os
import subprocess
import re

def android_scan():
    print("📱 WiFi Scanner для Android")
    print("=" * 40)
    
    # Получаем сетевую информацию
    try:
        result = subprocess.run(['ip', 'addr'], capture_output=True, text=True)
        print("Сетевые интерфейсы:")
        print(result.stdout)
    except:
        print("Не удалось получить сетевую информацию")
    
    # Пробуем разные команды
    commands = [
        ['arp', '-a'],
        ['ip', 'neighbor', 'show'],
        ['netstat', '-rn']
    ]
    
    for cmd in commands:
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode == 0:
                print(f"\nРезультат {cmd}:")
                print(result.stdout)
        except:
            continue

if __name__ == "__main__":
    android_scan()