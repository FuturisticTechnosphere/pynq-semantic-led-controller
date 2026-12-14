from http.server import BaseHTTPRequestHandler, HTTPServer
from pynq.overlays.base import BaseOverlay

print("Caricamento overlay FPGA...")
base = BaseOverlay("base.bit")
base.leds.write(0, 0xF)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            # Estrae il numero dall'URL (es. /5 -> 5 -> 0b0101)
            val = int(self.path.strip("/")) & 0xF
            base.leds.write(val, 0xF)
            print(f"Comando ricevuto -> Maschera: {val} ({val:04b})")
            self.send_response(200)
            self.end_headers()
            self.wfile.write(f"OK: {val:04b}\n".encode())
        except ValueError:
            self.send_response(400)
            self.end_headers()

    def log_message(self, format, *args):
        pass  # Silenzia i log HTTP standard per tenere pulito il terminale

if __name__ == "__main__":
    print("Server LED pronto su http://192.168.2.99:8080 (usa Ctrl+\\ per uscire)")
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()