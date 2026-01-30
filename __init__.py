"""agv teleop"""

from toolbox.qt import qtbase
from .version import __version__
from .version import __update_timestamp__


q_appcfg = qtbase.QAppConfig(
    name = "AGV SLAMTEC Hermes PRO MAX Teleop",
    name_en = "AGV SLAMTEC Hermes PRO MAX Teleop",
    date = __update_timestamp__,
    version = __version__,
    fontsize = 14,
    slot="agv_teleop",
    APPCFG_DICT=qtbase.get_appcfg(__file__),
)

APPCFG = q_appcfg.APPCFG_DICT
AGV_IP = APPCFG['AGV_IP']
AGV_PORT = APPCFG['AGV_PORT']
