# Pipeline temps réel FastFood.ma (Spark + Kafka + MinIO)

Projet Écosystème Big Data 2, EMSI 5ème année. Binôme : [Nom 1] et [Nom 2].

## Prérequis
- Docker Desktop (6 Go de RAM alloués)
- Client MinIO `mc`

## Lancement
```bash
docker compose build jupyter
docker compose up -d
docker exec kafka /opt/kafka/bin/kafka-topics.sh --create --topic orders \
  --partitions 3 --replication-factor 1 --bootstrap-server kafka:9092
mc alias set local http://localhost:9000 admin miniowafae123
mc mb --ignore-existing local/lake
```

## Données
```bash
docker compose exec jupyter python3 /work/producer.py --mode restaurants
docker compose exec jupyter python3 /work/producer.py --mode file --n 50000
mc cp work/data/orders_history.jsonl local/lake/bronze/history/
mc cp work/data/restaurants.json local/lake/bronze/ref/
```

## Ordre des notebooks (http://localhost:8888)
p1_cluster, p2_rdd, p3_sql, p4_graph, p5_streaming, p6_pipeline

## Interfaces
Spark Master : http://localhost:8080 - MinIO : http://localhost:9001 - Spark UI : http://localhost:4040