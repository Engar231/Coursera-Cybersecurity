import time
import requests
# Immaginiamo che questo sia il nostro database temporaneo degli errori
failed_attempts = {}
THRESHOLD = 5  # Limite di tentativi falliti

def monitor_logs(line): #Fasullo
    # Esempio di riga log: "2026-03-17 10:00:01 - IP: 1.2.3.4 - Status: Failed"
    if "Failed" in line:
        # Estraiamo l'IP (molto semplificato)
        ip = line.split("IP: ")[1].split(" -")[0]
        
        # Aumentiamo il conteggio per quell'IP
        failed_attempts[ip] = failed_attempts.get(ip, 0) + 1
        
        # Se supera la soglia, scatta l'allarme
        if failed_attempts[ip] >= THRESHOLD:
            print(f"⚠️ ALLERTA SICUREZZA: Brute Force rilevato dall'IP {ip}!")
            # Qui potresti aggiungere il codice per inviare un messaggio Telegram

# Simuliamo la lettura di un file
mock_log_lines = [
    "IP: 192.168.1.1 - Status: Failed",
    "IP: 192.168.1.1 - Status: Failed",
    "IP: 192.168.1.1 - Status: Failed",
    "IP: 192.168.1.1 - Status: Failed",
    "IP: 192.168.1.1 - Status: Failed", # Quinta volta!
]

for log in mock_log_lines:
    monitor_logs(log)
    time.sleep(0.5)

def watch_log_file(filename): #Tempo reale
    with open(filename, "r") as f:
        # Vai alla fine del file così non leggi i log vecchi
        f.seek(0, 2) 
        
        print(f"🕵️ Monitoraggio di {filename} avviato...")
        
        while True:
            line = f.readline()
            if not line:
                time.sleep(0.1) # Aspetta un attimo se non c'è una nuova riga
                continue
            
            # Qui inseriremo la logica di controllo (es. se c'è "Failed")
            print(f"Nuova riga rilevata: {line.strip()}")
            if "Failed" in line:
                # Chiama la funzione per Telegram che abbiamo creato prima!
                print("⚠️ Trovato un fallimento!")

def send_telegram_alert(message): #@Telefgram
    token = "IL_TUO_API_TOKEN_QUI"
    chat_id = "IL_TUO_CHAT_ID_QUI"
    url = f"https://api.telegram.org/bot{AAHD1B-VSIRBRnRt5N1wSA01wUL07EQqjtk}/sendMessage"
    
    payload = {
        "chat_id": chat_id,
        "text": f"🚨 ALERT SICUREZZA 🚨\n\n{message}"
    }
    
    try:
        response = requests.post(url, data=payload)
        if response.status_code == 200:
            print("Notifica inviata con successo su Telegram!")
        else:
            print("Errore nell'invio della notifica.")
    except Exception as e:
        print(f"Errore di rete: {e}")

# Esempio di utilizzo:
ip_sospetto = "192.168.1.105"
send_telegram_alert(f"Rilevato attacco Brute Force dall'IP: {ip_sospetto}")