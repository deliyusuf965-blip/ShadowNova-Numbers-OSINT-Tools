import os
import time
import sys
import phonenumbers
from phonenumbers import geocoder, carrier, timezone, number_type

# Renk Paleti
GREEN = '\033[38;5;82m'
CYAN = '\033[38;5;51m'
WHITE = '\033[38;5;231m'
RED = '\033[38;5;196m'
YELLOW = '\033[38;5;226m'
PURPLE = '\033[38;5;129m'
GRAY = '\033[38;5;244m'
RESET = '\033[0m'

def banner():
    os.system('clear')
    print(f"{PURPLE}")
    print(r"   _____ __  ______    ____  ______ _      ______ _    __ ___ ")
    print(r"  / ___// / / / __ \  / __ \/ __ \ | | /| / / __ \ |  / //   |")
    print(r"  \__ \/ /_/ / /_/ / / / / / / / / | |/ |/ / / / / | / // /| |")
    print(r" ___/ / __  / /_/ / / /_/ / /_/ /  |  /|  / /_/ /| |/ // ___ |")
    print(r"/____/_/ /_/\____/  \____/\____/   |__/|__/\____/ |___//_/  |_|")
    print(f"{WHITE}")
    print(f"       {GRAY}>> {PURPLE}SHADOWNOVA OSINT SYSTEM {GRAY}<<")
    print(f"       {CYAN}Professional Security Tool | By Y4nuexys{RESET}")

def get_language():
    while True:
        banner()
        print(f"\n{WHITE}    [ DİL SEÇME MENÜSÜ / LANGUAGE SELECTION MENU ]")
        print(f"    {PURPLE}──────────────────────────────────────────────")
        print(f"    {WHITE}[ 1 ] {GREEN}Türkçe (Sadece +90 Sorgu)")
        print(f"    {WHITE}[ 2 ] {GREEN}English (Only +1 Scan){RESET}")
        
        choice = input(f"\n{PURPLE}Seçim / Choice > {WHITE}")
        if choice == "1": return "TR"
        elif choice == "2": return "EN"

def analyze_phone(lang):
    while True:
        t = {
            "TR": {
                "prompt": "Sorgulanacak Türk Numarası (+90...): ",
                "exit_note": ">> NOT: Menüye dönmek için '0' yazıp ENTER tuşuna basın.",
                "wait": "[*] Yerel ağa bağlanılıyor...",
                "status": "ANALİZ TAMAMLANDI",
                "valid": "Geçerlilik",
                "country": "Konum / Ülke",
                "carrier": "Operatör",
                "error": "[!] Hata: Geçersiz numara!",
                "limit_err": "[!] ERİŞİM REDDİ: Sadece +90 numara sorgulanabilir!",
                "next_title": "[ SONRAKİ İŞLEM ]",
                "options": ["[ 1 ] Yeni Sorgu", "[ 2 ] Ana Menü", "[ 3 ] Çıkış"],
                "input_label": "Seçiminiz > ",
                "exit_msg": "ShadowNova kapatılıyor..."
            },
            "EN": {
                "prompt": "Target English Number (+1...): ",
                "exit_note": ">> NOTE: Type '0' and press ENTER to return to menu.",
                "wait": "[*] Connecting to global network...",
                "status": "ANALYSIS COMPLETE",
                "valid": "Validity",
                "country": "Location / Country",
                "carrier": "Carrier Info",
                "error": "[!] Error: Invalid number!",
                "limit_err": "[!] ACCESS DENIED: Only +1 numbers allowed!",
                "next_title": "[ NEXT ACTION ]",
                "options": ["[ 1 ] New Scan", "[ 2 ] Main Menu", "[ 3 ] Exit"],
                "input_label": "Action > ",
                "exit_msg": "ShadowNova is shutting down..."
            }
        }[lang]

        banner()
        # Görünürlüğü artırılmış çıkış notu (SARI RENK)
        print(f"\n{YELLOW}{t['exit_note']}{RESET}")
        target = input(f"{CYAN}{t['prompt']}{WHITE}")
        
        if target == "0":
            return "MENU"
        
        if lang == "TR" and not target.startswith("+90"):
            print(f"\n{RED}{t['limit_err']}{RESET}")
            time.sleep(2); continue
        elif lang == "EN" and not target.startswith("+1"):
            print(f"\n{RED}{t['limit_err']}{RESET}")
            time.sleep(2); continue
        
        print(f"{GRAY}{t['wait']}{RESET}")
        time.sleep(1)

        try:
            num_obj = phonenumbers.parse(target)
            if not phonenumbers.is_valid_number(num_obj):
                print(f"\n{RED}{t['error']}{RESET}")
                time.sleep(1.5); continue
                
            region = geocoder.description_for_number(num_obj, lang.lower())
            provider = carrier.name_for_number(num_obj, lang.lower())

            print(f"\n{PURPLE}╔══════════════════════════════════════════════════════════╗")
            print(f"║ {WHITE}📡 {t['status']}")
            print(f"{PURPLE}╠══════════════════════════════════════════════════════════╣")
            print(f"║ {CYAN}● {t['valid']:20}: {WHITE}BAŞARILI / SUCCESS")
            print(f"║ {CYAN}● {t['country']:20}: {WHITE}{region}")
            print(f"║ {CYAN}● {t['carrier']:20}: {WHITE}{provider if provider else '---'}")
            print(f"{PURPLE}╚══════════════════════════════════════════════════════════╝{RESET}")
        except:
            print(f"\n{RED}{t['error']}{RESET}")

        print(f"\n{YELLOW}    {t['next_title']}")
        for opt in t['options']:
            print(f"    {WHITE}{opt}")
        
        choice = input(f"\n{PURPLE}{t['input_label']}{WHITE}")
        if choice == "1": continue
        elif choice == "2": return "MENU"
        elif choice == "3":
            print(f"{RED}\n{t['exit_msg']}{RESET}"); sys.exit()

def main_menu():
    lang = get_language()
    while True:
        banner()
        m = {
            "TR": {
                "title": "ANA MENÜ",
                "opts": ["[ 1 ] Numara Sorgula", "[ 2 ] Dil Değiştir", "[ 3 ] Çıkış"],
                "prompt": "Seçiminiz > ",
                "exit": "Kapatılıyor..."
            },
            "EN": {
                "title": "MAIN MENU",
                "opts": ["[ 1 ] Phone Lookup", "[ 2 ] Change Language", "[ 3 ] Exit"],
                "prompt": "Your Choice > ",
                "exit": "Shutting down..."
            }
        }[lang]

        print(f"\n{WHITE}    [ {m['title']} ]")
        print(f"    {PURPLE}────────────────────────")
        for opt in m['opts']:
            print(f"    {WHITE}{opt}")
        
        cmd = input(f"\n{PURPLE}{m['prompt']}{WHITE}")
        if cmd == "1":
            if analyze_phone(lang) == "MENU": continue
        elif cmd == "2":
            lang = get_language()
        elif cmd == "3":
            print(f"{RED}\n{m['exit']}{RESET}"); break

if __name__ == "__main__":
    try: main_menu()
    except KeyboardInterrupt: print(f"{RED}\n\n[!] Terminated.{RESET}")

