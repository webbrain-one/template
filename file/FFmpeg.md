# FFmpeg

## H264 -> H265

- crf 越小画质越好体积越大
- preset fast medium slow

```
ffmpeg -i source.mp4 -c:a copy -c:v libx265 -crf 22 -preset medium target.mp4
```
