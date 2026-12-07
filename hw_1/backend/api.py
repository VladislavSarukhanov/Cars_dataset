import pandas as pd
from fastapi import FastAPI


app = FastAPI(title="Автомобили")

@app.get("/")
def root():
    return {"Message": "Сервер работает"}

@app.get("/health")
def health():
    return {"Status": "OK"}

@app.get('/load_data')
def load_data():
    df = pd.read_csv("data/cars_dataset.csv")
    df = df.astype(object).where(df.notna(), None)
    return df.to_dict(orient='records')

wish: set[str] = set()

@app.get('/get_wish')
def get_wish():
    return wish

@app.post('/add_wish')
def add_wish(df: dict):
    wish.add(df['vehicle_id'])
    return f'Добавлено: {df['vehicle_id']}'

@app.delete('/del_wish')
def del_wish(df: dict):
    wish.discard(df['vehicle_id'])
    return f'Удалено: {df['vehicle_id']}'