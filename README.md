# Text to Video · How It Works

Make a narrated 1080p30 documentary review cut locally with one command. Use Python 3.12 on Linux x86-64 with venv, pip, an internet connection for setup and space for the models and outputs. Keep private assets outside the repository.

    python create_video.py script.txt

Supply UTF-8 English narration with one paragraph per line and no production notes. On the first run, the launcher creates an isolated environment, installs 25 exact Python package versions with verified wheel hashes, and downloads the 17 verified files of [Supertonic 3](https://huggingface.co/Supertone/supertonic-3). Check its terms before distribution. Local CPU synthesis uses Supertonic 1.3.1, M1, seed 48, English, speed 1.0 and 10 steps. FFmpeg is supplied by imageio-ffmpeg. No paid API or account is needed.

Open **script.render/movie.mp4**. The folder also contains mix.m4a, captions.srt, timeline.json, dry speech takes, a timing log and checksums.json. Keep the complete folder with your backups. Existing outputs are protected against overwriting.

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
- Local footage is center-cropped and muted. Short clips loop. A supplied still holds under kinetic type. Missing visuals use a navy and gold network, numeric spotlight or orbital template. Numeric matching selects a literal currency or percentage from the sentence. These graphics do not independently research claims or find stock footage.
- Caption boundaries are sentence-based. Text reveals within a sentence use estimated positions. Review names, numbers, timing, spelling and licenses before publication. The legacy Three.js and HyperFrames reference modules require their original browser runtime and are separate from this automated 2D path.
- Keep scripts concise per sentence. New scripts need editing and art direction. This tool creates a review cut, not an automatic recreation of the prior cinematography.

## Environment and repeat test

    python create_video.py --setup
    python test_repeat.py

The default runtime directory is ~/.how-it-works. Use the same --home directory for setup, generation and tests if overriding it. A custom --model folder must contain all verified files. The downloader tries a pinned revision then the main branch only for transport errors, enforcing the same file hashes. An existing mismatched file stops the run. Offline mode requires both the environment and model cache. Avoid setting IMAGEIO_FFMPEG_EXE to another version when comparing renders.

The offline integration test builds two fresh short films, compares all eight files, checks replay and detects a modified caption file. With FFprobe installed it also checks the output streams. The test script is synthetic and temporary.

## Docker

Build locally while online. The image includes model files, so keep it private. The Python packages are locked. The Python base tag may change, so preserve the built image for future reuse. Docker execution has not been verified on the development host.

    docker build -t how-it-works:local .
    docker run --rm --network none --user "$(id -u):$(id -g)" -v "$PWD:/data" how-it-works:local script.txt --out docker-review

On Linux use a writable mounted directory. For reproducibility keep the image with docker save, your script, shot inputs, manifest and final outputs.

## Coding assistants

Open this folder and ask the assistant to read AGENTS.md. CLAUDE.md and GEMINI.md also point to the shared instructions. Keep inputs and outputs outside version control. Historical modules film.py, sync3.js and syncmotion.js remain for reference. The standalone launcher invokes pipeline.py, voice.py, score.py and templates.py.
