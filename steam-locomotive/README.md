# 증기기관차 석양 장면 (12초, 9:16)

Three.js로 만든 3D 장면을 헤드리스 크롬으로 찍고 ffmpeg로 묶는 방식이에요. 렌더 도구는 MIT 라이선스 스킬 [cumalibilgic/cinematic-3d-video](https://github.com/cumalibilgic/cinematic-3d-video)를 씁니다.

- `scene/index.html` 장면 (카메라 4컷, 기적 소리 6.25초)
- `scene/make_sound.py` 효과음 합성 (바퀴 거리에 맞춘 칙칙 소리, 레일 소리, 기적 화음). numpy만 써요.
- `steam_locomotive_poster.png` 썸네일용 정지화면

다시 만들기
```
git clone https://github.com/cumalibilgic/cinematic-3d-video
# 그 폴더에서
node render.mjs <이 저장소>/steam-locomotive/scene/index.html --size vertical --out loco.mp4
python3 <이 저장소>/steam-locomotive/scene/make_sound.py sound.wav
ffmpeg -i loco.mp4 -i sound.wav -c:v copy -c:a aac -shortest steam_locomotive_sunset.mp4
```
