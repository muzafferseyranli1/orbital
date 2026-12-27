# Orbital atölyesi

Atom orbitallerini kimyaya sıfırdan başlayan 14 yaşındaki birine adım adım anlatan, sonra mini oyunlarla pekiştiren tek sayfalık uygulama.

Altı kısa ders (atom, bulut, şekil, isim, sıra, diziliş), her dersin kendi oyunu ve karışık bir büyük tur var. Doğru cevaplar elektron kazandırır, elektronlar ilk 20 elementi açar.

- `index.html`: uygulamanın tamamı (derleme adımı yok, veri sunucuya gitmez; ilerleme cihazda saklanır)
- `manifest.webmanifest`, `sw.js`, `icons/`: ana ekrana ekleme ve internetsiz açılış
- `scripts/make_icons.py`: ikonları yeniden üretir (Pillow gerekir)

## Çalıştırma

```
docker build -t orbital . && docker run --rm -p 8080:80 orbital
```

Coolify: Dockerfile build pack, port `80`, kalıcı disk ya da ortam değişkeni gerekmez.
