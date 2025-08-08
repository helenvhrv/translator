FROM nvidia/cuda:12.1.1-runtime-ubuntu22.04

COPY . /app

WORKDIR /app

RUN apt update && \
    apt install -y python3 python3-pip && \
    ln -s /usr/bin/python3 /usr/bin/python

RUN python -m pip install --upgrade pip

COPY requirements.txt .
RUN pip install -r requirements.txt

CMD ["python3", "main.py"]