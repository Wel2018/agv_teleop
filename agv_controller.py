import asyncio
import json
import threading
import time

import aiohttp
import websockets
from toolbox.qt import qtbase
from toolbox.qt.common.debug import enable_debugpy
from toolbox.core.log import printc
from .api import RobotRuntimeApi as api


class AgvController(qtbase.QAsyncTask):
    """遥控模式：底盘速度控制"""
    # sig_agv_curr = qtbase.Signal()
    
    def __init__(self):
        super().__init__()
        self.is_run = True
        self.intv = 30   # ms
        self.linear_v = 0
        self.angular_v = 0

    # @enable_debugpy(1)
    def run(self):
        self.msleep(2000)
        while self.is_run:
            self.msleep(500)
            api.agv_move_cmd(self.linear_v, self.angular_v)
