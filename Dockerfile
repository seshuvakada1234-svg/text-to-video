FROM python:3.12-slim-bookworm
ENV HOME=/tmp PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /opt/studio
COPY requirements.txt Model-hashes.txt model.py create_video.py ./
RUN python create_video.py --setup --home /opt/runtime && chmod -R a+rX /opt/runtime
COPY pipeline.py film.py templates.py voice.py score.py test_repeat.py restore.py ./
WORKDIR /data
USER 10001:10001
ENTRYPOINT ["python", "/opt/studio/create_video.py", "--home", "/opt/runtime", "--offline"]
