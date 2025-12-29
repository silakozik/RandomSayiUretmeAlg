# Kriptografik Rastgele Sayı Üretici

Bilgi Sistemleri Güvenliği dersi için hash tabanlı kriptografik rastgele sayı üretici algoritması.

## Özellikler

- **SHA-256 Hash Fonksiyonu**: Kriptografik olarak güçlü SHA-256 hash fonksiyonu kullanır
- **Sistem Entropisi**: Otomatik olarak sistem zamanı, process ID ve rastgele baytlardan seed oluşturur
- **Çoklu Çıktı Formatları**: Tamsayı, ondalıklı sayı ve bayt dizisi üretimi
- **State Yönetimi**: Her üretimde state güncellenerek öngörülebilirlik azaltılır

## Algoritma Açıklaması

### Seed Oluşturma
1. Sistem zamanı (nanosaniye cinsinden)
2. Process ID (PID)
3. Sistem rastgele baytları (os.urandom)

Bu üç kaynak birleştirilerek seed oluşturulur.

### Rastgele Sayı Üretimi
1. Mevcut state, counter ve zaman bilgisi birleştirilir
2. SHA-256 hash fonksiyonu ile hash değeri hesaplanır
3. State güncellenir (önceki state + yeni hash)
4. Counter artırılır
5. Hash değerinden istenen aralıkta sayı üretilir

### Güvenlik Özellikleri
- **Tek yönlü fonksiyon**: Hash fonksiyonu kullanılarak geriye dönük çıkarım zorlaştırılır
- **State güncelleme**: Her adımda state değişerek öngörülebilirlik azaltılır
- **Zaman entropisi**: Her hash hesaplamasında zaman bilgisi eklenir

## Kullanım

### Basit Kullanım

```python
from random_generator import SecureRandomGenerator

# Generator oluştur (otomatik seed ile)
gen = SecureRandomGenerator()

# 1-100 arası rastgele sayı
sayi = gen.next_int(1, 100)
print(sayi)

# 0.0-1.0 arası ondalıklı sayı
ondalikli = gen.next_float()
print(ondalikli)

# Belirli uzunlukta rastgele bayt dizisi
baytlar = gen.next_bytes(32)
print(baytlar.hex())
```

### Özel Seed ile

```python
# Kendi seed'inizi kullanabilirsiniz
gen = SecureRandomGenerator(seed="my_secret_seed_12345")

# Seed'i değiştirmek için
gen.reseed("new_seed_value")
```

### Çalıştırma

```bash
python random_generator.py
```

Program çalıştırıldığında otomatik olarak test fonksiyonu çalışır ve örnek çıktılar gösterir.

## Teknik Detaylar

- **Hash Fonksiyonu**: SHA-256 (Secure Hash Algorithm 256-bit)
- **State Boyutu**: 256 bit (32 byte)
- **Counter**: 64-bit integer (long süreli kullanım için yeterli)
- **Entropi Kaynakları**: Sistem zamanı, PID, os.urandom

Bu algoritma:
- ✅ Kriptografik hash fonksiyonu kullanır
- ✅ Sistem entropisinden yararlanır
- ✅ State yönetimi içerir
- ❌ Kriptografik doğrulamadan geçmemiştir
- ❌ Gerçek uygulamalarda kullanılmadan önce test edilmelidir