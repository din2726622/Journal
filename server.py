#!/usr/bin/env python3
"""
HTTP-server för Oljieavskiljare Journal
Gör programmet tillgängligt för andra enheter på nätverket
"""

import http.server
import socketserver
import socket
import webbrowser
import os
import sys
import json
from pathlib import Path
from urllib.parse import parse_qs, urlparse
import datetime

class OilSeparatorHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Lägg till CORS-headers för att tillåta åtkomst från andra enheter
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def do_POST(self):
        """Hantera POST-requests för att spara journal-poster"""
        if self.path == '/api/save-entry':
            try:
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)
                data = json.loads(post_data.decode('utf-8'))
                
                # Spara data till fil
                self.save_journal_entry(data)
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = json.dumps({"status": "success", "message": "Journal-post sparad"})
                self.wfile.write(response.encode())
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = json.dumps({"status": "error", "message": str(e)})
                self.wfile.write(response.encode())
        
        elif self.path == '/api/get-entries':
            try:
                entries = self.load_journal_entries()
                
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = json.dumps(entries)
                self.wfile.write(response.encode())
                
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                response = json.dumps({"status": "error", "message": str(e)})
                self.wfile.write(response.encode())
        else:
            super().do_POST()
    
    def save_journal_entry(self, data):
        """Spara journal-post till JSON-fil"""
        data_dir = Path("data")
        data_dir.mkdir(exist_ok=True)
        
        journal_file = data_dir / "journal_entries.json"
        
        # Läs befintliga poster
        entries = []
        if journal_file.exists():
            with open(journal_file, 'r', encoding='utf-8') as f:
                entries = json.load(f)
        
        # Lägg till tidsstämpel och ID
        data['timestamp'] = datetime.datetime.now().isoformat()
        data['id'] = len(entries) + 1
        
        entries.append(data)
        
        # Spara tillbaka
        with open(journal_file, 'w', encoding='utf-8') as f:
            json.dump(entries, f, ensure_ascii=False, indent=2)
    
    def load_journal_entries(self):
        """Ladda alla journal-poster"""
        data_dir = Path("data")
        journal_file = data_dir / "journal_entries.json"
        
        if journal_file.exists():
            with open(journal_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []

def get_local_ip():
    """Hämta lokal IP-adress för att andra enheter kan ansluta"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except Exception:
        return "127.0.0.1"

def main():
    # Ändra till mappen som innehåller HTML-filerna
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Kontrollera att index.html finns
    if not os.path.exists("index.html"):
        print("❌ Fel: index.html hittades inte!")
        print("Se till att du kör servern från rätt mapp.")
        sys.exit(1)
    
    PORT = 8000
    local_ip = get_local_ip()
    
    # Skapa server
    with socketserver.TCPServer(("", PORT), OilSeparatorHandler) as httpd:
        print("🛢️  Oljieavskiljare Journal Server")
        print("=" * 50)
        print(f"📍 Lokal adress: http://localhost:{PORT}")
        print(f"🌐 Nätverksadress: http://{local_ip}:{PORT}")
        print("=" * 50)
        print("📱 Andra enheter på samma nätverk kan använda nätverksadressen")
        print("🔄 Server körs... Tryck Ctrl+C för att stoppa")
        print()
        
        # Öppna webbläsare automatiskt
        try:
            webbrowser.open(f"http://localhost:{PORT}")
        except:
            pass
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Server stoppad")

if __name__ == "__main__":
    main()