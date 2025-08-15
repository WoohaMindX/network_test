# -*- coding utf-8 -*-
"""
_________________________________
@ File: agent.py
@ Author: yuhui
@ Email: 827823753@qq.com
@ Created Time: 2025/8/15 9:30
@ Product: PyCharm
@ Description: 
_________________________________
"""
from langgraph.graph import StateGraph

from my_agent.nodes import exec_curl
from my_agent.state import OverallState, InputState, OutputState

builder = StateGraph(OverallState, input_schema=InputState, output_schema=OutputState)

builder.add_node("network-test", exec_curl)

builder.set_entry_point("network-test")

graph = builder.compile()