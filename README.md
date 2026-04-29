# Python Seni Seviyorum 💖

1'den başlayıp **sonsuza kadar** sayan ve her satıra `Seni seviyorum` yazan, son derece basit bir Python betiği.

```
1 Seni seviyorum
2 Seni seviyorum
3 Seni seviyorum
...
99999 Seni seviyorum
```

Durdurmak için `CTRL + C`.

---

## 🎯 Bu proje neden var?

Açık konuşalım: Bu proje teknik olarak hiçbir şey öğretmiyor, yazması da 30 saniye sürdü. **Asıl amacı Termux kullanan Android topluluğunun dikkatini çekmek ve takipçi / yıldız toplamak.** Yani bilinçli olarak "basit ama viral olabilir" diye yazılmış bir şaka projesi. Normalde bu kadar küçük şeyler paylaşmam, hatta biraz utanıyorum 😅 ama görünürlük lazım, o yüzden buradayız. Beğendiyseniz ⭐ atın, sevgiliniz / kankanız için fork'layın, eğlenelim.

---

## 🚀 Kurulum & Çalıştırma

Python 3.6+ yeterli. Başka hiçbir bağımlılık yok.

### Bilgisayar (Windows / Linux / macOS)

```bash
git clone https://github.com/oguzdeveloper/Python-Seni-Seviyorum.git
cd Python-Seni-Seviyorum
python seni_seviyorum.py
```

### Termux (Android)

```bash
pkg update -y && pkg upgrade -y
pkg install python git -y
git clone https://github.com/oguzdeveloper/Python-Seni-Seviyorum.git
cd Python-Seni-Seviyorum
python seni_seviyorum.py
```

---

## ✏️ İçeriği Nasıl Değiştiririm?

`seni_seviyorum.py` dosyasını herhangi bir editörle (Termux'ta `nano seni_seviyorum.py`) açın. Üstte iki ayar var:

```python
# Yazilacak mesaj. Degistirmek istersen bu satiri duzenle.
MESAJ = "Seni seviyorum"

# Her sayim arasindaki bekleme suresi (saniye).
# 0 yaparsan maksimum hizda calisir. Ornek: 0.05
GECIKME = 0.0
```

- **`MESAJ`** → Ekrana yazılacak metin. Örn: `MESAJ = "Ayşe seni seviyorum"`
- **`GECIKME`** → Her satır arasındaki bekleme süresi (saniye).
  - `0.0` → Maksimum hız (varsayılan, terminal akar gider).
  - `0.05` → Saniyede ~20 satır.
  - `1` → Saniyede 1 satır.

Kaydedin, tekrar `python seni_seviyorum.py` ile çalıştırın. Hepsi bu.

---

## 🛑 Nasıl durdururum?

Klavyede `CTRL + C`. Termux'ta `CTRL` tuşu yoksa: **Volume Down + C**.

---

## 📜 Lisans

[MIT](LICENSE) — istediğin gibi kullan, fork'la, sevgiline gönder.

---

> Not: Bu projeyi ciddiye almayın, ama yıldızı ciddiye alın. ⭐
