from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_numbers_b(db: Session, raw_data: schemas.PostNumbersB):
    num3: Union[int, float] = raw_data.num3
    num4: Union[int, float] = raw_data.num4

    record_to_be_added = {"num3": num3, "num4": num4}
    new_numbers_b = models.NumbersB(**record_to_be_added)
    db.add(new_numbers_b)
    db.commit()
    db.refresh(new_numbers_b)
    numbers_b_inserted_record = new_numbers_b.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"numbers_b_inserted_record": numbers_b_inserted_record},
    }
    return res


async def post_numbers_a(db: Session, raw_data: schemas.PostNumbersA):
    num1: Union[int, float] = raw_data.num1
    num2: Union[int, float] = raw_data.num2

    record_to_be_added = {"num1": num1, "num2": num2}
    new_numbers_a = models.NumbersA(**record_to_be_added)
    db.add(new_numbers_a)
    db.commit()
    db.refresh(new_numbers_a)
    numbers_a_inserted_record = new_numbers_a.to_dict()

    random_no = random.randint(int(num1), int(2))

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "random_no": random_no,
            "numbers_a_inserted_record": numbers_a_inserted_record,
        },
    }
    return res
