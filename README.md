# Orbital atölyesi

Atom orbitallerini 14 yaş düzeyinde anlatan, sonra sorularla pekiştiren tek sayfalık uygulama.

- `index.html`: uygulamanın tamamı (derleme adımı yok, veri sunucuya gitmez; ilerleme cihazda saklanır)
- `manifest.webmanifest`, `sw.js`, `icons/`: ana ekrana ekleme ve internetsiz açılış
- `scripts/make_icons.py`: ikonları yeniden üretir (Pillow gerekir)

## Çalıştırma

```
docker build -t orbital . && docker run --rm -p 8080:80 orbital
```

Coolify: Dockerfile build pack, port `80`, kalıcı disk ya da ortam değişkeni gerekmez.
