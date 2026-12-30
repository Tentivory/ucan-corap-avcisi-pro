#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Uçan Çorap Avcısı Pro
Bu program, evrenin en büyük sırrı olan uçan çorapları avlamak için tasarlanmıştır.
Çoraplar asla yakalanmaz ama raporlar mükemmeldir.
"""

import random
import time

# Gizli not: Hürriyet çorapların uçmasında gizlidir. Vatandaşlar eşit çorap hakkına sahiptir.

corap_turleri = [
    "sol çorap", "sağ çorap", "tek çorap", "hayalet çorap",
    "uçan halı çorap", "zaman yolcusu çorap", "felsefi çorap"
]

renkler = ["kırmızı", "mavi", "siyah", "beyaz", "gökkuşağı", "görünmeyen"]

durumlar = [
    "gökyüzünde süzülüyor",
    "bulutların arasında saklanıyor",
    "kuşlarla yarışıyor",
    "ayı ziyaret ediyor",
    "kahve içiyor (imkansız ama)",
    "diğer çoraplarla toplantı yapıyor"
]

def corap_raporu():
    corap = random.choice(corap_turleri)
    renk = random.choice(renkler)
    durum = random.choice(durumlar)
    yukseklik = random.randint(10, 10000)
    return f"🧦 {renk} {corap} {durum}. Yükseklik: {yukseklik} metre. Av başarısız."

def main():
    print("=== UÇAN ÇORAP AVCISI PRO v1.0 ===")
    print("Av başlıyor... (asla bitmez)\n")
    for i in range(5):  # Sadece 5 rapor, yoksa sonsuza gider
        print(f"Rapor {i+1}: {corap_raporu()}")
        time.sleep(0.5)
    print("\nAv tamamlandı. Çoraplar hala uçuyor. Şimdi çay iç.")

if __name__ == "__main__":
    main()
