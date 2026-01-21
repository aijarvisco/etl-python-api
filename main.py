import os
from functools import lru_cache

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from supabase import Client, create_client

load_dotenv()

app = FastAPI()


@lru_cache
def get_supabase() -> Client:
    """Lazily initialize Supabase client (cached after first call)."""
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    if not url or not key:
        raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set")
    return create_client(url, key)


@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI + uv"}


@app.get("/health")
def get_health():
    return {"code": "200", "message": "API is healthy"}


@app.get("/customers")
def query_customers():
    """Query customers table"""
    try:
        response = get_supabase().table("customers").select("*").limit(10).execute()
        return {"data": response.data, "count": len(response.data)}
    except Exception as e:
        return {"error": str(e)}


@app.get("/customers/{id}")
def query_customer_by_id(id: int):
    """Query customers table by ID"""
    try:
        response = (
            get_supabase().table("customers").select("*").eq("cust_id", id).execute()
        )
        return {"data": response.data, "count": len(response.data)}
    except Exception as e:
        return {"error": str(e)}


@app.get("/customers/{id}/transactions")
def query_customer_orders(id: int):
    """Query transactions table by customer ID"""
    try:
        response = (
            get_supabase()
            .table("Retail Store Sales")
            .select("*")
            .eq("cust_id", id)
            .execute()
        )
        return {"data": response.data, "count": len(response.data)}
    except Exception as e:
        return {"error": str(e)}


@app.get("/transactions")
def query_transactions():
    """Query transactions table"""
    try:
        response = get_supabase().table("Retail Store Sales").select("*").execute()
        return {"data": response.data, "count": len(response.data)}
    except Exception as e:
        return {"error": str(e)}


@app.get("/transactions/{id}")
def query_transaction_by_id(id: int):
    """Query transactions table by ID"""
    try:
        response = (
            get_supabase()
            .table("Retail Store Sales")
            .select("*")
            .eq("transaction_id", id)
            .execute()
        )
        return {"data": response.data, "count": len(response.data)}
    except Exception as e:
        return {"error": str(e)}
