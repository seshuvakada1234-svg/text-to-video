# Text to Video · How It Works

Make a narrated 4K30 documentary review cut locally with one command. Use Python 3.12 on Linux x86-64 with venv, pip, an internet connection for setup and space for the models and outputs. Keep private assets outside the repository.

    python create_video.py script.txt

Supply UTF-8 English narration with one paragraph per line and no production notes. On the first run, the launcher creates an isolated environment, installs 25 exact Python package versions with verified wheel hashes, and downloads the 17 verified files of [Supertonic 3](https://huggingface.co/Supertone/supertonic-3). Check its terms before distribution. Local CPU synthesis uses Supertonic 1.3.1, M1, seed 48, English, speed 1.03 and 10 steps. FFmpeg is supplied by imageio-ffmpeg. No paid API or account is needed.

Open **script.render/movie.mp4**. The folder also contains mix.m4a, captions.srt, timeline.json, dry speech takes, a timing log and checksums.json. Keep the complete folder with your backups. Existing outputs are protected against overwriting.

## Version 1 Clean Edition

Use the same command from Claude Code, Codex, Gemini CLI or a terminal. An assistant needs shell access on a supported machine. A chat window alone cannot run the renderer. See [Docker instructions](DOCKER.md) for other hosts.

    git clone https://github.com/seshuvakada1234-svg/text-to-video.git
    cd text-to-video
    mkdir -p work
    # Save narration as work/script.txt before rendering
    python3.12 create_video.py work/script.txt --out work/cut
    python3.12 create_video.py --verify work/cut

**Prompt for any coding assistant**

> Read AGENTS.md and README.md. Use Version 1 Clean Edition with the locked Voice A and the supplied narration. Create a sentence storyboard in work/shots/board.json and render with --shots work/shots. Verify the output, show the storyboard and tell me the local MP4 path. Keep my script and media private.

**Locked production defaults.** Supertonic 3 with package 1.3.1, M1 English on CPU, 2 intra-op and 1 inter-op threads, seed 48 once per ordered run, speed 1.03, 10 steps and 0.21 s synthesis silence. Scene pauses are separate. Frame size is 3840 × 2160 at 30 fps, H.264 superfast CRF 20, yuv420p, fast start, stereo AAC 160 kbps at 48 kHz. Runtime follows the supplied text. For previews supply only the approved excerpt. There is no automatic script shortening.

**Art direction.** The original Wall Street drawing functions and licensed DejaVu fonts ship with this project. The default renderer uses a navy radial background, cream and gold typography and a small channel mark. To direct individual sentences, save this example as work/shots/board.json for a three-line script and use a fresh output folder.

```json
{
  "1_0": {"style":"skyline","headline":"New York"},
  "2_0": {"style":"orders","headline":"Two sides of a trade"},
  "3_0": {"style":"counter","headline":"$5 million","subtitle":"Hypothetical transaction revenue"}
}
```

    python3.12 create_video.py work/script.txt --shots work/shots --out work/directed

Choose title, skyline, market, phone, exchange, orders, volume or counter. Use short headlines. Phone accepts a screen label. Counter requires a literal currency or percentage. Market and volume are illustrations. Supply checked graphics via local shots for real price series. Each key can have either a board entry or a media file. Unspecified sentences get automatic layouts. Text in the board never changes speech.

For the original fixed Wall Street artwork use `{"style":"wall","panel":0}` and panel numbers 0 through 13 in scene order. These panels include baked-in English labels and FY2025 figures. Use them only for matching content. They reproduce the reference designs, not the exact edit, musical cues or timing. The automatic cut uses a separate procedural score. For byte-identical delivery keep and replay the private render folder. The repository does not include the original movie, narration script, recordings or model weights.

## Exact repeats

    python create_video.py --verify script.render
    python create_video.py --replay script.render --out exact-copy.mp4

Replay verifies saved files and copies the movie without encoding or synthesis. It works with the standard library. Keep the verified folder and its original checksums. To reuse just the audio, copy mix.m4a or the numbered FLAC takes. Replaying a saved movie gives identical bytes. Fresh generation depends on model, hardware, dependencies, fonts, rendering choices and script. A repeat test on one host does not guarantee a match across machines.

For the older Visa draft, use one of the original private ZIP backups instead.

    python restore.py /path/to/text-to-video.zip ../recovered
    python restore.py /path/to/How-It-Works-Media.zip ../recovered

Either command verifies and restores Visa-92-shot.mp4 and Voice-A-mix.m4a. The public code does not contain these backups or any personal footage. The earlier draft and the proposed 150-panel edit are separate.

## Visual direction

    python create_video.py script.txt --shots ../shots --out ../review-v2 --offline

Use --offline after setup. For sentence zero of paragraph one, provide 1_0.mp4, 1_0.mov, 1_0.jpg, 1_0.jpeg or 1_0.png. Supply at most one per sentence. Paragraphs start at 1 and count blank lines. Sentence indexes start at 0. Check timeline.json for the actual keys and start, lead, speech and total durations in frames. The first run can use only templates. For the next cut, add footage and choose another output folder.

- The renderer measures the actual 44.1 kHz narration, fits each visual to its sentence, generates timed captions and applies the score with voice ducking. The stereo AAC output is 48 kHz. FFmpeg fully decodes and counts the resulting frames.
- Local footage is center-cropped and muted. Short clips loop. A supplied still holds under kinetic type. Missing visuals use Clean Edition layouts. Numeric matching selects a literal currency or percentage from the sentence. These graphics do not independently research claims or find stock footage.
- Caption boundaries are sentence-based. Text reveals within a sentence use estimated positions. Review names, numbers, timing, spelling and licenses before publication. The legacy Three.js and HyperFrames reference modules require their original browser runtime and are separate from this automated 2D path.
- Keep scripts concise per sentence. New scripts need editing and art direction. This tool creates a review cut, not an automatic recreation of the prior cinematography.

## Environment and repeat test

    python create_video.py --setup
    python test_repeat.py

The default runtime directory is ~/.how-it-works. Use the same --home directory for setup, generation and tests if overriding it. A custom --model folder must contain all verified files. The downloader tries a pinned revision then the main branch only for transport errors, enforcing the same file hashes. An existing mismatched file stops the run. Offline mode requires both the environment and model cache. Avoid setting IMAGEIO_FFMPEG_EXE to another version when comparing renders.

The offline integration test builds two fresh short films, compares all eight files, checks replay and detects a modified caption file. With FFprobe installed it also checks the output streams. The test script is synthetic and temporary.

## Docker

[Docker setup for Windows, Linux and macOS](DOCKER.md) · [Automated Docker test](../../actions/workflows/docker.yml)

The Dockerfile pins a Python base image by SHA-256. Build online and run offline. The image contains the voice model, so keep it private. Use verified replay for identical copies across machines. The same script produced different MP4 checksums between local and container environments even though repeated runs within each environment matched.

## Coding assistants

Open this folder and ask the assistant to read AGENTS.md. CLAUDE.md and GEMINI.md also point to the shared instructions. Keep inputs and outputs outside version control. Historical modules film.py, sync3.js and syncmotion.js remain for reference. The standalone launcher invokes pipeline.py, voice.py, score.py and clean.py.
