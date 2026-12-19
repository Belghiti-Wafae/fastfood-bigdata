# Pipeline temps réel FastFood.ma (Spark + Kafka + MinIO)

Projet Écosystème Big Data 2, EMSI 5ème année. Binôme : Wafae Belghiti et Khadija Malki.

## Architecture
producer.py → Kafka (topic `orders`) → Spark Structured Streaming → MinIO (Bronze → Silver → Gold)

## Prérequis
- Docker Desktop (6 Go de RAM alloués), Mac Apple Silicon (arm64)
- Client MinIO `mc`
- Binaire MinIO arm64 (utilisé par `Dockerfile.minio`) :
  `curl -o minio-linux-arm64 https://dl.min.io/server/minio/release/linux-arm64/minio`
  (à placer à la racine du projet ; il n'est pas versionné)

## Lancement
```bash
docker compose build
docker compose up -d
docker exec kafka /opt/kafka/bin/kafka-topics.sh --create --topic orders \
  --partitions 3 --replication-factor 1 --bootstrap-server kafka:9092
mc alias set local http://localhost:9000 
mc mb --ignore-existing local/lake
```

## Données
```bash
docker compose exec jupyter python3 /work/producer.py --mode restaurants
docker compose exec jupyter python3 /work/producer.py --mode file --n 50000
mc cp work/data/orders_history.jsonl local/lake/bronze/history/
mc cp work/data/restaurants.json local/lake/bronze/ref/
```

## Notebooks (http://localhost:8888), à exécuter dans l'ordre
| Notebook | Contenu |
|---|---|
| p1_cluster | SparkSession, cluster, cœurs |
| p2_rdd | RDD : CA, panier moyen, top 5, lineage |
| p3_sql | DataFrames, SQL, UDF, jointure, Silver historique |
| p4_graph | GraphFrames : degrés, PageRank, composantes, motifs |
| p5_streaming | Kafka, console, Bronze, watermark |
| p6_pipeline | Silver, fenêtres, Gold Delta, reprise |

Une seule SparkSession à la fois : faire `spark.stop()` en fin de notebook.

## Streaming
```bash
docker compose exec jupyter python3 /work/producer.py --mode kafka --rate 20
```

## Interfaces
Spark Master http://localhost:8080 · MinIO http://localhost:9001 · Spark UI http://localhost:4040