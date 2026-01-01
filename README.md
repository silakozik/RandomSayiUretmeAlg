# Collatz Tabanlı Rastgele Sayı Üretici

Bu proje, ünlü Matematik problemi Collatz Sanısı (3x+1 problemi) üzerine kurulu deneysel bir rastgele sayı üreticisidir.

## Özellikler

- **Collatz Sanısı Tabanlı**: SHA-256 yerine 3x+1 algoritmasının kaosundan yararlanır.
- **Sistem Entropisi Kökü**: Başlangıç state'i sistem zamanı ve PID ile beslenir.
- **Çoklu Çıktı Formatları**: Tamsayı, ondalıklı sayı ve bayt dizisi üretimi.
- **Döngü Koruması**: Collatz dizisinin 4-2-1 döngüsüne girmesini engelleyen entropy enjeksiyonu.

## Algoritma Açıklaması

Bu algoritma, öğretmeninizin belirttiği şu yapıyı temel alır:
1. **Dönüşüm (Collatz)**: Bir x değerini iki farklı yapıya dönüştürerek diziler üretir.
   - $x$ Çift ise: $x / 2$
   - $x$ Tek ise: $3x + 1$
2. **G Fonksiyonu**: Bu dizileri (veya dizinin anlık değerlerini) temel alarak bir **anahtar dizisi** üretir.
   - $Output = G(x_{new})$

### İşleyiş
1. **Seed**: Başlangıç $x$ değeri belirlenir.
2. **Step**: Her adımda Collatz kuralı ile $x$ güncellenir.
3. **Key Generation**: Güncellenen $x$ değeri `G(x)` fonksiyonuna sokulur ve rastgele bit/değer üretilir.
4. **Entropy Injection**: Eğer state 4-2-1 döngüsüne girerse sistem entropisi ile karıştırılır.

## Uyarı
Bu bir **Kriptografik Olarak Güvenli Rastgele Sayı Üreticisi (CSPRNG) DEĞİLDİR**. Eğitim ve deneysel amaçlıdır. Güvenlik gerektiren (şifreleme, anahtar üretimi vb.) yerlerde standart kütüphaneleri kullanınız.

## Kullanım

### Basit Kullanım

```python
from random_generator import SecureRandomGenerator

# Generator oluştur
gen = SecureRandomGenerator()

# 1-100 arası rastgele sayı
sayi = gen.next_int(1, 100)
print(sayi)

# 0.0-1.0 arası ondalıklı sayı
ondalikli = gen.next_float()
print(ondalikli)
```

### Çalıştırma

```bash
python random_generator.py
```
