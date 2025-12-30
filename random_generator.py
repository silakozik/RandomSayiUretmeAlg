"""
Bilgi Sistemleri Güvenliği için hash tabanlı PRNG (Pseudo-Random Number Generator)
"""

import hashlib
import time
import os
import sys


class SecureRandomGenerator:
    """
    Güvenli rastgele sayı üretici sınıfı.
    Seed (tohum) değerinden SHA-256 hash fonksiyonu kullanarak rastgele sayılar üretir.
    """
    
    def __init__(self, seed=None):
        """
        Generator'ı başlatır.
        
        Args:
            seed: İsteğe bağlı seed değeri. Verilmezse sistem entropisinden oluşturulur.
        """
        if seed is None:
            seed = self._generate_entropy()
        self.seed = seed
        self.counter = 0
        self.state = hashlib.sha256(str(seed).encode()).digest()
    
    def _generate_entropy(self):
        """
        Sistem entropisinden seed oluşturur.
        """
        # Zaman tabanlı entropi
        time_entropy = str(time.time_ns())
        
        # Process ID entropisi
        pid_entropy = str(os.getpid())
        
        # Sistem rastgele baytları
        random_bytes = os.urandom(16)
        random_entropy = random_bytes.hex()
        
        # Hepsini birleştir
        combined = f"{time_entropy}{pid_entropy}{random_entropy}"
        
        return combined
    
    def _next_hash(self):
        """
        Bir sonraki hash değerini üretir.
        Counter ve state'i kullanarak yeni bir hash oluşturur.
        """
        # State ve counter'ı birleştir
        data = self.state + str(self.counter).encode() + str(time.time_ns()).encode()
        
        # Yeni hash hesapla
        new_hash = hashlib.sha256(data).digest()
        
        # State'i güncelle
        self.state = hashlib.sha256(self.state + new_hash).digest()
        
        # Counter'ı artır
        self.counter += 1
        
        return new_hash
    
    def next_int(self, min_val=0, max_val=100):
        """
        Belirtilen aralıkta bir rastgele tamsayı üretir.
        
        Args:
            min_val: Minimum değer (dahil)
            max_val: Maksimum değer (dahil)
            
        Returns:
            min_val ile max_val arasında rastgele bir tamsayı
        """
        if min_val > max_val:
            raise ValueError("min_val max_val'den büyük olamaz")
        
        range_size = max_val - min_val + 1
        
        # Hash'ten integer değer çıkar
        hash_bytes = self._next_hash()
        
        # İlk 8 byte'ı integer'a çevir
        hash_int = int.from_bytes(hash_bytes[:8], byteorder='big')
        
        # Aralığa uyarla
        result = min_val + (hash_int % range_size)
        
        return result
    
    def next_float(self):
        """
        0.0 ile 1.0 arasında rastgele bir ondalıklı sayı üretir.
        
        Returns:
            0.0 ile 1.0 arasında rastgele bir float
        """
        hash_bytes = self._next_hash()
        
        # İlk 8 byte'ı kullan
        hash_int = int.from_bytes(hash_bytes[:8], byteorder='big')
        
        # 0-1 aralığına normalize et
        max_int = 2 ** 64 - 1
        result = hash_int / max_int
        
        return result
    
    def next_bytes(self, n):
        """
        Belirtilen uzunlukta rastgele bayt dizisi üretir.
        
        Args:
            n: Üretilecek bayt sayısı
            
        Returns:
            n uzunluğunda rastgele bayt dizisi
        """
        result = b''
        while len(result) < n:
            hash_bytes = self._next_hash()
            result += hash_bytes
        
        return result[:n]
    
    def reseed(self, new_seed=None):
        """
        Generator'ı yeni bir seed ile yeniden başlatır.
        
        Args:
            new_seed: Yeni seed değeri. Verilmezse yeni entropi üretilir.
        """
        if new_seed is None:
            new_seed = self._generate_entropy()
        
        self.seed = new_seed
        self.counter = 0
        self.state = hashlib.sha256(str(new_seed).encode()).digest()


def test_generator():
    seed = input("seed = ")
    N = int(input("N = "))
    
    gen = SecureRandomGenerator(seed=seed)
    numbers = [gen.next_int(0, 1) for _ in range(N)]
    
    print(numbers)


if __name__ == "__main__":
    test_generator()

