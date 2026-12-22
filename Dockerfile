FROM python:3.12-slim-bookworm@sha256:632b142d1919e68b62ff253ce73cec78dc0ea7ae7809f096f50e36311ac3d0b2
ENV HOME=/tmp PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /opt/studio
COPY requirements.txt Model-hashes.txt model.py create_video.py ./
RUN python create_video.py --setup --home /opt/runtime && chmod -R a+rX /opt/runtime
COPY pipeline.py film.py templates.py voice.py score.py test_repeat.py restore.py ./
WORKDIR /data
USER 10001:10001
ENTRYPOINT ["python", "/opt/studio/create_video.py", "--home", "/opt/runtime", "--offline"]
