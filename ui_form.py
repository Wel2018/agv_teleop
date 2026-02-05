# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QDoubleSpinBox, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QListWidget, QListWidgetItem,
    QMainWindow, QPlainTextEdit, QPushButton, QSizePolicy,
    QSpacerItem, QStatusBar, QVBoxLayout, QWidget)

class Ui_DemoWindow(object):
    def setupUi(self, DemoWindow):
        if not DemoWindow.objectName():
            DemoWindow.setObjectName(u"DemoWindow")
        DemoWindow.resize(733, 551)
        font = QFont()
        font.setFamilies([u"Microsoft YaHei"])
        font.setPointSize(9)
        DemoWindow.setFont(font)
        self.act_setting = QAction(DemoWindow)
        self.act_setting.setObjectName(u"act_setting")
        self.act_setting.setMenuRole(QAction.MenuRole.PreferencesRole)
        self.act_gripper = QAction(DemoWindow)
        self.act_gripper.setObjectName(u"act_gripper")
        self.act_gripper.setMenuRole(QAction.MenuRole.NoRole)
        self.centralwidget = QWidget(DemoWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.btn_setting = QPushButton(self.centralwidget)
        self.btn_setting.setObjectName(u"btn_setting")
        self.btn_setting.setEnabled(True)
        self.btn_setting.setCheckable(False)
        self.btn_setting.setAutoDefault(False)
        self.btn_setting.setFlat(True)

        self.horizontalLayout_2.addWidget(self.btn_setting)

        self.btn_stop = QPushButton(self.centralwidget)
        self.btn_stop.setObjectName(u"btn_stop")
        self.btn_stop.setFlat(True)

        self.horizontalLayout_2.addWidget(self.btn_stop)

        self.btn_recover = QPushButton(self.centralwidget)
        self.btn_recover.setObjectName(u"btn_recover")
        self.btn_recover.setFlat(True)

        self.horizontalLayout_2.addWidget(self.btn_recover)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_5)


        self.gridLayout.addLayout(self.horizontalLayout_2, 0, 0, 1, 1)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")

        self.horizontalLayout_3.addWidget(self.label)

        self.api_url = QLineEdit(self.centralwidget)
        self.api_url.setObjectName(u"api_url")

        self.horizontalLayout_3.addWidget(self.api_url)

        self.btn_test_connection = QPushButton(self.centralwidget)
        self.btn_test_connection.setObjectName(u"btn_test_connection")

        self.horizontalLayout_3.addWidget(self.btn_test_connection)

        self.label_5 = QLabel(self.centralwidget)
        self.label_5.setObjectName(u"label_5")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_5.sizePolicy().hasHeightForWidth())
        self.label_5.setSizePolicy(sizePolicy)

        self.horizontalLayout_3.addWidget(self.label_5)

        self.vel = QDoubleSpinBox(self.centralwidget)
        self.vel.setObjectName(u"vel")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.vel.sizePolicy().hasHeightForWidth())
        self.vel.setSizePolicy(sizePolicy1)
        self.vel.setDecimals(2)
        self.vel.setMinimum(-10.000000000000000)
        self.vel.setMaximum(10.000000000000000)
        self.vel.setSingleStep(0.010000000000000)
        self.vel.setValue(0.010000000000000)

        self.horizontalLayout_3.addWidget(self.vel)


        self.gridLayout.addLayout(self.horizontalLayout_3, 1, 0, 1, 1)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.txt_log = QPlainTextEdit(self.centralwidget)
        self.txt_log.setObjectName(u"txt_log")
        self.txt_log.setReadOnly(True)

        self.verticalLayout.addWidget(self.txt_log)

        self.btn_clear = QPushButton(self.centralwidget)
        self.btn_clear.setObjectName(u"btn_clear")
        font1 = QFont()
        font1.setFamilies([u"Microsoft YaHei"])
        font1.setPointSize(8)
        font1.setBold(True)
        self.btn_clear.setFont(font1)
        self.btn_clear.setFlat(True)

        self.verticalLayout.addWidget(self.btn_clear)


        self.horizontalLayout_5.addLayout(self.verticalLayout)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout_2.addWidget(self.label_2)

        self.dest_list = QListWidget(self.centralwidget)
        self.dest_list.setObjectName(u"dest_list")

        self.verticalLayout_2.addWidget(self.dest_list)

        self.dest = QLineEdit(self.centralwidget)
        self.dest.setObjectName(u"dest")

        self.verticalLayout_2.addWidget(self.dest)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.btn_add = QPushButton(self.centralwidget)
        self.btn_add.setObjectName(u"btn_add")

        self.horizontalLayout.addWidget(self.btn_add)

        self.btn_go = QPushButton(self.centralwidget)
        self.btn_go.setObjectName(u"btn_go")

        self.horizontalLayout.addWidget(self.btn_go)

        self.btn_charge = QPushButton(self.centralwidget)
        self.btn_charge.setObjectName(u"btn_charge")

        self.horizontalLayout.addWidget(self.btn_charge)


        self.verticalLayout_2.addLayout(self.horizontalLayout)


        self.horizontalLayout_5.addLayout(self.verticalLayout_2)


        self.gridLayout.addLayout(self.horizontalLayout_5, 2, 0, 1, 1)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_4.addWidget(self.label_3)

        self.ctl_state = QLineEdit(self.centralwidget)
        self.ctl_state.setObjectName(u"ctl_state")
        self.ctl_state.setEnabled(False)
        self.ctl_state.setMaximumSize(QSize(150, 16777215))
        font2 = QFont()
        font2.setFamilies([u"Microsoft YaHei"])
        font2.setPointSize(12)
        font2.setBold(True)
        self.ctl_state.setFont(font2)
        self.ctl_state.setReadOnly(True)

        self.horizontalLayout_4.addWidget(self.ctl_state)

        self.pos = QLabel(self.centralwidget)
        self.pos.setObjectName(u"pos")

        self.horizontalLayout_4.addWidget(self.pos)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_2)

        self.ready = QLabel(self.centralwidget)
        self.ready.setObjectName(u"ready")

        self.horizontalLayout_4.addWidget(self.ready)


        self.gridLayout.addLayout(self.horizontalLayout_4, 3, 0, 1, 1)

        DemoWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(DemoWindow)
        self.statusbar.setObjectName(u"statusbar")
        DemoWindow.setStatusBar(self.statusbar)

        self.retranslateUi(DemoWindow)

        QMetaObject.connectSlotsByName(DemoWindow)
    # setupUi

    def retranslateUi(self, DemoWindow):
        DemoWindow.setWindowTitle("")
        self.act_setting.setText(QCoreApplication.translate("DemoWindow", u"\u8bbe\u7f6e", None))
