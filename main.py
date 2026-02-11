import os
import sys
import winreg
import subprocess


def yama_kontrol():
    try:
        kb_id = "KB5048614"
        cmd = f"get-hotfix | where-object {{$_.HotFixID -eq '{kb_id}'}}"
        result = subprocess.run(["powershell", "-Command", cmd], capture_output=True, text=True)
        return kb_id in result.stdout
    except:
        return False


def registry_test():
    path = r"SYSTEM\CurrentControlSet\Services\TermService"
    test_key_name = "Pentest_Check"
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path, 0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(key, test_key_name, 0, winreg.REG_SZ, "Vulnerable")
        winreg.DeleteValue(key, test_key_name)
        winreg.CloseKey(key)
        return True
    except:
        return False


def main():
    print("=" * 50)
    print("CVE-2026-21533 - RDP EOP SCANNER")
    print("=" * 50)

    is_patched = yama_kontrol()
    can_write = registry_test()

    if is_patched:
        print("[+] SISTEM GUNCEL: KB5048614 yuklu.")
    else:
        print("[-] KRITIK: Yama bulunamadi!")

    if can_write:
        print("\n[!!!] ZAAFIYET TESPIT EDILDI [!!!]")
        print("[*] Dusuk yetkili kullanici ile kritik kayit defterine yazilabildi.")
        print("[*] SYSTEM yetkisine yukselmek mumkun olabilir.")
    else:
        print("\n[+] GUVENLI: Kayit defteri izinleri siki.")

    print("=" * 50)
    input("Cikmak icin Enter'a basin...")


if __name__ == "__main__":
    main()