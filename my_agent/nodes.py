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
import json

async def exec_curl(state: InputState) -> OutputState:

    # if state.url and state.body and state.header:
    #     cmdstr = f"curl -vi {state.url} -H '{state.header}' -d '{json.dumps(state.body)}'"
    # elif state.url and state.body:
    #     cmdstr = f"curl -vi {state.url} -d '{json.dumps(state.body)}'"
    # elif state.url and state.header:
    #     cmdstr = f"curl -vi {state.url} -H '{state.header}'"
    # else:
    #     cmdstr = f"curl -vi {state.url}"
    # cmdstr = f"{state.url}"
    proc = await asyncio.create_subprocess_shell(
        cmd=state["curl"],
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )
    stdout, stderr = await proc.communicate()
    if stdout:
        return OutputState(result="结果："+stdout.decode())
    if stderr:
        return OutputState(result="错误："+stderr.decode())
    raise ValueError("no output")