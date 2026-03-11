import os
import sys
import time
import yt_dlp
import platform
import shutil
import subprocess
from colorama import Fore, Style, init

if platform.system() == "Windows":
    import msvcrt
    def getch(): return msvcrt.getch()
else:
    import tty
    import termios
    def getch():
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return ch.encode()

init(autoreset=True)

LANGS = {
    "TR": {
        "prompt": ">> Şarkı adı (Çıkış için 'exit'): ",
        "searching": ">> YouTube üzerinde aranıyor...",
        "title": "--- ŞARKI SEÇİMİ ---",
        "preparing": ">> İndiriliyor, lütfen bekleyin...",
        "footer": " [↑/↓] Seçim | [ENTER] Onay",
        "wait": "Devam etmek için bir tuşa basın...",
        "exit_opt": "❌ ÇIKIŞ YAP",
        "not_found": "!! Şarkı bulunamadı!"
    },
    "EN": {
        "prompt": ">> Song name (Type 'exit' to quit): ",
        "searching": ">> Searching on YouTube...",
        "title": "--- SONG SELECTION ---",
        "preparing": ">> Downloading, please wait...",
        "footer": " [↑/↓] Select | [ENTER] Confirm",
        "wait": "Press any key to continue...",
        "exit_opt": "❌ EXIT",
        "not_found": "!! Song not found!"
    }
}

def check_ffmpeg(lang_code):
    msgs = {
        "TR": {"err": "!! FFmpeg sisteminizde bulunamadı.", "ask": "Otomatik kurulmasını ister misiniz? (e/h): ", "ok": "Kurulum başarılı! Yeniden başlatın.", "fail": "Otomatik kurulum başarısız."},
        "EN": {"err": "!! FFmpeg could not be found.", "ask": "Would you like to install it automatically? (y/n): ", "ok": "Installation successful! Restart the program.", "fail": "Automatic installation failed."}
    }
    m = msgs[lang_code]
    if shutil.which("ffmpeg") is None:
        print(f"{Fore.RED}{m['err']}")
        if input(f"{Fore.YELLOW}{m['ask']}").lower() in ['e', 'y']:
            try:
                if platform.system() == "Windows": subprocess.run(["winget", "install", "Gyan.FFmpeg"], check=True)
                elif platform.system() == "Linux": subprocess.run(["sudo", "apt", "update"], check=True); subprocess.run(["sudo", "apt", "install", "-y", "ffmpeg"], check=True)
                print(f"{Fore.GREEN}{m['ok']}"); input(); return False
            except: print(f"{Fore.RED}{m['fail']}")
        return False
    return True

def clear(): os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    print(f"""
{Fore.LIGHTMAGENTA_EX}███████╗███╗   ███╗██████╗ ██╗   ██╗
██╔════╝████╗ ████║██╔══██╗╚██╗ ██╔╝
█████╗  ██╔████╔██║██████╔╝ ╚████╔╝ 
██╔══╝  ██║╚██╔╝██║██╔══██╗  ╚██╔╝  
███████╗██║ ╚═╝ ██║██║  ██║   ██║   
╚══════╝╚═╝     ╚═╝╚═╝  ╚═╝   ╚═╝   
        {Fore.MAGENTA}Github emryboi :3
    """)

def anime_success():
    clear()
    print(f"""
{Fore.GREEN} ----------------------------
 |  DOWNLOAD COMPLETE!  ✓   |
 ----------------------------
{Fore.LIGHTMAGENTA_EX}      ^---^
     ( o o )   EMRY DONE.
      > ^ <
     /     \\
    /       \\
    """)

def select_language():
    options = [("🇹🇷 Türkçe", "TR"), ("🇺🇸 English", "EN")]
    selected_index = 0
    while True:
        clear()
        print_banner()
        print(f"{Fore.YELLOW}  SELECT LANGUAGE / DİL SEÇİMİ\n")
        for i, (label, code) in enumerate(options):
            print(f"{Fore.GREEN + '> ' if i == selected_index else '   '}{label}")
        key = getch()
        if key == b'\r':
            return options[selected_index][1]
        if platform.system() == "Windows" and key == b'\xe0':
            key = getch()
            if key == b'H': selected_index = (selected_index - 1) % len(options)
            elif key == b'P': selected_index = (selected_index + 1) % len(options)
        elif platform.system() != "Windows" and key == b'\x1b':
            key2 = getch()
            if key2 == b'[':
                key3 = getch()
                if key3 == b'A': selected_index = (selected_index - 1) % len(options)
                elif key3 == b'B': selected_index = (selected_index + 1) % len(options)

def interactive_menu(options, lang_code):
    selected_index = 0
    l = LANGS[lang_code]
    menu_items = options + [{"title": l['exit_opt'], "url": "EXIT"}]
    while True:
        clear()
        print_banner()
        print(f"{Fore.YELLOW}{l['title']}\n")
        for i, item in enumerate(menu_items):
            print(f"{Fore.GREEN + '> ' if i == selected_index else '   '}{Fore.RESET + (Fore.RED if item['url'] == 'EXIT' else Fore.WHITE)}{item['title']}")
        print(f"\n{Fore.LIGHTBLACK_EX}{l['footer']}")
        key = getch()
        if key == b'\r': return menu_items[selected_index]
        if platform.system() == "Windows" and key == b'\xe0':
            key = getch()
            if key == b'H': selected_index = (selected_index - 1) % len(menu_items)
            elif key == b'P': selected_index = (selected_index + 1) % len(menu_items)
        elif platform.system() != "Windows" and key == b'\x1b':
            key2 = getch()
            if key2 == b'[':
                key3 = getch()
                if key3 == b'A': selected_index = (selected_index - 1) % len(menu_items)
                elif key3 == b'B': selected_index = (selected_index + 1) % len(menu_items)

def main():
    lang = select_language()
    if not check_ffmpeg(lang): return
    l = LANGS[lang]
    while True:
        clear(); print_banner()
        query = input(f"{Fore.YELLOW}{l['prompt']}")
        if query.lower() == 'exit': break
        if not query: continue
        print(f"{Fore.CYAN}{l['searching']}")
        ydl_opts = {'quiet': True, 'no_warnings': True, 'ignoreerrors': True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            results = ydl.extract_info(f"ytsearch5:{query}", download=False).get('entries', [])
        if not results: print(f"{Fore.RED}{l['not_found']}"); time.sleep(1); continue
        selected = interactive_menu([{'title': r['title'], 'url': r['webpage_url']} for r in results], lang)
        if selected['url'] == "EXIT": break
        print(f"{Fore.CYAN}{l['preparing']}")
        ydl_opts_dl = {
            'format': 'bestaudio/best',
            'outtmpl': os.path.join(os.path.expanduser('~'), 'Downloads', '%(title)s.%(ext)s'),
            'postprocessors': [{'key': 'FFmpegExtractAudio','preferredcodec': 'mp3','preferredquality': '128'}],
            'quiet': True, 'no_warnings': True, 'noprogress': True
        }
        try:
            with yt_dlp.YoutubeDL(ydl_opts_dl) as ydl: ydl.download([selected['url']])
            anime_success(); input(f"{Fore.CYAN}{l['wait']}")
        except: time.sleep(1)

if __name__ == "__main__":
    main()