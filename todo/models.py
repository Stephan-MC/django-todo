from asyncio.base_futures import _PENDING
from enum import Enum

from django.db import models


class TaskStatus(Enum):
    DONE = ("DONE",)
    PENDING = "PENDING"


class Task(models.Model):
    name = models.TextField()
    description = models.TextField()
    status = models.TextField(choices=TaskStatus._member_map_)
    deadline = models.DateTimeField()

    def __str__(self):
        return ""
