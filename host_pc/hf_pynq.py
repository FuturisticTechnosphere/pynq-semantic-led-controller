import numpy as np
import requests
from fastembed import TextEmbedding

PYNQ_URL = "http://192.168.2.99:8080"
print("Caricamento modello Hugging Face ONNX (~45 MB)...")
model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")

AZIONI = {
    "turn on all four lights": 0b1111,
    "turn off all lights": 0b0000,
    "turn on only the first led": 0b0001,
    "turn off only the first led": 0b1110,
    "turn on even leds": 0b0101,
    "turn on odd leds": 0b1010,
    "turn on outer leds": 0b1001,
    "turn on middle leds": 0b0110,
}
frasi = list(AZIONI.keys())
emb_azioni = list(model.embed(frasi))

while True:
    cmd = input("\nTu (in inglese) > ").strip()
    if cmd.lower() in ("esci", "quit", "exit"):
        break
    emb_cmd = list(model.embed([cmd]))[0]
    scores = [np.dot(emb_cmd, a) for a in emb_azioni]
    idx = int(np.argmax(scores))
    maschera = AZIONI[frasi[idx]]
    r = requests.get(f"{PYNQ_URL}/{maschera}", timeout=2)
    print(f"Match: '{frasi[idx]}' ({scores[idx]:.2f}) -> 0b{maschera:04b} | PYNQ -> {r.text.strip()}")