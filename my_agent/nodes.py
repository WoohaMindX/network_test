# -*- coding utf-8 -*-
"""
_________________________________
@ File: nodes.py
@ Author: yuhui
@ Email: 827823753@qq.com
@ Created Time: 2025/8/15 10:13
@ Product: PyCharm
@ Description: 
_________________________________
"""
import asyncio

from my_agent.state import OutputState, InputState


async def exec_curl(state: InputState) -> OutputState:
    proc = await asyncio.create_subprocess_shell(
        f"curl -vi {state.url}",
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )
    stdout, stderr = await proc.communicate()
    if stdout:
        return OutputState(result=stdout.decode())
    if stderr:
        return OutputState(result=stderr.decode())
    raise ValueError("no output")