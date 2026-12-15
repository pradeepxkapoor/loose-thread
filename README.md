# Loose Thread

A sleeping hare wears a red flower. One loose stitch takes off, and a whole world unravels after it.

90 seconds • 1920 × 1080 • 60 frames per second • 48 kHz stereo

Every drawing, surface, animation, instrument and sound effect in this edition comes from the included code. The short plays without titles, dialogue or credits. The last shot returns to the opening pose.

![Thirty scenes from Loose Thread, from an embroidered hare to a paper city](LOOSE-THREAD-Frames.jpg)

## Render it

The supplied artwork and stereo WAV are ready to render. To work from scratch, the drawing scripts reproduce the 24 PNGs in `art/`, and the synthesizer reproduces `work/music.wav`. Each is seeded independently.

I tested the film with 64-bit Python 3.12 on Windows, a desktop OpenGL 4.3 context and a Radeon RX 9070 XT. Use a short local working path with several gigabytes of free space and an up-to-date desktop graphics driver. The largest sprite atlas needs a maximum texture size of at least 11520 pixels. An offline render can run much slower than playback. FFmpeg is provided by the imageio-ffmpeg wheel.

From the repository root, install the pinned dependencies locally, then make a 640-pixel preview of each scene.

```powershell
python -m pip install --target .deps -r requirements.txt
python build.py proof
```

Run the following steps for the full delivery. The master uses H.264, a half-frame shutter and 16 samples per frame. These commands replace the corresponding outputs in the current project.

```powershell
python build.py master
python build.py stills
python build.py share
python build.py verify
```

- `master` writes `LOOSE-THREAD.mp4`.
- `stills` decodes the master, writes one image per scene to `proof/stills/` and assembles `LOOSE-THREAD-Frames.jpg`.
- `share` makes a two-pass 8 Mbit/s H.264 version and copies the AAC track unchanged.
- `verify` decodes the master, checks the frame count, measures the loop seam, prints contact sheets and compares the audio in both MP4s.

To rebuild just the drawings or sound, use `python build.py art` or `python build.py sound`. To generate everything in sequence from scratch, use `python build.py all`.

## Work on one shot

Render a few full-resolution stills at precise times, or export a five-second passage. Times use seconds from the very start of the film. The movie range includes its first frame and excludes its end time.

```powershell
python film.py -w 1920 --aa 8 10.72 25.72 62.54 84.37
python film.py -w 1280 --aa 4 --from-sec 80 --end 85 --movie work/city.mp4
python film.py -w 1280 --shot jewel --aa 4 63.95
```

Use `--shot` to isolate a set during an overlap. The shot names, cut times, overlap radii, grain and bloom are in `film.py`. In GLSL, `T` is time from the opening and `t` is local shot time. The material passes and the join between shots live in `src/`. The geometry pipeline in `stages.py` draws the depth map, illustrated set and optional finishing pass. The renderer samples the shutter, accumulates in floating point, composites bloom and grain, then encodes in Rec. 709.

## Cue sheet

| Seconds | Shot | What to look for |
| --- | --- | --- |
| 0–4 | thread | Light travelling across the embroidery as the hare wakes and bolts |
| 4–8 | ink | Dry brush, ink spatter and banks of moving reeds |
| 8–11.5 | laces | A galloping herd drawn as loops of braided shoelace |
| 11.5–14 | transfer | Woodblock teapots with hinged feet and bouncing lids |
| 14–18 | china | The same herd in glazed porcelain, then an airborne mosaic |
| 18–22 | flock | Articulated porcelain birds carry the pattern away |
| 22–24 | film | Moving cells of iridescent film |
| 24–28 | storm | Four storms compressed into a glass marble |
| 28–30 | riley | A red button bending a field of black and white stripes |
| 30–32 | primary | Interlocking panels of cut primary color |
| 32–34 | toys | A glossy miniature button press |
| 34–36 | pop | Comic halftones and an expanding paper burst |
| 36–40 | rail | A pixel-art railway on a clothesline |
| 40–44 | pencil | A low-poly locomotive through a forest of pencils |
| 44–48 | cedar | Printed, translucent pencil shavings folded into a vaulted ceiling |
| 48–50 | study | A single shaving uncurls at the pencil tip |
| 50–52 | drafting | The painted surface yields to a construction drawing |
| 52–56 | specimen | An engraved mechanical cicada assembles |
| 56–60 | organ | Interlocking stained-glass gears |
| 60–64 | jewel | Brass wings open onto autumn and winter miniatures |
| 64–68 | brush | A village grows out of bristles and sends paint over the edge |
| 68–70 | oil | Swirling marbled pigment |
| 70–72 | press | The hare reappears in offset layers of colorful ink |
| 72–74 | tuft | 1,060,000 animated fibers lift the hare out of a rug |
| 74–76 | poppy | Folded petals and a paper silhouette |
| 76–78 | cloud | Painted skies and the returning clothesline train |
| 78–80 | arches | A blueprint turns into a painted viaduct |
| 80–82 | fold | The red thread pulls open a paper concertina |
| 82–86.21 | jubilee | Rooftops, flags and windmill petals spring upright |
| 86.21–90 | home | The windmill becomes the flower on the hare's coat |

## Music

The 45-bar score in `score.py` runs at 120 BPM. A rising melodic phrase changes instrumentation across the film. The last statement lifts from D to E when the town opens. `instruments.py` builds the voices, percussion, stereo delays, reverb and final mix. `effects.py` ties small noises to the moving objects, from the ceramic break at 16.62 seconds to the eight short rustles in the closing embroidery.

To audition the composition without the object sounds, run `python score.py --dry`. This rewrites the working WAV. Run `python build.py sound` to restore the full mix before encoding.
