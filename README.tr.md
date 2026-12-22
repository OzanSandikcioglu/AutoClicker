# ⚡ AutoClicker

**🇬🇧 English: [README.md](README.md)**

Windows için ücretsiz ve açık kaynak otomatik tıklayıcı. Sen durdurana kadar senin yerine tıklar ya da yaptığın tıklamaları kaydedip tekrarlar.

## [⬇️ AutoClicker.exe'yi indir](https://github.com/OzanSandikcioglu/AutoClicker/releases/latest/download/AutoClicker.exe)

Tek dosya, kurulum yok. Sadece Windows'ta çalışır.

## Nasıl kullanılır

1. `AutoClicker.exe`'yi aç, Windows izin isteyince **Evet** de. Bu izin olmadan bazı oyunlar tıklamaları görmez.
2. Tıklama aralığını, tık türünü ve fare tuşunu seç.
3. Fareyi tıklanacak yerin üstüne getir ve **F6**'ya bas. Durdurmak için tekrar bas.

**Birden fazla yere sırayla tıklatmak için:** **F5**'e bas, istediğin yerlere sırayla tıkla, tekrar **F5**'e bas, sonra **F6** ile oynat. Kayıt açıkken ekranın kenarları kırmızı olur. Oynatırken imleç kendi hareket eder, durdurmak için **F6** kullan. Uygulamayı kapatınca kayıt silinir.

İki kısayolu da pencereden değiştirebilirsin; farenin yan tuşları da olur.

## Özellikler

- Tek tık, çift tık veya basılı tutma; sol, sağ ya da orta tuşla
- Saatten milisaniyeye kadar ayarlanabilen aralık
- Tıklama kaydetme; sen durdurana kadar veya belirli bir süre tekrarlama
- Çalışırken bilgisayarın uykuya geçmesini engelleme
- Altı dil, karanlık ve aydınlık tema

## Sorun giderme

- **"Windows bilgisayarınızı korudu" yazıyor:** Uygulama dijital imzalı olmadığı için Windows onu tanımıyor. **Ek bilgi**, sonra **Yine de çalıştır** de.
- **Antivirüs engelliyor ya da dosya kayboluyor:** Otomatik tıklayıcılar sık sık işaretlenir. **Windows Güvenliği → Koruma geçmişi**'ne bak. Uygulamaya güveniyorsan oradan geri yükleyebilir ya da kendin derleyebilirsin.
- **Oyunda tıklamıyor:** Kenarlıksız pencere modunu dene. Çekirdek seviyesinde hile koruması olan oyunlar yapay tıklamaları tamamen engelleyebilir.
- **"Failed to load Python DLL" hatası:** Elindeki sürüm eski. Yukarıdan günceli indir.

## Kaynaktan derleme

Windows ve Python 3.10 veya üstü gerekir.

```bash
git clone https://github.com/OzanSandikcioglu/AutoClicker.git
cd AutoClicker
pip install -r requirements.txt
python auto_clicker.py
```

`dist/AutoClicker.exe` dosyasını oluşturmak için `build.bat`'i çalıştır.

## Lisans

[MIT](LICENSE)
