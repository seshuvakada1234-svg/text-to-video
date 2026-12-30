# Run the studio with Docker

Install Docker Desktop or Docker Engine with Compose v2. Use Linux containers and allow enough space for the Python image, wheels, voice model and render files. The target is linux/amd64. Other CPU architectures may need emulation.

Clone the project, open a terminal in its root and create a directory called work. Save your English narration as work/script.txt in UTF-8. Each paragraph should be one line. Omit unspoken headings. The work folder is excluded from Git and the build context.

## Linux and macOS

    mkdir -p work
    export STUDIO_UID=$(id -u)
    export STUDIO_GID=$(id -g)
    docker compose build
    docker compose run --rm studio

Use a regular user account. Export these IDs again in each new Linux shell so the container can write to the mounted work folder.

## Windows PowerShell with Docker Desktop

    New-Item -ItemType Directory -Force work
    docker compose build
    docker compose run --rm studio

## Review, preserve and repeat

The build needs internet access. The image contains the voice model. Keep it private. Render jobs run offline, with only work mounted. Results are under work/review. Open movie.mp4 and keep the entire folder, including checksums.json, in your backups. Do not overwrite this folder.

    docker compose run --rm studio --verify review
    docker compose run --rm studio --replay review --out copy.mp4

To make a different cut, put matching 1_0.mp4, 1_1.jpg and other shots in work/shots, then choose an unused output directory.

    docker compose run --rm studio script.txt --shots shots --out review-v2

To compare two synthetic renders, replay the movie and check that changed captions are detected, run the following command. No private media is needed.

    docker run --rm --network none --entrypoint python how-it-works:local /opt/studio/test_repeat.py --home /opt/runtime

GitHub Actions also runs this check. Look for the latest green Docker repeat test under Actions. It does not publish the image. Optional FFprobe checks run only on systems with ffprobe installed.

To retain the exact environment, save the built image and store it privately alongside your work folder.

    docker save -o how-it-works-local.tar how-it-works:local
    docker load -i how-it-works-local.tar

Use docker load on the destination machine and skip rebuilding. Docker cannot ensure identical inference on every CPU. The verified replay command copies approved bytes without rerendering. A lost render cannot be recovered from its checksum alone.

For a network that requires an additional trusted CA, use a full PEM trust bundle with BuildKit. This optional secret is mounted for setup only.

    docker build --secret id=build_ca,src=/path/to/trusted-bundle.pem -t how-it-works:local .

Default renders use Version 1 Clean Edition in 4K. For custom direction put board.json in work/shots and run the following after setup.

    docker compose run --rm studio script.txt --shots shots --out directed
