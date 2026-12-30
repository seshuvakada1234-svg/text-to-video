FROM python:3.12-slim-bookworm@sha256:632b142d1919e68b62ff253ce73cec78dc0ea7ae7809f096f50e36311ac3d0b2
ENV HOME=/tmp PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /opt/studio
COPY requirements.txt Model-hashes.txt model.py create_video.py ./
RUN --mount=type=secret,id=build_ca,target=/run/secrets/build_ca if [ -f /run/secrets/build_ca ]; then export SSL_CERT_FILE=/run/secrets/build_ca PIP_CERT=/run/secrets/build_ca; fi; python create_video.py --setup --home /opt/runtime && chmod -R a+rX /opt/runtime
COPY clean.py pipeline.py film.py templates.py voice.py score.py test_repeat.py restore.py ./
COPY fonts/ ./fonts/
RUN chmod -R a+rX /opt/studio
WORKDIR /data
USER 10001:10001
ENTRYPOINT ["python", "/opt/studio/create_video.py", "--home", "/opt/runtime", "--offline"]
