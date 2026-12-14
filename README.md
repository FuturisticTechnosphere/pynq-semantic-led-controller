# PYNQ-Z1 Semantic LED Controller

Controllo dei LED fisici (`LD0`–`LD3`) di una scheda **Xilinx PYNQ-Z1/Z2** tramite comandi in linguaggio naturale, basato su un'architettura disaccoppiata tra inferenza semantica su Host PC e attuazione deterministica su SoC Zynq-7000.

## Architettura del Sistema

1. **Host PC (Livello Cognitivo):**
   - Esegue in locale il modello di embedding `BAAI/bge-small-en-v1.5` (Hugging Face / ONNX Runtime via `fastembed`) senza dipendenze cloud o API esterne.
   - Calcola la similarità coseno tra il prompt testuale dell'utente e un set di intenti predefiniti, mappando il comando in una maschera binaria a 4 bit (`0..15`).
   - Invia la maschera al nodo embedded tramite richiesta HTTP `GET` su rete Ethernet punto-punto (`192.168.2.1` $\rightarrow$ `192.168.2.99:8080`).

2. **PYNQ-Z1/Z2 (Livello Attuazione Deterministica):**
   - Un micro-server HTTP (`pynq_board/led_server.py`) in esecuzione su Linux ARM Cortex-A9 riceve l'intero, applica una validazione bitwise (`val & 0xF`) e pilota direttamente il registro AXI GPIO dei LED tramite `BaseOverlay("base.bit")`.

## Struttura del Repository

- `pynq_board/led_server.py` — Server HTTP da eseguire sulla scheda PYNQ.
- `host_pc/hf_pynq.py` — Client CLI da eseguire sul PC host per la classificazione semantica dei comandi.
- `host_pc/requirements.txt` — Dipendenze Python per l'host PC.

## Avvio Rapido

### 1. Sulla scheda PYNQ
```bash
python3 pynq_board/led_server.py
