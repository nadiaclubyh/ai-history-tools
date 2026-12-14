# ai-history-tools

영상 만들 때 쓰는 코드를 모아 두는 비공개 저장소예요. 클라우드 작업 공간은 시간이 지나면 지워지기 때문에, 다시 쓸 만한 코드는 여기에 올려 두고 필요할 때 꺼내 씁니다.

## 들어 있는 것

| 폴더 | 무엇 | 상태 |
|---|---|---|
| `complete-history-studio/` | "The ENTIRE History of X" 역사 다큐 쇼츠·롱폼 엔진 (양피지 지도, 명화 연출, 내레이션, 음악, 렌더) | 들어 있음 |
| `maze-race/` | 미로 레이스 앱 (EP.08) | 원본 파일 없음, 받으면 추가 |
| `physics-orchestra/` | 물리 오케스트라 (EP.06) | 원본 파일 없음, 받으면 추가 |
| `steam-locomotive/` | 증기기관차 석양 장면 (Three.js 3D, 12초) | 들어 있음 |
| `airplane-windows/` | 비행기 창문 쇼츠 | 원본 파일 없음, 받으면 추가 |

## 역사 영상 엔진 쓰는 법 (complete-history-studio)

Claude에게 맡길 때는 이 폴더를 통째로 스킬로 올리거나, 작업 공간에 내려받은 뒤 `complete-history-studio/SKILL.md`를 읽고 따라 하라고 하면 됩니다. 직접 돌려 볼 때는 아래 순서예요.

1. 준비 (처음 한 번, 몇 분 걸려요)
   - macOS / Linux: `bash complete-history-studio/setup.sh`
   - Windows: `powershell -ExecutionPolicy Bypass -File complete-history-studio/setup.ps1`
   - 파이썬 패키지와 ffmpeg를 깔고 `selftest.png` 테스트 그림을 만듭니다. 그림이 제대로 나오면 준비 끝.
2. 예제 돌려 보기 (로마 90초 미리보기)
   ```
   cd complete-history-studio/examples/rome
   python3 episode.py info          # 길이와 장면 목록 확인
   python3 episode.py stills 2 6 12 # 몇 초 지점 정지화면 확인
   python3 episode.py all 3         # 렌더 + 믹스 → <에피소드>_final.mp4
   ```
3. 새 영상 만들기
   - `~/HistoryStudio/<주제>/` 폴더를 만들고 `media/`, `music/`를 둡니다.
   - `examples/rome/episode.py`를 복사해 `ENGINE` 경로를 이 저장소의 `complete-history-studio/engine`으로 맞춥니다 (또는 환경변수 `CHS_ENGINE`).
   - 대본 → 목소리(`scripts/voice.py`) → 단어 타이밍(`scripts/timestamps.py`) → 그림(`scripts/photos.py`) → `episode.py` 작성 → 미리보기 → 전체 렌더. 자세한 규칙은 `SKILL.md`와 `references/`에 있어요.

주요 파일
- `engine/doc.py` 다큐 화면 (명화 컷, 지도, 수묵 그림, 자막, 챕터 카드)
- `engine/film.py` 타이밍과 렌더, `engine/audio.py` 음악과 효과음
- `scripts/` 목소리, 타이밍, 무료 그림 찾기, 국경 이름, 기록 영상

## 저작권 메모
- 폰트: 모두 무료 재배포 가능 (SIL OFL 1.1, Apache 2.0) — `assets/fonts/FONTS-LICENSES.txt`
- 지도: Natural Earth (퍼블릭 도메인), 국경 데이터는 historical-basemaps (GPL-3.0, 실행 때 내려받음)
- 예제 그림: 위키미디어 커먼즈 퍼블릭 도메인 — `examples/rome/sources.md`

## 새 코드를 넣을 때
영상 하나당 폴더 하나를 만들고, 그 안에 실행 방법을 적은 짧은 README를 같이 둡니다. 렌더된 mp4 같은 큰 결과물은 올리지 않아요 (GitHub 파일 한 개 100MB 제한).
