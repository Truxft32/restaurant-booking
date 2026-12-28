from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Table:
    number: int
    seats: int
    zone: str = "main"


@dataclass
class Booking:
    id: int
    table: int
    guest: str
    phone: str
    guests: int
    start: datetime
    end: datetime
    status: str = "confirmed"
