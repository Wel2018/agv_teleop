import os
import sys
import threading
import time
import json
import requests
from toolbox.core.log import LogHelper, printc
from loguru import logger
from toolbox.core.file_op import open_local_file
from toolbox.qt import qtbase
from .ui_form import Ui_DemoWindow
from . import q_appcfg
from . import AGV_IP, AGV_PORT
from .agv_controller import AgvController
from .util import set_layout_visible, set_layout_enabled
import functools
from .api import RobotRuntimeApi as api


class MainWindow(qtbase.QApp):
    # 定时器和线程名称
    TH_CTL_MODE = "teleop_ctl_mode"
    TIMER_ROBOT_STATE = "robot_state"

    is_quit_confirm = 0  # 程序退出确认
    is_keyboard_ctrl = 1  # 键盘控制开关
    is_debug = 0
    VERBOSE = q_appcfg.VERBOSE

    def pre_init(self):
        return super().pre_init()
    
    def post_init(self):
        ui = self.ui

        self.set_theme("blue")

        # 绑定点击事件
        self.bind_clicked(ui.btn_clear, self.clean_log)
        self.bind_clicked(ui.btn_setting, self.setting)

        # 线速度、角速度
        self.pos_vel = ui.step_posi.value()
        self.rot_vel = ui.step_angle.value()
        self.is_spacemouse_running = 0

        self.max_duration = 1000*60
        # self.keys_pressed = set()
        
        # # 在 lambda 表达式中不能使用赋值语句
        # 修改键盘控制模式下的速度
        self.bind_val_changed(
            ui.step_posi, 
            lambda val: \
                setattr(self, 'pos_vel', round(val,3))
        )
        
        self.bind_val_changed(
            ui.step_angle, 
            lambda val: \
                setattr(self, 'rot_vel', round(val,3))
        )

        # init ok
        self.add_log("初始化完成", color="green")

        # self.agv_controller = AgvController()
        # self.agv_controller.start()
  
    def setting(self):
         """打开配置"""
         b = os.path.dirname(__file__)
         open_local_file(os.path.join(b, "appcfg.yaml"), is_relative=1)

    def __init__(self, parent = None):
        ui = self.ui = Ui_DemoWindow()
        super().__init__(ui, parent, q_appcfg)
        self.pre_init()
        self.init(ui_logger=ui.txt_log, logger=logger)
        self.post_init()
   
    def keyPressEvent(self, event: qtbase.QKeyEvent):
        """按下按键：键盘打开 caps lock 模式，可以实现长按模式
        （即按住 A，只会触发一次 keyPressEvent，不会连续触发，松开也是只触发一次）
        - 键盘长按会在第一次 isAutoRepeat=False, 之后是 True
        """
        key = event.key()
        if event.isAutoRepeat():
            return
        self.keys_pressed.add(key)

        # 检查组合键逻辑
        self.check_keys()

    def keyReleaseEvent(self, event: qtbase.QKeyEvent):
        key = event.key()
        if event.isAutoRepeat():
            return
        if key in self.keys_pressed:
            self.keys_pressed.remove(key)
        self.check_keys()

    def get_agv_speed(self):
        """获取当前速度"""
        self.pos_vel = 1 #self.ui.step_posi.value()
        self.rot_vel = 1 #self.ui.step_angle.value()
        return self.pos_vel, self.rot_vel

    def check_keys(self):
        """根据当前按下的键执行操作"""
        v1, v2 = self.get_agv_speed()
        
        # 按键
        W = qtbase.qt_keys.Key_W
        S = qtbase.qt_keys.Key_S
        A = qtbase.qt_keys.Key_A
        D = qtbase.qt_keys.Key_D
        F4 = qtbase.qt_keys.Key_F4
        F5 = qtbase.qt_keys.Key_F5
        F6 = qtbase.qt_keys.Key_F6
        F11 = qtbase.qt_keys.Key_F11
        ALT = qtbase.qt_keys.Key_Alt
        CTL = qtbase.qt_keys.Key_Control
        ESC = qtbase.qt_keys.Key_Escape
        KS = list(self.keys_pressed)

        if ESC in KS:
            self.print("退出")
            self.close()
            return
        
        if F11 in KS:
            self.print("切换显示模式")
            # self.show_triggered(qtbase.QAppShowMode.full, qtbase.QAppShowMode.normal)
            return
        
        def all_in_keys(ks: list, target_ks: list):
            return all(k in target_ks for k in ks)
        
        def any_in_keys(ks: list, target_ks: list):
            return any(k in target_ks for k in ks)
        
        agv_move_flag = any_in_keys(KS, [W, S, A, D])
        
        # 没有任何移动操作
        if not agv_move_flag:
            self.v1 = .0
            self.v2 = .0
            self.sync_agv_move(KS)
            return
        
        # 多按键安全检查
        # 1、不允许同时按下 W/S
        # 2、不允许同时按下 A/D
        if all_in_keys([W, S], KS):
            self.v1 = .0
            self.v2 = .0
            return
        
        if all_in_keys([A, D], KS):
            self.v1 = .0
            self.v2 = .0
            return

        # 支持多按键
        self.v1 = (W in KS) * v1 - (S in KS) * v1
        self.v2 = (A in KS) * v2 - (D in KS) * v2

        self.sync_agv_move(KS)
        self.print(f"v1={self.v1} v2={self.v2}")

    def sync_agv_move(self, KS: list):
        self.ui.msg.setText(f"遥操作 线速度={self.v1} 角速度={self.v2}")
        # 将速度同步给 agv 控制器
        # if self.agv_controller:
        #     self.agv_controller.linear_v = self.v1
        #     self.agv_controller.angular_v = self.v2
        api.agv_move_cmd(self.v1, self.v2, 1000*60)
    
    
def main():
    LogHelper.init(q_appcfg.slot)
    printc(f"q_appcfg={q_appcfg}")
    qapp = qtbase.QApplication(sys.argv)
    # 设置全局默认字体
    qapp.setFont(qtbase.QFont("微软雅黑", 11))
    mapp = MainWindow()
    mapp.show()
    sys.exit(qapp.exec())
