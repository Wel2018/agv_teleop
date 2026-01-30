import requests
from toolbox.core.log import printc
from .helper import request_handler
from . import AGV_IP, AGV_PORT


class RobotRuntimeApi:
    """机器人运行时 API"""
    # http://192.168.11.1:1448/index.html

    @staticmethod
    def uri_pre():
        """接口前缀"""
        return f"http://{AGV_IP}:{AGV_PORT}"

    @classmethod
    def agv_move_cmd(cls, linear_v=0, angular_v=0, duration=500, **kwargs):
        """
        AGV运动指令发送函数，通过线速度和角速度匹配theta值
        :param linear_v: 线速度（>0前进，<0后退，=0静止）
        :param angular_v: 角速度（>0左转，<0右转，=0无旋转）
        :param duration: 运动持续时间（ms）
        :param kwargs: 额外扩展参数
        :return: 请求响应结果

        用theta传参控制运动方向，基于我们robotstudio方向键控制theta参考值：
        前进（↑）：0
        后退（↓）：3.14
        原地左转（←）：1.56
        原地右转（→）0：-1.56
        前左转（←↑）：0.785
        前右转（↑→）：-0.785
        后左转（←↓）：2.356
        后右转（↓→）：3.93
        """
        # 1. 初始化theta值
        theta = None
        
        # 2. 根据linear_v和angular_v判断运动方向，匹配对应的theta
        linear_v_zero = abs(linear_v) < 1e-6  # 浮点型判零（避免精度问题）
        angular_v_zero = abs(angular_v) < 1e-6
        
        if linear_v_zero and angular_v_zero:
            # 边界情况：静止，无运动指令
            # print("提示：线速度和角速度均为0，AGV保持静止，不发送运动请求")
            # 终止当前action
            res = requests.delete(
                f"{cls.uri_pre()}/api/core/motion/v1/actions/:current",
                timeout=10
            )
            print(f"终止当前action res={res.text}")
            return res
            return None


        elif not linear_v_zero and angular_v_zero:
            # 纯前进/纯后退（无旋转）
            if linear_v > 0:
                theta = 0.0  # 前进
            else:
                theta = 3.14  # 后退
        elif linear_v_zero and not angular_v_zero:
            # 原地左转/原地右转（无直线运动）
            if angular_v > 0:
                theta = 1.56  # 原地左转
            else:
                theta = -1.56  # 原地右转
        else:
            # 组合运动（直线+旋转）
            if linear_v > 0:
                # 前进+旋转
                if angular_v > 0:
                    theta = 0.785  # 前左转
                else:
                    theta = -0.785  # 前右转
            else:
                # 后退+旋转
                if angular_v > 0:
                    theta = 2.356  # 后左转
                else:
                    theta = 3.93  # 后右转
        
        # 3. 构造请求参数并发送POST请求
        try:
            res = requests.post(
                f"{cls.uri_pre()}/api/core/motion/v1/actions",
                json={
                    "action_name": "slamtec.agent.actions.MoveByAction",
                    "options": {
                        "theta": theta,
                        "duration": duration,  # 运动持续时间（ms）
                        # **kwargs  # 传入额外扩展参数（如果有）
                    },
                },
                timeout=10
            )
            print(f"MoveByAction res={res.text}")
            return res
        except requests.exceptions.Timeout:
            print("错误：请求超时（超过10秒），未收到AGV响应")
            return None
        except requests.exceptions.ConnectionError:
            print("错误：无法连接到AGV接口，请检查网络或接口地址")
            return None
