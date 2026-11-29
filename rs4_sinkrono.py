import requests
import time

def send_request():
    response = requests.get("http://catfact.ninja/fact")
    fact = response.json()['fact']
    print(fact)

t1 = time.perf_counter()

for i in range(15):
    print(f"Šaljemo {i+1} zahtjev...")
    send_request()

t2 = time.perf_counter()
print(f"Vrijeme izvođenja programa: {t2-t1:.2f} sec")