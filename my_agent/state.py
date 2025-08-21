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
from pydantic import BaseModel,Field
from typing import TypedDict
from typing_extensions import Annotated

class OverallState(TypedDict):
    curl: str = Annotated[str, "curl指令"]
    result: str = Annotated[str, "curl执行结果"]


class InputState(TypedDict):
    curl: str = Annotated[str, "curl指令"]


class OutputState(TypedDict):
    result: str = Annotated[str, "curl执行结果"]