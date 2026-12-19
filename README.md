# Text to Video · How It Works

Create local English narration and assemble a timed HD review video, or recover the exact recorded Visa draft from a private backup. This public repository contains code only. Keep all personal files, scripts, footage, voice recordings and backups outside the repository.

## Recover the exact existing movie and voice

Use Python 3.11 or later. Supply either original private archive. No AI model, API or FFmpeg is needed for this step.

    python restore.py /path/to/text-to-video.zip ../recovered
    python restore.py /path/to/How-It-Works-Media.zip ../recovered

Use either command. The script checks the movie and soundtrack against their stored SHA-256 fingerprints and refuses changed outputs. The files are Visa-92-shot.mp4 and Voice-A-mix.m4a. The latter includes music. Dry takes are in Audio/speech inside the media backup. This recovers the earlier visual draft and its approved soundtrack. No later storyboard-based film is implied. A fresh render can differ even with fixed seeds.

## Narrate a new script

The tested environment used Linux, Python 3.12, FFmpeg with libx264, FFprobe and CPU inference. In a fresh virtual environment install the dependencies.

    python -m venv ../tts-env
    source ../tts-env/bin/activate
    python -m pip install -r requirements.txt

Download config.json, onnx/ and voice_styles/ from [Supertonic 3](https://huggingface.co/Supertone/supertonic-3/tree/main) to ../model with their directory structure intact. Check license terms before use. The script verifies all 17 model files against Model-hashes.txt. A model update will fail this check. Keep your verified local copy.

    python voice.py ../script.txt ../model ../takes

Use UTF-8, one spoken paragraph per line. Remove headings and notes yourself. Check pronunciations in voice.py for each new topic. Voice A uses English M1, speed 1.0, 10 inference steps, seed 48, two intra-op threads and one inter-op thread. Audio is trimmed around a 0.004 threshold with 55 ms lead and 110 ms tail. Use a new output folder each time. Save approved FLACs for exact reuse.

## Make a new review video

For each FLAC supply one licensed local shot with the same stem. For example, pair 1_0.flac with 1_0.mp4 and 1_1.flac with 1_1.jpg. MP4, MOV, PNG and JPEG are supported. Place the visuals in a separate shots directory.

    python film.py ../takes ../shots ../review.mp4

The review assembler uses voice.log order, actual recording lengths, short pauses, 1080p30 center crops, muted looping visuals, normalized AAC narration and an external SRT. It verifies video frames and fully decodes the result. It does not invent footage, reproduce the original music or automatically direct a cinematic film.

## Original production techniques

The original editor used individual sentence recordings, chapter timing, licensed footage, 3D card and Earth scenes, charts and a synthesized score. It encoded shots separately and joined them to the mix. The saved draft has 26,956 frames and 11 chapters. The original mix targeted −14 LUFS and −1.6 dBTP before AAC encoding. Reuse the recording when exactness matters.

- score.py contains the chapter music and ducking function for the original timing rows. It needs the original takes and chapter metadata.
- sync3.js and syncmotion.js are reference modules from the production renderer. They depend on the original scene data, a Chromium canvas, Three.js with RoundedBoxGeometry, GSAP, HyperFrames 0.10.49 and Motion Canvas Core 3.17.2. They are not standalone CLI commands.
- See the private production backup for the original shot data, timing scripts and credits. The review assembler above is independent of those browser libraries.
- Local tests verified exact movie and mix restoration, a byte-matching first Voice A take on the test machine, and a two-shot synthetic review cut. Other inputs and machines can produce different results.
