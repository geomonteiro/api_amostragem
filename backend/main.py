
from fastapi import FastAPI, HTTPException, Query, Request, Response
from fastapi.middleware.cors import CORSMiddleware
# from asgi_correlation_id import CorrelationIdMiddleware
# import structlog
import uuid
from typing import Optional
import math
import urllib.parse
from .config import settings
from .models import campanha_tb, campanha_aba2_tb, campanha_aba3_tb, table_campanha_pontos_tb, umidade_tb,labware_au,labware_cu,labware_fe,labware_pb,labware_s
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def raiz():
    







    return {"message": "Hello World"}