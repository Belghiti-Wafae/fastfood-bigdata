import argparse, json, random, time
from datetime import datetime, timedelta, timezone

CITIES = ["Casablanca", "Rabat", "Marrakech", "Tanger"]
CATS = ["pizza", "tacos", "sushi", "marocain", "burger", "salade"]
STATUS = ["CREATED", "PICKED_UP", "DELIVERED", "CANCELLED"]
W = [0.30, 0.20, 0.43, 0.07]

def gen_restaurants(path):
    with open(path, "w") as f:
        for i in range(1, 201):
            f.write(json.dumps({"restaurant_id": f"R-{i:03d}", "name": f"Resto {i}",
                "city": CITIES[i % 4], "category": random.choice(CATS),
                "latitude": round(random.uniform(30, 36), 5),
                "longitude": round(random.uniform(-9, -5), 5)}) + "\n")

def load_rests(path):
    return [json.loads(l) for l in open(path)]

def make_event(rests, weights, n, base):
    r = random.choices(rests, weights=weights)[0]
    t = base
    if random.random() < 0.05:                       # ~5 % en retard (jusqu'à 15 min)
        t = base - timedelta(minutes=random.uniform(1, 15))
    code = r["city"][:3].upper()
    return {"order_id": f"ORD-{n:07d}", "restaurant_id": r["restaurant_id"],
            "customer_id": f"C-{random.randint(1, 5000):05d}", "city": r["city"],
            "status": random.choices(STATUS, weights=W)[0],
            "amount_mad": round(random.uniform(30, 300), 2),
            "items_count": random.randint(1, 6),
            "distance_km": round(random.uniform(0.5, 9), 1),
            "courier_id": f"L-{code}-{random.randint(1, 10):02d}",
            "event_time": t.strftime("%Y-%m-%dT%H:%M:%SZ")}

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["restaurants", "file", "kafka"], required=True)
    p.add_argument("--n", type=int, default=50000)
    p.add_argument("--rate", type=int, default=20)
    p.add_argument("--rest", default="/work/data/restaurants.json")
    p.add_argument("--out", default="/work/data/orders_history.jsonl")
    a = p.parse_args()

    if a.mode == "restaurants":
        gen_restaurants(a.rest); raise SystemExit
    rests = load_rests(a.rest)
    weights = [1 / (i + 1) ** 0.6 for i in range(len(rests))]   # restaurants populaires

    if a.mode == "file":
        now = datetime.now(timezone.utc)
        with open(a.out, "w") as f:
            for n in range(a.n):
                ev = make_event(rests, weights, n, now - timedelta(seconds=random.randint(0, 3 * 86400)))
                line = json.dumps(ev) + "\n"
                f.write(line)
                if random.random() < 0.02: f.write(line)          # ~2 % doublons
    else:
        from kafka import KafkaProducer
        prod = KafkaProducer(bootstrap_servers="kafka:9092",
                             value_serializer=lambda v: json.dumps(v).encode())
        n = int(time.time())          # évite de réutiliser des order_id après redémarrage
        while True:
            ev = make_event(rests, weights, n, datetime.now(timezone.utc)); n += 1
            prod.send("orders", key=ev["order_id"].encode(), value=ev)
            if random.random() < 0.02: prod.send("orders", key=ev["order_id"].encode(), value=ev)
            time.sleep(1 / a.rate)