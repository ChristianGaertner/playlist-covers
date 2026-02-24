# playlist-covers

Every month I create a playlist with unique songs, highlights and often played songs on Spotify.

This repo allows me to generate abstract and recognizable playlist covers for this, like for this [2026-01 playlist](https://open.spotify.com/playlist/06FuSp0O7y5YfMCyKrGCY7?si=75cd327a11f3421a).

## How to generate

```bash
python generate_covers.py --year 2026 --theme 2026
```

This command will generate 12 covers in a directory `covers`.