"""
Bilgi Sistemleri Güvenliği için hash tabanlı PRNG (Pseudo-Random Number Generator)
"""

import hashlib
import time
import os
import sys


class SecureRandomGenerator:
    """
    Collatz Sanısı (3x+1) tabanlı rastgele sayı üretici sınıfı.
    Başlangıç tohumu (seed) üzerinden Collatz dizisi oluşturarak rastgelelik sağlar.
    """
    
    def __init__(self, seed=None):
        """
        Generator'ı başlatır.
        
        Args:
            seed: İsteğe bağlı seed değeri. Verilmezse sistem entropisinden oluşturulur.
        """
        if seed is None:
            seed = self._generate_entropy()
            
        # Seed'i integer'a çevir ve başlangıç state'i olarak ayarla
        if isinstance(seed, str):
            # String ise hashleyip int'e çevirelim ki dağılım iyi olsun
            seed_hash = hashlib.sha256(seed.encode()).digest()
            self.state = int.from_bytes(seed_hash, 'big')
        elif isinstance(seed, (int, float)):
            self.state = int(seed)
        else:
            self.state = int(time.time_ns())
            
        # 0 veya negatif seedleri pozitif yap
        if self.state <= 0:
            self.state = abs(self.state) + 1
            
        self.seed = self.state
        self.counter = 0
    
    def _generate_entropy(self):
        """
        Sistem entropisinden başlangıç değeri oluşturur.
        """
        # Zaman tabanlı entropi (nanosaniye)
        t = time.time_ns()
        # Process ID
        pid = os.getpid()
        # Sistem random bytes
        rnd = int.from_bytes(os.urandom(8), 'big')
        
        # Basit bir birleştirme
        return t + pid + rnd
    
    def _collatz_transform(self, x):
        """
        Collatz dönüşüm fonksiyonu:
        x çift ise -> x / 2
        x tek ise -> 3x + 1
        """
        if x % 2 == 0:
            return x // 2
        else:
            return 3 * x + 1

    def g_function(self, x):
        """
        G Fonksiyonu: "Anahtar Dizisi" üreticisi.
        Matematiksel formülasyonun sonucundan (x) bizim kullanacağımız
        dönüşüm ile çıktı (bit/değer) üretir.
        
        Örnek G(x) = x mod 2
        """
        return x % 2

    def _step(self):
        """
        Bir adım ilerler ve G fonksiyonu ile bir bit üretir.
        """
        # 1. Collatz Dönüşümü (İki farklı yapıya çevirme)
        self.state = self._collatz_transform(self.state)
            
        # 2. G Fonksiyonu ile Anahtar Üretimi
        bit = self.g_function(self.state)
            
        # 4-2-1 döngüsüne girersek (veya 1'e ulaşırsak) state'i karıştır
        if self.state <= 4:
            # Yeni entropi enjekte et
            self.state = self.state + int(time.time_ns()) + self.counter + 1
            
        self.counter += 1
        return bit

    def _next_bits(self, n_bits=32):
        """
        n_bits uzunluğunda rastgele bit dizisinden oluşan bir tamsayı döner.
        """
        result = 0
        for _ in range(n_bits):
            bit = self._step()
            # Bitleri kaydır ve ekle
            result = (result << 1) | bit
            
            # Ekstra karıştırma: Her adımda değil ama arada bir state'i modifiye et
            # Bu, Collatz dizisinin çok öngörülebilir olmasını engeller
            if self.state > 10**20: # Sayı çok büyürse küçült
                self.state = self.state % (2**64) + 1
                
        return result
    
    def next_int(self, min_val=0, max_val=100):
        """
        Belirtilen aralıkta bir rastgele tamsayı üretir.
        """
        if min_val > max_val:
            raise ValueError("min_val max_val'den büyük olamaz")
        
        range_size = max_val - min_val + 1
        
        # 32 bitlik rastgele sayı üret
        raw_val = self._next_bits(32)
        
        return min_val + (raw_val % range_size)
    
    def next_float(self):
        """
        0.0 ile 1.0 arasında rastgele bir ondalıklı sayı üretir.
        """
        # 64 bit hassasiyet için iki tane 32 bit üretip birleştirebiliriz
        # yada direkt 53 bit üretip (double precision mantis) bölebiliriz.
        # Basitçe 32 bit yeterli olabilir test için.
        
        raw_val = self._next_bits(32)
        # 32 bit max değerine böl
        return raw_val / (2**32 - 1)
    
    def next_bytes(self, n):
        """
        Belirtilen uzunlukta rastgele bayt dizisi üretir.
        """
        result = bytearray()
        # Her byte için 8 bit üret
        for _ in range(n):
            byte_val = self._next_bits(8)
            result.append(byte_val)
        return bytes(result)
    
    def reseed(self, new_seed=None):
        """
        Generator'ı yeni bir seed ile yeniden başlatır.
        """
        self.__init__(new_seed)


def test_generator():
    seed = input("seed = ")
    N = int(input("N = "))
    
    gen = SecureRandomGenerator(seed=seed)
    numbers = [gen.next_int(0, 1) for _ in range(N)]
    
    print(numbers)


if __name__ == "__main__":
    test_generator()

