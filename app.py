import os
import sys
import threading
import time
import json
import requests
from toolbox.core.log import LogHelper, printc
from loguru import logger
from toolbox.core.file_op import open_local_file
from toolbox.qt import qtbase_future as qtbase
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt
from .ui_form import Ui_DemoWindow
from . import q_appcfg
from . import AGV_IP, AGV_PORT
from .agv_controller import AgvController
from .util import set_layout_visible, set_layout_enabled
import functools
from .api import RobotRuntimeApi as api


class POIWidget(QWidget):
    """
    自定义地图点位显示组件
    第一行显示display_name（黑色），第二行显示x、y、yaw等数据（灰色）
    """
    def __init__(self, poi_info, parent=None):
        super().__init__(parent)
        self.poi_info = poi_info
        self.setup_ui()
    
    def setup_ui(self):
        """设置UI布局"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)
        
        # 第一行：display_name（加粗）
        display_name = self.poi_info.get("metadata", {}).get("display_name", "未知点位")
        self.name_label = QLabel(display_name)
        self.name_label.setStyleSheet("font-weight: bold;")
        layout.addWidget(self.name_label)
        
        # 第二行：x、y、yaw数据（灰色）
        pose = self.poi_info.get("pose", {})
        x = pose.get("x", 0.0)
        y = pose.get("y", 0.0)
        yaw = pose.get("yaw", 0.0)
        
        self.data_label = QLabel(f"x: {x:.2f}, y: {y:.2f}, yaw: {yaw:.2f}")
        self.data_label.setStyleSheet("color: gray; font-size: 10px;")
        layout.addWidget(self.data_label)
        
        # 设置组件大小策略
        self.setMinimumHeight(50)


class MainWindow(qtbase.QApp):
    is_debug = 0
    VERBOSE = q_appcfg.VERBOSE
    
    def init_after(self):
        ui = self.ui

        self.set_main_app(q_appcfg, is_set_theme=0)
        self.set_logger(self.ui.txt_log, logger)
        # self.set_font("微软雅黑", self.fontsize)
        # 绑定点击事件
        qtbase.bind_clicked(ui.btn_clear, self.clean_ui_log)
        qtbase.bind_clicked(ui.btn_setting, self.setting)
        qtbase.bind_clicked(ui.btn_test_connection, self.test_connection)
        qtbase.bind_clicked(ui.btn_add, self.add_point)
        qtbase.bind_clicked(ui.btn_charge, self.go_charge)
        qtbase.bind_clicked(ui.btn_go, self.go)
        # qtbase.bind_clicked(ui.btn_test_connection, self.get_map_pois)  # 测试连接时同时获取地图点位
        self.max_duration = 1000*60

        # 绑定dest_list的点击事件
        ui.dest_list.itemClicked.connect(self.on_poi_clicked)
        
        # 启动定位姿态获取线程
        self.start_pose_thread()

        # 启动地图点位获取线程
        # self.start_poi_thread()
        self.add_timer("get_map_pois", 5000, self.get_map_pois, 1)

        # init ok
        self.print("初始化完成", ui_color="green")
        self.get_map_pois()
  
    def setting(self):
         """打开配置"""
         b = os.path.dirname(__file__)
         open_local_file(os.path.join(b, "appcfg.yaml"), is_relative=1)

    def __init__(self, parent = None):
        ui = self.ui = Ui_DemoWindow()
        super().__init__(ui, parent)
    
    def init_before(self):
        # 初始化线程相关变量
        self.pose_thread = None
        self.pose_thread_running = False
        self.poi_thread = None
        self.poi_thread_running = False
        self.pois = []
    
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
        # self.print(f"v1={self.v1} v2={self.v2}")

    def sync_agv_move(self, KS: list):  # noqa: ARG002, N803
        # self.ui.msg.setText(f"遥操作 线速度={self.v1} 角速度={self.v2}")
        # 将速度同步给 agv 控制器
        # if self.agv_controller:
        #     self.agv_controller.linear_v = self.v1
        #     self.agv_controller.angular_v = self.v2
        api.agv_move_cmd(self.v1, self.v2, 1000*60)
    
    def test_connection(self):
        """测试与AGV服务器的连接"""
        ui = self.ui
        server_url = ui.api_url.text().strip()
        
        if not server_url:
            self.msgbox("错误", "请先输入服务器URL")
            return
        
        try:
            # 使用api模块的get_robot_info方法获取机器人信息，并传递用户输入的服务器URL
            robot_info = api.get_robot_info(server_url)
            
            if robot_info:
                self.msgbox(f"机器人信息：\n{json.dumps(robot_info, indent=2, ensure_ascii=False)}", "机器人信息")
            else:
                self.msgbox("获取机器人信息失败，请检查服务器连接", "连接失败")
        
        except Exception as e:
            self.msgbox( f"发生错误：{str(e)}", "连接错误")
    
    def start_pose_thread(self):
        """启动定位姿态获取线程"""
        self.pose_thread_running = True
        self.pose_thread = threading.Thread(target=self._pose_thread_func)
        self.pose_thread.daemon = True  # 设置为守护线程，主程序退出时自动结束
        self.pose_thread.start()
    
    def _pose_thread_func(self):
        """定位姿态获取线程函数"""
        while self.pose_thread_running:
            try:
                # 获取当前设置的服务器URL
                server_url = self.ui.api_url.text().strip()
                
                if not server_url:
                    # 如果没有设置URL，使用默认值
                    server_url = None
                
                # 请求定位姿态接口
                pose_info = api.get_localization_pose(server_url)
                self.ui.pos.setText(f"X: {pose_info['x']:.2f} Y: {pose_info['y']:.2f} Yaw: {pose_info['yaw']:.2f}")
                
                # 更新UI颜色
                if pose_info:
                    # 请求成功，设置为绿色
                    self._set_ready_color("green")
                else:
                    # 请求失败，设置为红色
                    self._set_ready_color("red")
            
            except Exception as e:
                # 发生错误，设置为红色
                self._set_ready_color("red")
                print(f"定位姿态获取线程错误：{str(e)}")
            
            # 等待1秒
            time.sleep(1)
    
    def _set_ready_color(self, color):
        """设置ready标签的颜色"""
        ui = self.ui
        if color == "green":
            ui.ready.setStyleSheet("color: green;")
        elif color == "red":
            ui.ready.setStyleSheet("color: red;")
    
    def get_map_pois(self):
        """获取地图点位信息并显示在dest_list中"""
        ui = self.ui
        server_url = ui.api_url.text().strip()
        
        if not server_url:
            server_url = None
        
        try:
            # 请求地图点位接口
            pois: list = api.get_map_pois(server_url)
            
            if pois:
                # self.print(f"获取地图点位信息成功：{pois}", ui_color="green")
                # 更新列表（直接在主线程中执行）
                self.pois = pois
                self._update_poi_list(pois)
            else:
                self.print("获取地图点位信息失败", ui_color="red")
                
        except Exception as e:
            self.print(f"获取地图点位信息时发生错误：{str(e)}", ui_color="red")
    

    def on_poi_clicked(self, item):
        """点击地图点位时的处理函数"""
        # 获取点击的点位信息
        poi = item.data(Qt.ItemDataRole.UserRole)
        
        if poi:
            # 在dest输入框中显示点位信息
            ui = self.ui
            display_name = poi.get("metadata", {}).get("display_name", "未知点位")
            pose = poi.get("pose", {})
            x = pose.get("x", 0.0)
            y = pose.get("y", 0.0)
            yaw = pose.get("yaw", 0.0)
            
            # 格式化为JSON字符串显示
            poi_str = json.dumps({
                "id": poi.get("id", ""),
                "display_name": display_name,
                "x": x,
                "y": y,
                "yaw": yaw
            }, indent=2, ensure_ascii=False)
            
            # ui.dest.setText(poi_str)
            ui.dest.setText(display_name)
            
    
    # def start_poi_thread(self):
    #     """启动地图点位获取线程"""
    #     self.poi_thread_running = True
    #     self.poi_thread = threading.Thread(target=self._poi_thread_func)
    #     self.poi_thread.daemon = True  # 设置为守护线程，主程序退出时自动结束
    #     self.poi_thread.start()

    
    def _poi_thread_func(self):
        """地图点位获取线程函数"""
        while self.poi_thread_running:
            try:
                # 获取当前设置的服务器URL
                server_url = self.ui.api_url.text().strip()
                
                if not server_url:
                    # 如果没有设置URL，使用默认值
                    server_url = None
                
                # 请求地图点位接口
                pois = api.get_map_pois(server_url)
                
                # 将UI更新操作切换到主线程
                if pois:
                    self._update_poi_list(pois)
                else:
                    self.print("获取地图点位信息失败", ui_color="red")
                    
            except Exception as e:
                self.print(f"获取地图点位信息时发生错误：{str(e)}", ui_color="red")
                print(f"地图点位获取线程错误：{str(e)}")
            
            # 每5秒更新一次地图点位信息
            time.sleep(5)

    def _update_poi_list(self, pois):
        """更新地图点位列表（在主线程中执行）"""
        ui = self.ui
        
        # 清空现有列表
        ui.dest_list.clear()
        
        # 添加新的点位信息
        for poi in pois:
            # 创建自定义组件
            poi_widget = POIWidget(poi, parent=self)
            
            # 创建列表项
            item = qtbase.QListWidgetItem()
            item.setData(Qt.ItemDataRole.UserRole, poi)  # 存储完整的poi信息
            item.setSizeHint(poi_widget.sizeHint())
            
            # 添加到列表
            ui.dest_list.addItem(item)
            ui.dest_list.setItemWidget(item, poi_widget)
            
        self.print(f"成功获取{len(pois)}个地图点位", ui_color="green")
    
    def closeEvent(self, event):
        """窗口关闭事件处理"""
        # 停止线程
        self.pose_thread_running = False
        self.poi_thread_running = False
        
        if self.pose_thread:
            self.pose_thread.join(timeout=1)  # 等待线程结束
        
        if self.poi_thread:
            self.poi_thread.join(timeout=1)  # 等待线程结束
            
        super().closeEvent(event)


    def add_point(self):
        """添加地图点位"""
        ui = self.ui
        display_name = ui.dest.text().strip()
        # poi_type = ui.poi_type.text().strip()
        
        if not api.add_poi(display_name=display_name):
            self.print("添加地图点位失败", ui_color="red")
            return
        
        self.print("添加地图点位成功", ui_color="green")
        # 刷新地图点位列表
        self.get_map_pois()

    def go_charge(self):
        """前往充电桩"""
        if not api.agv_go_home_cmd():
            self.print("前往充电桩失败", ui_color="red")
            return
        
        self.print("前往充电桩成功", ui_color="green")
        
        # 刷新地图点位列表
    def go(self):
        """前往目标点位"""
        ui = self.ui
        display_name = ui.dest.text().strip()
        # if display_name in self.pois
        x = 0
        y = 0
        z = 0
        for poi in self.pois:
            if poi["metadata"]["display_name"] == display_name:
                x = poi['pose']["x"]
                y = poi['pose']["y"]
                yaw = poi['pose']["yaw"]
                break
        
        if not api.agv_nav_cmd(x=x, y=y, yaw=yaw):
            self.print("前往目标点位失败", ui_color="red")
            return
        
        self.print("前往目标点位成功", ui_color="green")
        

    
def main():
    LogHelper.init(q_appcfg.slot)
    printc(f"q_appcfg={q_appcfg}")
    qapp = qtbase.QApplication(sys.argv)
    mapp = MainWindow()
    mapp.show()
    sys.exit(qapp.exec())
