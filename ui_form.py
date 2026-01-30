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
from PySide6.QtWidgets import (QApplication, QDoubleSpinBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QPlainTextEdit, QPushButton, QSizePolicy, QSpacerItem,
    QStatusBar, QVBoxLayout, QWidget)

class Ui_DemoWindow(object):
    def setupUi(self, DemoWindow):
        if not DemoWindow.objectName():
            DemoWindow.setObjectName(u"DemoWindow")
        DemoWindow.resize(987, 610)
        font = QFont()
        font.setFamilies([u"Microsoft YaHei"])
        font.setPointSize(11)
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

        self.trigger_mode = QLabel(self.centralwidget)
        self.trigger_mode.setObjectName(u"trigger_mode")

        self.horizontalLayout_2.addWidget(self.trigger_mode)


        self.gridLayout.addLayout(self.horizontalLayout_2, 0, 0, 1, 1)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.msg = QLabel(self.centralwidget)
        self.msg.setObjectName(u"msg")
        self.msg.setFrameShape(QFrame.Shape.StyledPanel)

        self.verticalLayout_3.addWidget(self.msg)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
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


        self.horizontalLayout_7.addLayout(self.verticalLayout)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_9 = QLabel(self.centralwidget)
        self.label_9.setObjectName(u"label_9")
        font2 = QFont()
        font2.setFamilies([u"Microsoft YaHei"])
        font2.setPointSize(12)
        font2.setBold(True)
        self.label_9.setFont(font2)

        self.verticalLayout_2.addWidget(self.label_9)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName(u"label_4")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_4.sizePolicy().hasHeightForWidth())
        self.label_4.setSizePolicy(sizePolicy)

        self.horizontalLayout_8.addWidget(self.label_4)

        self.step_posi = QDoubleSpinBox(self.centralwidget)
        self.step_posi.setObjectName(u"step_posi")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.step_posi.sizePolicy().hasHeightForWidth())
        self.step_posi.setSizePolicy(sizePolicy1)
        self.step_posi.setDecimals(2)
        self.step_posi.setMinimum(-10.000000000000000)
        self.step_posi.setMaximum(10.000000000000000)
        self.step_posi.setSingleStep(0.010000000000000)
        self.step_posi.setValue(0.010000000000000)

        self.horizontalLayout_8.addWidget(self.step_posi)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_5 = QLabel(self.centralwidget)
        self.label_5.setObjectName(u"label_5")
        sizePolicy.setHeightForWidth(self.label_5.sizePolicy().hasHeightForWidth())
        self.label_5.setSizePolicy(sizePolicy)

        self.horizontalLayout_9.addWidget(self.label_5)

        self.step_angle = QDoubleSpinBox(self.centralwidget)
        self.step_angle.setObjectName(u"step_angle")
        sizePolicy1.setHeightForWidth(self.step_angle.sizePolicy().hasHeightForWidth())
        self.step_angle.setSizePolicy(sizePolicy1)
        self.step_angle.setDecimals(2)
        self.step_angle.setMinimum(-10.000000000000000)
        self.step_angle.setMaximum(10.000000000000000)
        self.step_angle.setSingleStep(0.050000000000000)
        self.step_angle.setValue(0.100000000000000)

        self.horizontalLayout_9.addWidget(self.step_angle)


        self.horizontalLayout_8.addLayout(self.horizontalLayout_9)


        self.verticalLayout_2.addLayout(self.horizontalLayout_8)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)


        self.horizontalLayout_7.addLayout(self.verticalLayout_2)

        self.horizontalLayout_7.setStretch(0, 1)
        self.horizontalLayout_7.setStretch(1, 1)

        self.verticalLayout_3.addLayout(self.horizontalLayout_7)

        self.verticalLayout_3.setStretch(1, 2)

        self.gridLayout.addLayout(self.verticalLayout_3, 2, 0, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.ctl_state = QLineEdit(self.centralwidget)
        self.ctl_state.setObjectName(u"ctl_state")
        self.ctl_state.setEnabled(False)
        self.ctl_state.setFont(font2)
        self.ctl_state.setReadOnly(True)

        self.horizontalLayout.addWidget(self.ctl_state)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.gridLayout.addLayout(self.horizontalLayout, 1, 0, 1, 1)

        DemoWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(DemoWindow)
        self.statusbar.setObjectName(u"statusbar")
        DemoWindow.setStatusBar(self.statusbar)

        self.retranslateUi(DemoWindow)

        QMetaObject.connectSlotsByName(DemoWindow)
    # setupUi

    def retranslateUi(self, DemoWindow):
        DemoWindow.setWindowTitle(QCoreApplication.translate("DemoWindow", u"\u6f14\u793a", None))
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
        self.btn_setting.setText(QCoreApplication.translate("DemoWindow", u"\u8bbe\u7f6e", None))
        self.btn_stop.setText(QCoreApplication.translate("DemoWindow", u"\u6025\u505c", None))
        self.btn_recover.setText(QCoreApplication.translate("DemoWindow", u"\u62a5\u9519\u6062\u590d", None))
        self.trigger_mode.setText(QCoreApplication.translate("DemoWindow", u"mode", None))
        self.msg.setText(QCoreApplication.translate("DemoWindow", u"-", None))
        self.btn_clear.setText(QCoreApplication.translate("DemoWindow", u"x \u6e05\u7a7a\u65e5\u5fd7", None))
        self.label_9.setText(QCoreApplication.translate("DemoWindow", u"\u5e95\u76d8\u79fb\u52a8\u901f\u5ea6", None))
        self.label_4.setText(QCoreApplication.translate("DemoWindow", u"\u3010\u952e\u76d8\u3011\u7ebf\u901f\u5ea6", None))
        self.label_5.setText(QCoreApplication.translate("DemoWindow", u"\u89d2\u901f\u5ea6", None))
#if QT_CONFIG(statustip)
        self.ctl_state.setStatusTip(QCoreApplication.translate("DemoWindow", u"\u52fe\u9009\u9065\u64cd\u4f5c\u540e\u5728\u6b64\u663e\u793a\u63a7\u5236\u547d\u4ee4", None))
#endif // QT_CONFIG(statustip)
        self.ctl_state.setText(QCoreApplication.translate("DemoWindow", u"\u6682\u65e0\u63a7\u5236\u72b6\u6001", None))
    # retranslateUi