#if QT_CONFIG(tooltip)
        self.act_setting.setToolTip(QCoreApplication.translate("DemoWindow", u"\u6253\u5f00\u8bbe\u7f6e\u9875", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(shortcut)
        self.act_setting.setShortcut(QCoreApplication.translate("DemoWindow", u"Ctrl+,", None))
#endif // QT_CONFIG(shortcut)
        self.act_gripper.setText(QCoreApplication.translate("DemoWindow", u"\u5939\u722a\u5f00\u5408", None))
#if QT_CONFIG(tooltip)
        self.btn_setting.setToolTip(QCoreApplication.translate("DemoWindow", u"\u4fee\u6539\u5feb\u6377\u952e\u548c\u521d\u59cb\u5316\u865a\u62df\u73af\u5883\u72b6\u6001", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(statustip)
        self.btn_setting.setStatusTip(QCoreApplication.translate("DemoWindow", u"\u4fee\u6539\u5feb\u6377\u952e\u548c\u521d\u59cb\u5316\u865a\u62df\u73af\u5883\u72b6\u6001", None))
#endif // QT_CONFIG(statustip)
        self.btn_setting.setText(QCoreApplication.translate("DemoWindow", u"Settings", None))
        self.btn_stop.setText(QCoreApplication.translate("DemoWindow", u"Stop", None))
        self.btn_recover.setText(QCoreApplication.translate("DemoWindow", u"Recovery", None))
        self.label.setText(QCoreApplication.translate("DemoWindow", u"Server URL", None))
        self.api_url.setText(QCoreApplication.translate("DemoWindow", u"http://192.168.11.1:1448", None))
        self.btn_test_connection.setText(QCoreApplication.translate("DemoWindow", u"Test Connection", None))
        self.label_5.setText(QCoreApplication.translate("DemoWindow", u"Speed", None))
        self.btn_clear.setText(QCoreApplication.translate("DemoWindow", u"x", None))
        self.label_2.setText(QCoreApplication.translate("DemoWindow", u"Select Destination", None))
        self.btn_add.setText(QCoreApplication.translate("DemoWindow", u"Add", None))
        self.btn_go.setText(QCoreApplication.translate("DemoWindow", u"Go", None))
        self.btn_charge.setText(QCoreApplication.translate("DemoWindow", u"Return Charge", None))
        self.label_3.setText(QCoreApplication.translate("DemoWindow", u"Keyboard teleop", None))
#if QT_CONFIG(statustip)
        self.ctl_state.setStatusTip(QCoreApplication.translate("DemoWindow", u"\u52fe\u9009\u9065\u64cd\u4f5c\u540e\u5728\u6b64\u663e\u793a\u63a7\u5236\u547d\u4ee4", None))
#endif // QT_CONFIG(statustip)
        self.ctl_state.setText(QCoreApplication.translate("DemoWindow", u"waiting cmd...", None))
        self.pos.setText(QCoreApplication.translate("DemoWindow", u"pos", None))
        self.ready.setText(QCoreApplication.translate("DemoWindow", u"Ready", None))
    # retranslateUi

