import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import AsyncMongoClient


load_dotenv(Path(__file__).resolve().parent.parent / "atlas-credentials.env")

client = AsyncMongoClient(os.environ["MONGODB_URI"], tz_aware=True)
database = client[os.getenv("MONGODB_DATABASE", "jump_bank")]


async def connect_database() -> None:
    await client.admin.command("ping")
    await database["customers"].create_index(
        "email",
        unique=True,
        name="unique_customer_email",
    )


async def close_database() -> None:
    await client.close()


def get_database():
    return database
