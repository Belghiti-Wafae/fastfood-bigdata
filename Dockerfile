FROM apache/spark:3.5.3-scala2.12-java17-python3-ubuntu
USER root
RUN apt-get update && apt-get install -y python3-pip curl && rm -rf /var/lib/apt/lists/*

# PySpark est déjà dans l'image : on le branche via PYTHONPATH (pas de pip install pyspark)
ENV SPARK_HOME=/opt/spark
ENV PYTHONPATH=/opt/spark/python:/opt/spark/python/lib/py4j-0.10.9.7-src.zip
ENV PYSPARK_PYTHON=python3 PYSPARK_DRIVER_PYTHON=python3

# --no-deps : empêche delta-spark de retélécharger pyspark
RUN pip3 install --no-cache-dir --default-timeout=300 --retries 10 \
      jupyterlab pandas numpy kafka-python-ng importlib-metadata && \
    pip3 install --no-cache-dir --default-timeout=300 --retries 10 --no-deps \
      delta-spark==3.2.0 graphframes==0.6
WORKDIR /work