FROM python:3.11-slim

RUN apt update && apt upgrade -y && apt install procps -y
RUN python3 -m pip install flask werkzeug

WORKDIR /app

COPY server.py /app/server.py
COPY app.py /app/app.py
COPY flag.txt /app/flag.txt
COPY templates /app/templates
COPY static /app/static

RUN chmod 444 /app/flag.txt

RUN groupadd -g 1337 werkzeug && \
    useradd -r -u 1337 -g werkzeug werkzeug

USER werkzeug

ENTRYPOINT [ "python3" ]
CMD [ "/app/server.py" ]
