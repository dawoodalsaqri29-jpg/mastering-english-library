# Syrup on pancakes: 20 s commercial

Everything is made here: no outside assets, models or footage.

- `src/sim_jet.cpp`: drop and stream (1D viscous thread with surface tension and pinch-off).
- `src/sim_film.cpp`: syrup spreading over the stack and plate (thin-film equation on the unrolled surface).
- `src/render.cpp`: ray-marched renderer (refraction, absorption, soft shadows, depth of field, bloom).
- `src/scene.h`: shared geometry.

```bash
mkdir -p bin out
g++ -O2 -o bin/sim_jet src/sim_jet.cpp && ./bin/sim_jet 3.5                 # about 30 s
g++ -O3 -march=native -fopenmp -o bin/sim_film src/sim_film.cpp && ./bin/sim_film 3.5 17.0   # about 15 min
g++ -O3 -march=native -ffast-math -fopenmp -o bin/render src/render.cpp
./bin/render 0 599 1.0 out/frames            # 1920x1080 PPM frames, about 3 h on 4 cores
ffmpeg -framerate 30 -i out/frames/f%04d.ppm -c:v libx264 -pix_fmt yuv420p -crf 16 syrup-ad.mp4
```

`./bin/render f0 f1 scale outdir [step]` renders a range; `scale` 0.25 gives quick previews.
