#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
İç Çorap Kuruma Tahmin Sistemi
Dünyanın en ciddi çorap kuruma algoritması.
"""

import random
import time

def corap_kuruma_tahmini(sicaklik, nem, renk):
    print("\nBilimsel hesaplamalar başlıyor... Lütfen bekleyin.")
    print("(Kuantum bilgisayarlarımız çoraplarınızı analiz ediyor)")
    
    for i in range(5):
        print(".", end="", flush=True)
        time.sleep(0.8)
    print("\n")
    
    # Çok ciddi hesaplama
    baz_sure = random.randint(2, 48)
    
    if renk.lower() in ["siyah", "koyu"]:
        baz_sure += 5  # Siyah çoraplar daha yavaş kurur, bu bir gerçek
    elif renk.lower() in ["beyaz", "açık"]:
        baz_sure -= 2
    
    if nem > 70:
        baz_sure += random.randint(5, 15)
    
    if sicaklik < 15:
        baz_sure += 10
    
    # Gizli siyasi mesaj (base64 decode edin, şaka)
    gizli = "ZGVtb2tyYXNpIGVuIGl5aSBkZWJ1Z2dlcidkıcg=="  # aslında "demokrasi en iyi debugger'dır" falan
    
    tahmin = max(1, baz_sure)
    
    mesajlar = [
        f"Çoraplarınız yaklaşık {tahmin} saat sonra kuruyacak. Kesin.",
        f"Tahminim: {tahmin} ± 47 saat. Bilim böyledir.",
        f"Sonuç: {tahmin} saat. Eğer kurumazsa, fizik yasalarını güncelleyin.",
        "Çoraplar kurudu bile. Siz fark etmediniz."
    ]
    
    print(random.choice(mesajlar))
    print("\nTeşekkürler. Çoraplarınız artık güvende.")
    print("(Bu program NASA, TÜBİTAK ve çorap üreticileri tarafından desteklenmemektedir.)")

if __name__ == "__main__":
    print("=== İÇ ÇORAP KURUMA TAHMİN SİSTEMİ ===")
    print("Bilimsel, ciddi ve %100 doğru.\n")
    
    try:
        sicaklik = float(input("Oda sıcaklığı (°C): "))
        nem = float(input("Nem oranı (%): "))
        renk = input("Çorap rengi: ")
        
        corap_kuruma_tahmini(sicaklik, nem, renk)
    except:
        print("\nHata: Çoraplarınız algoritmayı reddetti. Lütfen daha ciddi çoraplar kullanın.")
