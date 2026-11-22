FROM apache/spark:3.5.3-scala2.12-java17-python3-ubuntu
USER root
RUN apt-get update && apt-get install -y python3-pip curl && rm -rf /var/lib/apt/lists/*
RUN pip3 install --no-cache-dir jupyterlab pyspark==3.5.3 delta-spark==3.2.0 \
    graphframes==0.6 kafka-python-ng pandas
ENV PYSPARK_PYTHON=python3 PYSPARK_DRIVER_PYTHON=python3
WORKDIR /work