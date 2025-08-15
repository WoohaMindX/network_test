# -*- coding utf-8 -*-
"""
_________________________________
@ File: state.py
@ Author: yuhui
@ Email: 827823753@qq.com
@ Created Time: 2025/8/15 9:32
@ Product: PyCharm
@ Description: 
_________________________________
"""
from pydantic import BaseModel


class OverallState(BaseModel):
    url: str
    result: str


class InputState(BaseModel):
    url: str


class OutputState(BaseModel):
    result: str