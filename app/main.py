import hashlib, json, math, os, sqlite3
from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException, Query  # pyright: ignore[reportMissingImports]
from fastapi.responses import FileResponse  # pyright: ignore[reportMissingImports]
from fastapi.staticfiles import StaticFiles  # pyright: ignore[reportMissingImports]

BASE = Path(__file__).resolve().parent.parent
DB_PATH = Path(os.getenv("DB_PATH", BASE / "training_data.db"))
DEMO_FILL = os.getenv("DEMO_FILL", "1") == "1"
state = {}


def make(real: pd.DataFrame, cat_ids: list) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    have = set(real["category"].unique())
    parts = []
    for cid in cat_ids:
        if cid in have:
            continue
        n = 250 if cid <= 9 else 60
        s = real.sample(n, replace=True, random_state=cid).copy()
        s["category"] = cid
        s["cat_recency_months"] = (rng.random(n) ** 1.8) * 180 / 30
        s["customer_id"] = [hashlib.sha256(f"-{cid}-{i}".encode()).hexdigest() for i in range(n)]
        s["demo"] = True
        parts.append(s)
    return pd.concat(parts, ignore_index=True) if parts else real.iloc[0:0]


@asynccontextmanager
async def lifespan(app: FastAPI):
    model = joblib.load(BASE / "models" / "ensemble.joblib")
    features = json.load(open(BASE / "models" / "features.json", encoding="utf-8-sig"))
    cats = json.load(open(BASE / "models" / "categories.json", encoding="utf-8-sig"))

    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found at: {DB_PATH}")
    con = sqlite3.connect(f"{DB_PATH.as_uri()}?mode=ro", uri=True)
    df = pd.read_sql("SELECT * FROM train_data WHERE cat_freq_log > 0", con)
    con.close()
    df["demo"] = False

    if DEMO_FILL:
        df = pd.concat([df, make(df, [int(k) for k in cats])], ignore_index=True)

    df["prob"] = model.predict_proba(df[features])[:, 1]
    df["days_since"] = (df["cat_recency_months"] * 30).round().astype(int)
    state.update(df=df, cats=cats)
    yield


app = FastAPI(title="Repurchase Predictor", lifespan=lifespan)


def cat_info(cid: int):
    return state["cats"].get(str(cid), {"name": f"Category {cid}", "emoji": "📦"})


@app.get("/health")
def health():
    df = state["df"]
    return {"status": "ok", "rows": len(df)}


@app.get("/api/categories")
def categories(days: int = Query(30, ge=1, le=180)):
    df = state["df"]
    sub = df[df["days_since"] <= days]
    g = sub.groupby("category").agg(avg=("prob", "mean"), buyers=("prob", "size"))
    out = []
    for key in state["cats"]:         
        cid = int(key)
        if cid in g.index:
            r = g.loc[cid]
            out.append({"id": cid, **cat_info(cid), "avg_probability": float(r["avg"]),
                        "buyers": int(r["buyers"])})
        else:
            out.append({"id": cid, **cat_info(cid), "avg_probability": 0.0, "buyers": 0})
    return out


@app.get("/api/categories/{cid}/customers")
def customers(cid: int, days: int = Query(30, ge=1, le=180), limit: int = Query(200, ge=1, le=2000)):
    df = state["df"]
    sub = df[(df["category"] == cid) & (df["days_since"] <= days)].sort_values("prob", ascending=False)
    return {
        "total": len(sub),
        "customers": [{"customer_id": r.customer_id, "probability": float(r.prob)}
                      for r in sub.head(limit).itertuples()],
    }


@app.get("/api/customers/{customer_id}")
def customer(customer_id: str, category: int):
    df = state["df"]
    row = df[(df["customer_id"] == customer_id) & (df["category"] == category)]
    if row.empty:
        raise HTTPException(404, "Not found")
    r = row.iloc[0]
    return {
        "customer_id": customer_id,
        **cat_info(category),
        "probability": float(r["prob"]),
        "purchases_in_category": int(round(math.expm1(r["cat_freq_log"]))),
        "spend_share": float(r["cat_spend_share"]),
        "days_since_last": int(r["days_since"]),
        "avg_days_between": float(r["cadence_mean"]),
        "avg_price": float(r["cat_avg_price"]),
        "online_ratio": float(r["cat_online_ratio"]),
        "distinct_categories": int(r["cust_distinct_cats"]),
    }


@app.get("/")
def index():
    return FileResponse(BASE / "app" / "static" / "index.html")


app.mount("/static", StaticFiles(directory=BASE / "app" / "static"), name="static")