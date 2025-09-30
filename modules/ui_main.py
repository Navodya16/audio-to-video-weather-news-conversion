# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'maingbJysx.ui'
##
## Created by: Qt User Interface Compiler version 6.4.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QAbstractScrollArea, QApplication, QCheckBox,
    QComboBox, QCommandLinkButton, QDoubleSpinBox, QFrame,
    QGridLayout, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QListWidget, QListWidgetItem, QMainWindow,
    QPlainTextEdit, QProgressBar, QPushButton, QRadioButton,
    QScrollArea, QScrollBar, QSizePolicy, QSlider,
    QSpacerItem, QStackedWidget, QTabWidget, QTableWidget,
    QTableWidgetItem, QTextBrowser, QTextEdit, QVBoxLayout,
    QWidget)

from pyqtgraph import PlotWidget
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(940, 560)
        MainWindow.setMinimumSize(QSize(940, 560))
        MainWindow.setStyleSheet(u"background:None;")
        self.styleSheet = QWidget(MainWindow)
        self.styleSheet.setObjectName(u"styleSheet")
        font = QFont()
        font.setFamilies([u"Segoe Print"])
        font.setPointSize(10)
        font.setBold(False)
        font.setItalic(False)
        self.styleSheet.setFont(font)
        self.styleSheet.setStyleSheet(u"\n"
"QWidget{\n"
"	color: rgb(221, 221, 221);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Tooltip */\n"
"\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Bg App */\n"
"#bgApp {	\n"
"	background-color: rgb(40, 44, 52);\n"
"	border: 1px solid rgb(44, 49, 58);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Left Menu */\n"
"#leftMenuBg {	\n"
"	background-color: rgb(33, 37, 43);\n"
"}\n"
"#topLogo {\n"
"	background-color: rgb(33, 37, 43);\n"
"	background-image: url(:/images/images/images/PyDracula.png);\n"
"	background-position: centered;\n"
"	background-repeat: no-repeat;\n"
"}\n"
"#titleLeftApp { font: 63 12pt \"Segoe UI Semibold\"; }\n"
"#titleLeftDescription { font: 8pt \"Segoe UI\"; color: rgb(189, 147, 249); }\n"
"\n"
"/* MENUS */\n"
"#topMenu .QPushButton {	\n"
"	background-position: left center;\n"
""
                        "    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 22px solid transparent;\n"
"	background-color: transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#topMenu .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#topMenu .QPushButton:pressed {	\n"
"	background-color: rgb(189, 147, 249);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"#bottomMenu .QPushButton {	\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 20px solid transparent;\n"
"	background-color:transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#bottomMenu .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#bottomMenu .QPushButton:pressed {	\n"
"	background-color: rgb(189, 147, 249);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"#leftMenuFrame{\n"
"	border-top: 3px solid rgb(44, 49, 58);\n"
"}\n"
"\n"
"/* Toggle Button */\n"
"#toggleButton {\n"
"	background-position: left center;\n"
"    background-re"
                        "peat: no-repeat;\n"
"	border: none;\n"
"	border-left: 20px solid transparent;\n"
"	background-color: rgb(37, 41, 48);\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"	color: rgb(113, 126, 149);\n"
"}\n"
"#toggleButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#toggleButton:pressed {\n"
"	background-color: rgb(189, 147, 249);\n"
"}\n"
"\n"
"/* Title Menu */\n"
"#titleRightInfo { padding-left: 10px; }\n"
"\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Extra Tab */\n"
"#extraLeftBox {	\n"
"	background-color: rgb(44, 49, 58);\n"
"}\n"
"#extraTopBg{	\n"
"	background-color: rgb(189, 147, 249)\n"
"}\n"
"\n"
"/* Icon */\n"
"#extraIcon {\n"
"	background-position: center;\n"
"	background-repeat: no-repeat;\n"
"	background-image: url(:/icons/images/icons/icon_settings.png);\n"
"}\n"
"\n"
"/* Label */\n"
"#extraLabel { color: rgb(255, 255, 255); }\n"
"\n"
"/* Btn Close */\n"
"#extraCloseColumnBtn { background-color: rgba(255, 255, 255,"
                        " 0); border: none;  border-radius: 5px; }\n"
"#extraCloseColumnBtn:hover { background-color: rgb(196, 161, 249); border-style: solid; border-radius: 4px; }\n"
"#extraCloseColumnBtn:pressed { background-color: rgb(180, 141, 238); border-style: solid; border-radius: 4px; }\n"
"\n"
"/* Extra Content */\n"
"#extraContent{\n"
"	border-top: 3px solid rgb(40, 44, 52);\n"
"}\n"
"\n"
"/* Extra Top Menus */\n"
"#extraTopMenu .QPushButton {\n"
"background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 22px solid transparent;\n"
"	background-color:transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#extraTopMenu .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#extraTopMenu .QPushButton:pressed {	\n"
"	background-color: rgb(189, 147, 249);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Content App */\n"
"#contentTopBg{	\n"
"	bac"
                        "kground-color: rgb(33, 37, 43);\n"
"}\n"
"#contentBottom{\n"
"	border-top: 3px solid rgb(44, 49, 58);\n"
"}\n"
"\n"
"/* Top Buttons */\n"
"#rightButtons .QPushButton { background-color: rgba(255, 255, 255, 0); border: none;  border-radius: 5px; }\n"
"#rightButtons .QPushButton:hover { background-color: rgb(44, 49, 57); border-style: solid; border-radius: 4px; }\n"
"#rightButtons .QPushButton:pressed { background-color: rgb(23, 26, 30); border-style: solid; border-radius: 4px; }\n"
"\n"
"/* Theme Settings */\n"
"#extraRightBox { background-color: rgb(44, 49, 58); }\n"
"#themeSettingsTopDetail { background-color: rgb(189, 147, 249); }\n"
"\n"
"/* Bottom Bar */\n"
"#bottomBar { background-color: rgb(44, 49, 58); }\n"
"#bottomBar QLabel { font-size: 11px; color: rgb(113, 126, 149); padding-left: 10px; padding-right: 10px; padding-bottom: 2px; }\n"
"\n"
"/* CONTENT SETTINGS */\n"
"/* MENUS */\n"
"#contentSettings .QPushButton {	\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	borde"
                        "r: none;\n"
"	border-left: 22px solid transparent;\n"
"	background-color:transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#contentSettings .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#contentSettings .QPushButton:pressed {	\n"
"	background-color: rgb(189, 147, 249);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"QTableWidget */\n"
"QTableWidget {	\n"
"	background-color: transparent;\n"
"	padding: 10px;\n"
"	border-radius: 5px;\n"
"	gridline-color: rgb(44, 49, 58);\n"
"	border-bottom: 1px solid rgb(44, 49, 60);\n"
"}\n"
"QTableWidget::item{\n"
"	border-color: rgb(44, 49, 60);\n"
"	padding-left: 5px;\n"
"	padding-right: 5px;\n"
"	gridline-color: rgb(44, 49, 60);\n"
"}\n"
"QTableWidget::item:selected{\n"
"	background-color: rgb(189, 147, 249);\n"
"}\n"
"QHeaderView::section{\n"
"	background-color: rgb(33, 37, 43);\n"
"	max-width: 30px;\n"
"	border: 1px solid rgb"
                        "(44, 49, 58);\n"
"	border-style: none;\n"
"    border-bottom: 1px solid rgb(44, 49, 60);\n"
"    border-right: 1px solid rgb(44, 49, 60);\n"
"}\n"
"QTableWidget::horizontalHeader {	\n"
"	background-color: rgb(33, 37, 43);\n"
"}\n"
"QHeaderView::section:horizontal\n"
"{\n"
"    border: 1px solid rgb(33, 37, 43);\n"
"	background-color: rgb(33, 37, 43);\n"
"	padding: 3px;\n"
"	border-top-left-radius: 7px;\n"
"    border-top-right-radius: 7px;\n"
"}\n"
"QHeaderView::section:vertical\n"
"{\n"
"    border: 1px solid rgb(44, 49, 60);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"LineEdit */\n"
"QLineEdit {\n"
"	background-color: rgb(33, 37, 43);\n"
"	border-radius: 5px;\n"
"	border: 2px solid rgb(33, 37, 43);\n"
"	padding-left: 10px;\n"
"	selection-color: rgb(255, 255, 255);\n"
"	selection-background-color: rgb(255, 121, 198);\n"
"}\n"
"QLineEdit:hover {\n"
"	border: 2px solid rgb(64, 71, 88);\n"
"}\n"
"QLineEdit:focus {\n"
"	border: 2px solid "
                        "rgb(91, 101, 124);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"PlainTextEdit */\n"
"QPlainTextEdit {\n"
"	background-color: rgb(27, 29, 35);\n"
"	border-radius: 5px;\n"
"	padding: 10px;\n"
"	selection-color: rgb(255, 255, 255);\n"
"	selection-background-color: rgb(255, 121, 198);\n"
"}\n"
"QPlainTextEdit  QScrollBar:vertical {\n"
"    width: 8px;\n"
" }\n"
"QPlainTextEdit  QScrollBar:horizontal {\n"
"    height: 8px;\n"
" }\n"
"QPlainTextEdit:hover {\n"
"	border: 2px solid rgb(64, 71, 88);\n"
"}\n"
"QPlainTextEdit:focus {\n"
"	border: 2px solid rgb(91, 101, 124);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"ScrollBars */\n"
"QScrollBar:horizontal {\n"
"    border: none;\n"
"    background: rgb(52, 59, 72);\n"
"    height: 8px;\n"
"    margin: 0px 21px 0 21px;\n"
"	border-radius: 0px;\n"
"}\n"
"QScrollBar::handle:horizontal {\n"
"    background: rgb(189, 147, 249"
                        ");\n"
"    min-width: 25px;\n"
"	border-radius: 4px\n"
"}\n"
"QScrollBar::add-line:horizontal {\n"
"    border: none;\n"
"    background: rgb(55, 63, 77);\n"
"    width: 20px;\n"
"	border-top-right-radius: 4px;\n"
"    border-bottom-right-radius: 4px;\n"
"    subcontrol-position: right;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"QScrollBar::sub-line:horizontal {\n"
"    border: none;\n"
"    background: rgb(55, 63, 77);\n"
"    width: 20px;\n"
"	border-top-left-radius: 4px;\n"
"    border-bottom-left-radius: 4px;\n"
"    subcontrol-position: left;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"QScrollBar::up-arrow:horizontal, QScrollBar::down-arrow:horizontal\n"
"{\n"
"     background: none;\n"
"}\n"
"QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal\n"
"{\n"
"     background: none;\n"
"}\n"
" QScrollBar:vertical {\n"
"	border: none;\n"
"    background: rgb(52, 59, 72);\n"
"    width: 8px;\n"
"    margin: 21px 0 21px 0;\n"
"	border-radius: 0px;\n"
" }\n"
" QScrollBar::handle:vertical {	\n"
"	bac"
                        "kground: rgb(189, 147, 249);\n"
"    min-height: 25px;\n"
"	border-radius: 4px\n"
" }\n"
" QScrollBar::add-line:vertical {\n"
"     border: none;\n"
"    background: rgb(55, 63, 77);\n"
"     height: 20px;\n"
"	border-bottom-left-radius: 4px;\n"
"    border-bottom-right-radius: 4px;\n"
"     subcontrol-position: bottom;\n"
"     subcontrol-origin: margin;\n"
" }\n"
" QScrollBar::sub-line:vertical {\n"
"	border: none;\n"
"    background: rgb(55, 63, 77);\n"
"     height: 20px;\n"
"	border-top-left-radius: 4px;\n"
"    border-top-right-radius: 4px;\n"
"     subcontrol-position: top;\n"
"     subcontrol-origin: margin;\n"
" }\n"
" QScrollBar::up-arrow:vertical, QScrollBar::down-arrow:vertical {\n"
"     background: none;\n"
" }\n"
"\n"
" QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {\n"
"     background: none;\n"
" }\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"CheckBox */\n"
"QCheckBox::indicator {\n"
"    border: 3px solid rgb("
                        "52, 59, 72);\n"
"	width: 15px;\n"
"	height: 15px;\n"
"	border-radius: 10px;\n"
"    background: rgb(44, 49, 60);\n"
"}\n"
"QCheckBox::indicator:hover {\n"
"    border: 3px solid rgb(58, 66, 81);\n"
"}\n"
"QCheckBox::indicator:checked {\n"
"    background: 3px solid rgb(52, 59, 72);\n"
"	border: 3px solid rgb(52, 59, 72);	\n"
"	background-image: url(:/icons/images/icons/cil-check-alt.png);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"RadioButton */\n"
"QRadioButton::indicator {\n"
"    border: 3px solid rgb(52, 59, 72);\n"
"	width: 15px;\n"
"	height: 15px;\n"
"	border-radius: 10px;\n"
"    background: rgb(44, 49, 60);\n"
"}\n"
"QRadioButton::indicator:hover {\n"
"    border: 3px solid rgb(58, 66, 81);\n"
"}\n"
"QRadioButton::indicator:checked {\n"
"    background: 3px solid rgb(94, 221, 243);\n"
"	border: 3px solid rgb(52, 59, 72);	\n"
"}\n"
"\n"
"/* ////////////////////////////////////////////////////////////////////////////////////////"
                        "/////////\n"
"ComboBox */\n"
"QComboBox{\n"
"	background-color: rgb(27, 29, 35);\n"
"	border-radius: 5px;\n"
"	border: 2px solid rgb(33, 37, 43);\n"
"	padding: 5px;\n"
"	padding-left: 10px;\n"
"}\n"
"QComboBox:hover{\n"
"	border: 2px solid rgb(64, 71, 88);\n"
"}\n"
"QComboBox::drop-down {\n"
"	subcontrol-origin: padding;\n"
"	subcontrol-position: top right;\n"
"	width: 25px; \n"
"	border-left-width: 3px;\n"
"	border-left-color: rgba(39, 44, 54, 150);\n"
"	border-left-style: solid;\n"
"	border-top-right-radius: 3px;\n"
"	border-bottom-right-radius: 3px;	\n"
"	background-image: url(:/icons/images/icons/cil-arrow-bottom.png);\n"
"	background-position: center;\n"
"	background-repeat: no-reperat;\n"
" }\n"
"QComboBox QAbstractItemView {\n"
"	color: rgb(255, 121, 198);	\n"
"	background-color: rgb(33, 37, 43);\n"
"	padding: 10px;\n"
"	selection-background-color: rgb(39, 44, 54);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Sliders */\n"
"QSlid"
                        "er::groove:horizontal {\n"
"    border-radius: 5px;\n"
"    height: 10px;\n"
"	margin: 0px;\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"QSlider::groove:horizontal:hover {\n"
"	background-color: rgb(55, 62, 76);\n"
"}\n"
"QSlider::handle:horizontal {\n"
"    background-color: rgb(189, 147, 249);\n"
"    border: none;\n"
"    height: 10px;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"	border-radius: 5px;\n"
"}\n"
"QSlider::handle:horizontal:hover {\n"
"    background-color: rgb(195, 155, 255);\n"
"}\n"
"QSlider::handle:horizontal:pressed {\n"
"    background-color: rgb(255, 121, 198);\n"
"}\n"
"\n"
"QSlider::groove:vertical {\n"
"    border-radius: 5px;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"QSlider::groove:vertical:hover {\n"
"	background-color: rgb(55, 62, 76);\n"
"}\n"
"QSlider::handle:vertical {\n"
"    background-color: rgb(189, 147, 249);\n"
"	border: none;\n"
"    height: 10px;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"	border-radius: 5px;\n"
""
                        "}\n"
"QSlider::handle:vertical:hover {\n"
"    background-color: rgb(195, 155, 255);\n"
"}\n"
"QSlider::handle:vertical:pressed {\n"
"    background-color: rgb(255, 121, 198);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"CommandLinkButton */\n"
"QCommandLinkButton {	\n"
"	color: rgb(255, 121, 198);\n"
"	border-radius: 5px;\n"
"	padding: 5px;\n"
"	color: rgb(255, 170, 255);\n"
"}\n"
"QCommandLinkButton:hover {	\n"
"	color: rgb(255, 170, 255);\n"
"	background-color: rgb(44, 49, 60);\n"
"}\n"
"QCommandLinkButton:pressed {	\n"
"	color: rgb(189, 147, 249);\n"
"	background-color: rgb(52, 58, 71);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Button */\n"
"#pagesContainer QPushButton {\n"
"	border: 2px solid rgb(52, 59, 72);\n"
"	border-radius: 5px;	\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"#pagesContainer QPushButton:hover {\n"
"	background-color: rgb(57, 65, 8"
                        "0);\n"
"	border: 2px solid rgb(61, 70, 86);\n"
"}\n"
"#pagesContainer QPushButton:pressed {	\n"
"	background-color: rgb(35, 40, 49);\n"
"	border: 2px solid rgb(43, 50, 61);\n"
"}\n"
"\n"
"")
        self.appMargins = QVBoxLayout(self.styleSheet)
        self.appMargins.setSpacing(0)
        self.appMargins.setObjectName(u"appMargins")
        self.appMargins.setContentsMargins(10, 10, 10, 10)
        self.bgApp = QFrame(self.styleSheet)
        self.bgApp.setObjectName(u"bgApp")
        self.bgApp.setStyleSheet(u"")
        self.bgApp.setFrameShape(QFrame.NoFrame)
        self.bgApp.setFrameShadow(QFrame.Raised)
        self.appLayout = QHBoxLayout(self.bgApp)
        self.appLayout.setSpacing(0)
        self.appLayout.setObjectName(u"appLayout")
        self.appLayout.setContentsMargins(0, 0, 0, 0)
        self.leftMenuBg = QFrame(self.bgApp)
        self.leftMenuBg.setObjectName(u"leftMenuBg")
        self.leftMenuBg.setMinimumSize(QSize(60, 0))
        self.leftMenuBg.setMaximumSize(QSize(60, 16777215))
        self.leftMenuBg.setFrameShape(QFrame.NoFrame)
        self.leftMenuBg.setFrameShadow(QFrame.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.leftMenuBg)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.topLogoInfo = QFrame(self.leftMenuBg)
        self.topLogoInfo.setObjectName(u"topLogoInfo")
        self.topLogoInfo.setMinimumSize(QSize(0, 50))
        self.topLogoInfo.setMaximumSize(QSize(16777215, 50))
        self.topLogoInfo.setFrameShape(QFrame.NoFrame)
        self.topLogoInfo.setFrameShadow(QFrame.Raised)
        self.topLogo = QFrame(self.topLogoInfo)
        self.topLogo.setObjectName(u"topLogo")
        self.topLogo.setGeometry(QRect(10, 5, 42, 42))
        self.topLogo.setMinimumSize(QSize(42, 42))
        self.topLogo.setMaximumSize(QSize(42, 42))
        self.topLogo.setFrameShape(QFrame.NoFrame)
        self.topLogo.setFrameShadow(QFrame.Raised)
        self.titleLeftApp = QLabel(self.topLogoInfo)
        self.titleLeftApp.setObjectName(u"titleLeftApp")
        self.titleLeftApp.setGeometry(QRect(70, 8, 160, 20))
        font1 = QFont()
        font1.setFamilies([u"Segoe UI Semibold"])
        font1.setPointSize(12)
        font1.setBold(False)
        font1.setItalic(False)
        self.titleLeftApp.setFont(font1)
        self.titleLeftApp.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)
        self.titleLeftDescription = QLabel(self.topLogoInfo)
        self.titleLeftDescription.setObjectName(u"titleLeftDescription")
        self.titleLeftDescription.setGeometry(QRect(70, 27, 160, 16))
        self.titleLeftDescription.setMaximumSize(QSize(16777215, 16))
        font2 = QFont()
        font2.setFamilies([u"Segoe UI"])
        font2.setPointSize(8)
        font2.setBold(False)
        font2.setItalic(False)
        self.titleLeftDescription.setFont(font2)
        self.titleLeftDescription.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)

        self.verticalLayout_3.addWidget(self.topLogoInfo)

        self.leftMenuFrame = QFrame(self.leftMenuBg)
        self.leftMenuFrame.setObjectName(u"leftMenuFrame")
        self.leftMenuFrame.setFrameShape(QFrame.NoFrame)
        self.leftMenuFrame.setFrameShadow(QFrame.Raised)
        self.verticalMenuLayout = QVBoxLayout(self.leftMenuFrame)
        self.verticalMenuLayout.setSpacing(0)
        self.verticalMenuLayout.setObjectName(u"verticalMenuLayout")
        self.verticalMenuLayout.setContentsMargins(0, 0, 0, 0)
        self.toggleBox = QFrame(self.leftMenuFrame)
        self.toggleBox.setObjectName(u"toggleBox")
        self.toggleBox.setMaximumSize(QSize(16777215, 45))
        self.toggleBox.setFrameShape(QFrame.NoFrame)
        self.toggleBox.setFrameShadow(QFrame.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.toggleBox)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.toggleButton = QPushButton(self.toggleBox)
        self.toggleButton.setObjectName(u"toggleButton")
        sizePolicy = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.toggleButton.sizePolicy().hasHeightForWidth())
        self.toggleButton.setSizePolicy(sizePolicy)
        self.toggleButton.setMinimumSize(QSize(0, 45))
        font3 = QFont()
        font3.setFamilies([u"Segoe UI"])
        font3.setPointSize(10)
        font3.setBold(False)
        font3.setItalic(False)
        self.toggleButton.setFont(font3)
        self.toggleButton.setCursor(QCursor(Qt.PointingHandCursor))
        self.toggleButton.setLayoutDirection(Qt.LeftToRight)
        self.toggleButton.setStyleSheet(u"background-image: url(:/icons/images/icons/icon_menu.png);")

        self.verticalLayout_4.addWidget(self.toggleButton)


        self.verticalMenuLayout.addWidget(self.toggleBox)

        self.topMenu = QFrame(self.leftMenuFrame)
        self.topMenu.setObjectName(u"topMenu")
        self.topMenu.setFrameShape(QFrame.NoFrame)
        self.topMenu.setFrameShadow(QFrame.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.topMenu)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.btn_ssl_generate = QPushButton(self.topMenu)
        self.btn_ssl_generate.setObjectName(u"btn_ssl_generate")
        sizePolicy.setHeightForWidth(self.btn_ssl_generate.sizePolicy().hasHeightForWidth())
        self.btn_ssl_generate.setSizePolicy(sizePolicy)
        self.btn_ssl_generate.setMinimumSize(QSize(0, 45))
        self.btn_ssl_generate.setFont(font3)
        self.btn_ssl_generate.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_ssl_generate.setLayoutDirection(Qt.LeftToRight)
        self.btn_ssl_generate.setStyleSheet(u"background-image: url(:/images/images/icons/avatar.png);")

        self.verticalLayout_8.addWidget(self.btn_ssl_generate)

        self.btn_hamnosys = QPushButton(self.topMenu)
        self.btn_hamnosys.setObjectName(u"btn_hamnosys")
        sizePolicy.setHeightForWidth(self.btn_hamnosys.sizePolicy().hasHeightForWidth())
        self.btn_hamnosys.setSizePolicy(sizePolicy)
        self.btn_hamnosys.setMinimumSize(QSize(0, 45))
        self.btn_hamnosys.setFont(font3)
        self.btn_hamnosys.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_hamnosys.setLayoutDirection(Qt.LeftToRight)
        self.btn_hamnosys.setStyleSheet(u"background-image: url(:/images/images/icons/add-database-24.png);")

        self.verticalLayout_8.addWidget(self.btn_hamnosys)

        self.btn_editDB = QPushButton(self.topMenu)
        self.btn_editDB.setObjectName(u"btn_editDB")
        sizePolicy.setHeightForWidth(self.btn_editDB.sizePolicy().hasHeightForWidth())
        self.btn_editDB.setSizePolicy(sizePolicy)
        self.btn_editDB.setMinimumSize(QSize(0, 45))
        self.btn_editDB.setFont(font3)
        self.btn_editDB.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_editDB.setLayoutDirection(Qt.LeftToRight)
        self.btn_editDB.setStyleSheet(u"background-image: url(:/images/images/icons/edit-database.png);")

        self.verticalLayout_8.addWidget(self.btn_editDB)

        self.btn_learn = QPushButton(self.topMenu)
        self.btn_learn.setObjectName(u"btn_learn")
        sizePolicy.setHeightForWidth(self.btn_learn.sizePolicy().hasHeightForWidth())
        self.btn_learn.setSizePolicy(sizePolicy)
        self.btn_learn.setMinimumSize(QSize(0, 45))
        self.btn_learn.setFont(font3)
        self.btn_learn.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_learn.setLayoutDirection(Qt.LeftToRight)
        self.btn_learn.setStyleSheet(u"background-image: url(:/images/images/icons/learn.png);")

        self.verticalLayout_8.addWidget(self.btn_learn)

        self.btn_translate = QPushButton(self.topMenu)
        self.btn_translate.setObjectName(u"btn_translate")
        sizePolicy.setHeightForWidth(self.btn_translate.sizePolicy().hasHeightForWidth())
        self.btn_translate.setSizePolicy(sizePolicy)
        self.btn_translate.setMinimumSize(QSize(0, 45))
        self.btn_translate.setFont(font3)
        self.btn_translate.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_translate.setLayoutDirection(Qt.LeftToRight)
        self.btn_translate.setStyleSheet(u"background-image: url(:/images/images/icons/trans.png);")

        self.verticalLayout_8.addWidget(self.btn_translate)


        self.verticalMenuLayout.addWidget(self.topMenu, 0, Qt.AlignTop)

        self.bottomMenu = QFrame(self.leftMenuFrame)
        self.bottomMenu.setObjectName(u"bottomMenu")
        self.bottomMenu.setFrameShape(QFrame.NoFrame)
        self.bottomMenu.setFrameShadow(QFrame.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.bottomMenu)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.toggleLeftBox = QPushButton(self.bottomMenu)
        self.toggleLeftBox.setObjectName(u"toggleLeftBox")
        self.toggleLeftBox.setEnabled(False)
        sizePolicy.setHeightForWidth(self.toggleLeftBox.sizePolicy().hasHeightForWidth())
        self.toggleLeftBox.setSizePolicy(sizePolicy)
        self.toggleLeftBox.setMinimumSize(QSize(0, 45))
        self.toggleLeftBox.setFont(font3)
        self.toggleLeftBox.setCursor(QCursor(Qt.PointingHandCursor))
        self.toggleLeftBox.setLayoutDirection(Qt.LeftToRight)
        self.toggleLeftBox.setStyleSheet(u"background-image: url(:/icons/images/icons/icon_settings.png);")

        self.verticalLayout_9.addWidget(self.toggleLeftBox)


        self.verticalMenuLayout.addWidget(self.bottomMenu, 0, Qt.AlignBottom)


        self.verticalLayout_3.addWidget(self.leftMenuFrame)


        self.appLayout.addWidget(self.leftMenuBg)

        self.extraLeftBox = QFrame(self.bgApp)
        self.extraLeftBox.setObjectName(u"extraLeftBox")
        self.extraLeftBox.setMinimumSize(QSize(0, 0))
        self.extraLeftBox.setMaximumSize(QSize(0, 16777215))
        self.extraLeftBox.setFrameShape(QFrame.NoFrame)
        self.extraLeftBox.setFrameShadow(QFrame.Raised)
        self.extraColumLayout = QVBoxLayout(self.extraLeftBox)
        self.extraColumLayout.setSpacing(0)
        self.extraColumLayout.setObjectName(u"extraColumLayout")
        self.extraColumLayout.setContentsMargins(0, 0, 0, 0)
        self.extraTopBg = QFrame(self.extraLeftBox)
        self.extraTopBg.setObjectName(u"extraTopBg")
        self.extraTopBg.setMinimumSize(QSize(0, 50))
        self.extraTopBg.setMaximumSize(QSize(16777215, 50))
        self.extraTopBg.setFrameShape(QFrame.NoFrame)
        self.extraTopBg.setFrameShadow(QFrame.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.extraTopBg)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.extraTopLayout = QGridLayout()
        self.extraTopLayout.setObjectName(u"extraTopLayout")
        self.extraTopLayout.setHorizontalSpacing(10)
        self.extraTopLayout.setVerticalSpacing(0)
        self.extraTopLayout.setContentsMargins(10, -1, 10, -1)
        self.extraIcon = QFrame(self.extraTopBg)
        self.extraIcon.setObjectName(u"extraIcon")
        self.extraIcon.setMinimumSize(QSize(20, 0))
        self.extraIcon.setMaximumSize(QSize(20, 20))
        self.extraIcon.setFrameShape(QFrame.NoFrame)
        self.extraIcon.setFrameShadow(QFrame.Raised)

        self.extraTopLayout.addWidget(self.extraIcon, 0, 0, 1, 1)

        self.extraLabel = QLabel(self.extraTopBg)
        self.extraLabel.setObjectName(u"extraLabel")
        self.extraLabel.setMinimumSize(QSize(150, 0))

        self.extraTopLayout.addWidget(self.extraLabel, 0, 1, 1, 1)

        self.extraCloseColumnBtn = QPushButton(self.extraTopBg)
        self.extraCloseColumnBtn.setObjectName(u"extraCloseColumnBtn")
        self.extraCloseColumnBtn.setMinimumSize(QSize(28, 28))
        self.extraCloseColumnBtn.setMaximumSize(QSize(28, 28))
        self.extraCloseColumnBtn.setCursor(QCursor(Qt.PointingHandCursor))
        icon = QIcon()
        icon.addFile(u":/icons/images/icons/icon_close.png", QSize(), QIcon.Normal, QIcon.Off)
        self.extraCloseColumnBtn.setIcon(icon)
        self.extraCloseColumnBtn.setIconSize(QSize(20, 20))

        self.extraTopLayout.addWidget(self.extraCloseColumnBtn, 0, 2, 1, 1)


        self.verticalLayout_5.addLayout(self.extraTopLayout)


        self.extraColumLayout.addWidget(self.extraTopBg)

        self.extraContent = QFrame(self.extraLeftBox)
        self.extraContent.setObjectName(u"extraContent")
        self.extraContent.setFont(font3)
        self.extraContent.setFrameShape(QFrame.NoFrame)
        self.extraContent.setFrameShadow(QFrame.Raised)
        self.verticalLayout_12 = QVBoxLayout(self.extraContent)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.extraTopMenu = QFrame(self.extraContent)
        self.extraTopMenu.setObjectName(u"extraTopMenu")
        self.extraTopMenu.setFrameShape(QFrame.NoFrame)
        self.extraTopMenu.setFrameShadow(QFrame.Raised)
        self.verticalLayout_11 = QVBoxLayout(self.extraTopMenu)
        self.verticalLayout_11.setSpacing(0)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.btn_share = QPushButton(self.extraTopMenu)
        self.btn_share.setObjectName(u"btn_share")
        sizePolicy.setHeightForWidth(self.btn_share.sizePolicy().hasHeightForWidth())
        self.btn_share.setSizePolicy(sizePolicy)
        self.btn_share.setMinimumSize(QSize(0, 45))
        self.btn_share.setFont(font3)
        self.btn_share.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_share.setLayoutDirection(Qt.LeftToRight)
        self.btn_share.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-share-boxed.png);")

        self.verticalLayout_11.addWidget(self.btn_share)

        self.btn_adjustments = QPushButton(self.extraTopMenu)
        self.btn_adjustments.setObjectName(u"btn_adjustments")
        sizePolicy.setHeightForWidth(self.btn_adjustments.sizePolicy().hasHeightForWidth())
        self.btn_adjustments.setSizePolicy(sizePolicy)
        self.btn_adjustments.setMinimumSize(QSize(0, 45))
        self.btn_adjustments.setFont(font3)
        self.btn_adjustments.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_adjustments.setLayoutDirection(Qt.LeftToRight)
        self.btn_adjustments.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-equalizer.png);")

        self.verticalLayout_11.addWidget(self.btn_adjustments)

        self.btn_more = QPushButton(self.extraTopMenu)
        self.btn_more.setObjectName(u"btn_more")
        sizePolicy.setHeightForWidth(self.btn_more.sizePolicy().hasHeightForWidth())
        self.btn_more.setSizePolicy(sizePolicy)
        self.btn_more.setMinimumSize(QSize(0, 45))
        self.btn_more.setFont(font3)
        self.btn_more.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_more.setLayoutDirection(Qt.LeftToRight)
        self.btn_more.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-layers.png);")

        self.verticalLayout_11.addWidget(self.btn_more)


        self.verticalLayout_12.addWidget(self.extraTopMenu, 0, Qt.AlignTop)

        self.extraCenter = QFrame(self.extraContent)
        self.extraCenter.setObjectName(u"extraCenter")
        self.extraCenter.setFrameShape(QFrame.NoFrame)
        self.extraCenter.setFrameShadow(QFrame.Raised)
        self.verticalLayout_10 = QVBoxLayout(self.extraCenter)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.textEdit = QTextEdit(self.extraCenter)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setMinimumSize(QSize(222, 0))
        self.textEdit.setStyleSheet(u"background: transparent;")
        self.textEdit.setFrameShape(QFrame.NoFrame)
        self.textEdit.setReadOnly(True)

        self.verticalLayout_10.addWidget(self.textEdit)


        self.verticalLayout_12.addWidget(self.extraCenter)

        self.extraBottom = QFrame(self.extraContent)
        self.extraBottom.setObjectName(u"extraBottom")
        self.extraBottom.setFrameShape(QFrame.NoFrame)
        self.extraBottom.setFrameShadow(QFrame.Raised)

        self.verticalLayout_12.addWidget(self.extraBottom)


        self.extraColumLayout.addWidget(self.extraContent)


        self.appLayout.addWidget(self.extraLeftBox)

        self.contentBox = QFrame(self.bgApp)
        self.contentBox.setObjectName(u"contentBox")
        self.contentBox.setFrameShape(QFrame.NoFrame)
        self.contentBox.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.contentBox)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.contentTopBg = QFrame(self.contentBox)
        self.contentTopBg.setObjectName(u"contentTopBg")
        self.contentTopBg.setMinimumSize(QSize(0, 50))
        self.contentTopBg.setMaximumSize(QSize(16777215, 50))
        self.contentTopBg.setFrameShape(QFrame.NoFrame)
        self.contentTopBg.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.contentTopBg)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 10, 0)
        self.leftBox = QFrame(self.contentTopBg)
        self.leftBox.setObjectName(u"leftBox")
        sizePolicy1 = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.leftBox.sizePolicy().hasHeightForWidth())
        self.leftBox.setSizePolicy(sizePolicy1)
        self.leftBox.setFrameShape(QFrame.NoFrame)
        self.leftBox.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.leftBox)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.titleRightInfo = QLabel(self.leftBox)
        self.titleRightInfo.setObjectName(u"titleRightInfo")
        sizePolicy2 = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.titleRightInfo.sizePolicy().hasHeightForWidth())
        self.titleRightInfo.setSizePolicy(sizePolicy2)
        self.titleRightInfo.setMaximumSize(QSize(16777215, 45))
        self.titleRightInfo.setFont(font3)
        self.titleRightInfo.setPixmap(QPixmap(u"images/images/Banner.png"))
        self.titleRightInfo.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)

        self.horizontalLayout_3.addWidget(self.titleRightInfo)


        self.horizontalLayout.addWidget(self.leftBox)

        self.rightButtons = QFrame(self.contentTopBg)
        self.rightButtons.setObjectName(u"rightButtons")
        self.rightButtons.setMinimumSize(QSize(0, 28))
        self.rightButtons.setFrameShape(QFrame.NoFrame)
        self.rightButtons.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.rightButtons)
        self.horizontalLayout_2.setSpacing(5)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.settingsTopBtn = QPushButton(self.rightButtons)
        self.settingsTopBtn.setObjectName(u"settingsTopBtn")
        self.settingsTopBtn.setEnabled(False)
        self.settingsTopBtn.setMinimumSize(QSize(28, 28))
        self.settingsTopBtn.setMaximumSize(QSize(28, 28))
        self.settingsTopBtn.setCursor(QCursor(Qt.PointingHandCursor))
        icon1 = QIcon()
        icon1.addFile(u":/icons/images/icons/icon_settings.png", QSize(), QIcon.Normal, QIcon.Off)
        self.settingsTopBtn.setIcon(icon1)
        self.settingsTopBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.settingsTopBtn)

        self.minimizeAppBtn = QPushButton(self.rightButtons)
        self.minimizeAppBtn.setObjectName(u"minimizeAppBtn")
        self.minimizeAppBtn.setMinimumSize(QSize(28, 28))
        self.minimizeAppBtn.setMaximumSize(QSize(28, 28))
        self.minimizeAppBtn.setCursor(QCursor(Qt.PointingHandCursor))
        icon2 = QIcon()
        icon2.addFile(u":/icons/images/icons/icon_minimize.png", QSize(), QIcon.Normal, QIcon.Off)
        self.minimizeAppBtn.setIcon(icon2)
        self.minimizeAppBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.minimizeAppBtn)

        self.maximizeRestoreAppBtn = QPushButton(self.rightButtons)
        self.maximizeRestoreAppBtn.setObjectName(u"maximizeRestoreAppBtn")
        self.maximizeRestoreAppBtn.setMinimumSize(QSize(28, 28))
        self.maximizeRestoreAppBtn.setMaximumSize(QSize(28, 28))
        font4 = QFont()
        font4.setFamilies([u"Segoe UI"])
        font4.setPointSize(10)
        font4.setBold(False)
        font4.setItalic(False)
        font4.setStyleStrategy(QFont.PreferDefault)
        self.maximizeRestoreAppBtn.setFont(font4)
        self.maximizeRestoreAppBtn.setCursor(QCursor(Qt.PointingHandCursor))
        icon3 = QIcon()
        icon3.addFile(u":/icons/images/icons/icon_maximize.png", QSize(), QIcon.Normal, QIcon.Off)
        self.maximizeRestoreAppBtn.setIcon(icon3)
        self.maximizeRestoreAppBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.maximizeRestoreAppBtn)

        self.closeAppBtn = QPushButton(self.rightButtons)
        self.closeAppBtn.setObjectName(u"closeAppBtn")
        self.closeAppBtn.setMinimumSize(QSize(28, 28))
        self.closeAppBtn.setMaximumSize(QSize(28, 28))
        self.closeAppBtn.setCursor(QCursor(Qt.PointingHandCursor))
        self.closeAppBtn.setIcon(icon)
        self.closeAppBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.closeAppBtn)


        self.horizontalLayout.addWidget(self.rightButtons, 0, Qt.AlignRight)


        self.verticalLayout_2.addWidget(self.contentTopBg)

        self.contentBottom = QFrame(self.contentBox)
        self.contentBottom.setObjectName(u"contentBottom")
        self.contentBottom.setFrameShape(QFrame.NoFrame)
        self.contentBottom.setFrameShadow(QFrame.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.contentBottom)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.content = QFrame(self.contentBottom)
        self.content.setObjectName(u"content")
        self.content.setFrameShape(QFrame.NoFrame)
        self.content.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.content)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.pagesContainer = QFrame(self.content)
        self.pagesContainer.setObjectName(u"pagesContainer")
        self.pagesContainer.setStyleSheet(u"")
        self.pagesContainer.setFrameShape(QFrame.NoFrame)
        self.pagesContainer.setFrameShadow(QFrame.Raised)
        self.verticalLayout_15 = QVBoxLayout(self.pagesContainer)
        self.verticalLayout_15.setSpacing(0)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(10, 10, 10, 10)
        self.stackedWidget = QStackedWidget(self.pagesContainer)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setToolTipDuration(-12)
        self.stackedWidget.setStyleSheet(u"background: transparent;")
        self.home = QWidget()
        self.home.setObjectName(u"home")
        self.home.setStyleSheet(u"background-image: url(:/images/images/images/PyDracula_vertical.png);\n"
"background-position: center;\n"
"background-repeat: no-repeat;")
        self.stackedWidget.addWidget(self.home)
        self.SSL_Generator = QWidget()
        self.SSL_Generator.setObjectName(u"SSL_Generator")
        self.verticalLayout_21 = QVBoxLayout(self.SSL_Generator)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.frame_9 = QFrame(self.SSL_Generator)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setStyleSheet(u"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #282c34, stop:1 rgb(33, 37, 43)); /* gradient fill with dark blue to lighter blue */\n"
"\n"
"  border-radius: 5px; /* rounded corners */\n"
"  padding: 10px; /* add some padding to the frame */\n"
"  color: #FFFFFF; /* white text color */")
        self.frame_9.setFrameShape(QFrame.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Raised)
        self.gridLayout_18 = QGridLayout(self.frame_9)
        self.gridLayout_18.setObjectName(u"gridLayout_18")
        self.frame_14 = QFrame(self.frame_9)
        self.frame_14.setObjectName(u"frame_14")
        self.frame_14.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"     \n"
"    }")
        self.frame_14.setFrameShape(QFrame.StyledPanel)
        self.frame_14.setFrameShadow(QFrame.Raised)
        self.gridLayout_12 = QGridLayout(self.frame_14)
        self.gridLayout_12.setObjectName(u"gridLayout_12")
        self.avail_mics = QComboBox(self.frame_14)
        self.avail_mics.setObjectName(u"avail_mics")
        self.avail_mics.setStyleSheet(u"QComboBox:hover {\n"
"        border: 2px solid #5EDDF3;\n"
"    }\n"
"\n"
"    QComboBox::drop-down {\n"
"        subcontrol-origin: padding;\n"
"        subcontrol-position: top right;\n"
"        width: 25px;\n"
"        border-left-width: 0px;\n"
"        border-top-right-radius: 3px;\n"
"        border-bottom-right-radius: 3px;\n"
"        \n"
"    }\n"
"    QComboBox::drop-down:hover {\n"
"        border-left: 2px solid #5EDDF3;\n"
"        \n"
"    }\n"
"\n"
"    QComboBox::down-arrow {\n"
"	image: url(:/icons/images/icons/cil-arrow-bottom.png);\n"
"      }\n"
"\n"
"    QComboBox QAbstractItemView {\n"
"     \n"
"	background-color: rgb(33, 37, 43);\n"
"\n"
"    }\n"
"QComboBox QAbstractItemView::item {\n"
"      color: white;\n"
"   background-color: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0, stop: 0 rgb(61, 68, 82), stop: 1 rgb(37, 41, 48));\n"
"    border: 1px solid rgb(37, 41, 48);\n"
"    border-radius: 3px;\n"
"    padding: 5px;\n"
"\n"
"    }\n"
"\n"
"QComboBox QAbstractItemView::item:selected {\n"
""
                        "       background-color: #5EDDF3;\n"
"    color: black;\n"
"    }")
        self.avail_mics.setFrame(True)

        self.gridLayout_12.addWidget(self.avail_mics, 0, 0, 1, 2)

        self.pb_play = QPushButton(self.frame_14)
        self.pb_play.setObjectName(u"pb_play")
        self.pb_play.setFont(font3)
        self.pb_play.setToolTipDuration(-8)
        self.pb_play.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	icon:url(:/images/images/icons/Icon awesome-play.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon4 = QIcon()
        icon4.addFile(u"images/icons/whiteplay.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_play.setIcon(icon4)
        self.pb_play.setIconSize(QSize(12, 16))

        self.gridLayout_12.addWidget(self.pb_play, 1, 0, 1, 1)

        self.pb_pause = QPushButton(self.frame_14)
        self.pb_pause.setObjectName(u"pb_pause")
        self.pb_pause.setFont(font3)
        self.pb_pause.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              icon: url(:/images/images/icons/Icon awesome-stop.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon5 = QIcon()
        icon5.addFile(u"images/icons/whitestop.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_pause.setIcon(icon5)
        self.pb_pause.setIconSize(QSize(12, 16))

        self.gridLayout_12.addWidget(self.pb_pause, 1, 1, 1, 1)


        self.gridLayout_18.addWidget(self.frame_14, 0, 0, 1, 1)

        self.frame_15 = QFrame(self.frame_9)
        self.frame_15.setObjectName(u"frame_15")
        self.frame_15.setMinimumSize(QSize(0, 200))
        self.frame_15.setToolTipDuration(-8)
        self.frame_15.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
" QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_15.setFrameShape(QFrame.StyledPanel)
        self.frame_15.setFrameShadow(QFrame.Raised)
        self.gridLayout_8 = QGridLayout(self.frame_15)
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.pbLevel_4 = QProgressBar(self.frame_15)
        self.pbLevel_4.setObjectName(u"pbLevel_4")
        self.pbLevel_4.setMaximum(100)
        self.pbLevel_4.setValue(0)
        self.pbLevel_4.setTextVisible(False)
        self.pbLevel_4.setOrientation(Qt.Vertical)

        self.gridLayout_8.addWidget(self.pbLevel_4, 0, 0, 2, 1)

        self.grFFT = PlotWidget(self.frame_15)
        self.grFFT.setObjectName(u"grFFT")
        self.grFFT.setMaximumSize(QSize(1000, 100))

        self.gridLayout_8.addWidget(self.grFFT, 0, 1, 1, 1)

        self.pbLevel_3 = QProgressBar(self.frame_15)
        self.pbLevel_3.setObjectName(u"pbLevel_3")
        self.pbLevel_3.setMaximum(100)
        self.pbLevel_3.setValue(0)
        self.pbLevel_3.setTextVisible(False)
        self.pbLevel_3.setOrientation(Qt.Vertical)

        self.gridLayout_8.addWidget(self.pbLevel_3, 0, 2, 2, 1)

        self.grPCM = PlotWidget(self.frame_15)
        self.grPCM.setObjectName(u"grPCM")
        self.grPCM.setMaximumSize(QSize(1000, 100))

        self.gridLayout_8.addWidget(self.grPCM, 1, 1, 1, 1)


        self.gridLayout_18.addWidget(self.frame_15, 0, 1, 2, 1)

        self.frame_17 = QFrame(self.frame_9)
        self.frame_17.setObjectName(u"frame_17")
        self.frame_17.setMaximumSize(QSize(300, 16777215))
        self.frame_17.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 9px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_17.setFrameShape(QFrame.StyledPanel)
        self.frame_17.setFrameShadow(QFrame.Raised)
        self.verticalLayout_51 = QVBoxLayout(self.frame_17)
        self.verticalLayout_51.setSpacing(6)
        self.verticalLayout_51.setObjectName(u"verticalLayout_51")
        self.verticalLayout_51.setContentsMargins(-1, 0, -1, -1)
        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.horizontalLayout_50 = QHBoxLayout()
        self.horizontalLayout_50.setSpacing(5)
        self.horizontalLayout_50.setObjectName(u"horizontalLayout_50")
        self.label_67 = QLabel(self.frame_17)
        self.label_67.setObjectName(u"label_67")
        font5 = QFont()
        font5.setPointSize(12)
        self.label_67.setFont(font5)
        self.label_67.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_67.setPixmap(QPixmap(u"images/icons/cil-text-square.png"))

        self.horizontalLayout_50.addWidget(self.label_67)

        self.label_68 = QLabel(self.frame_17)
        self.label_68.setObjectName(u"label_68")
        font6 = QFont()
        font6.setFamilies([u"Segoe UI Semibold"])
        font6.setPointSize(12)
        font6.setBold(True)
        font6.setUnderline(False)
        font6.setStrikeOut(False)
        font6.setStyleStrategy(QFont.PreferAntialias)
        self.label_68.setFont(font6)
        self.label_68.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_50.addWidget(self.label_68)


        self.horizontalLayout_15.addLayout(self.horizontalLayout_50)

        self.horizontalSpacer_10 = QSpacerItem(13, 13, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_15.addItem(self.horizontalSpacer_10)

        self.pb_copy_3 = QPushButton(self.frame_17)
        self.pb_copy_3.setObjectName(u"pb_copy_3")
        self.pb_copy_3.setMinimumSize(QSize(28, 28))
        self.pb_copy_3.setMaximumSize(QSize(28, 28))
        self.pb_copy_3.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_copy_3.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"              icon:url(:/images/images/icons/Icon awesome-paste.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        icon6 = QIcon()
        icon6.addFile(u"images/icons/sddsdsx.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_copy_3.setIcon(icon6)
        self.pb_copy_3.setIconSize(QSize(20, 20))

        self.horizontalLayout_15.addWidget(self.pb_copy_3)

        self.pb_save_3 = QPushButton(self.frame_17)
        self.pb_save_3.setObjectName(u"pb_save_3")
        self.pb_save_3.setMinimumSize(QSize(28, 28))
        self.pb_save_3.setMaximumSize(QSize(28, 28))
        self.pb_save_3.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_save_3.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"              icon:url(:/images/images/icons/bljk.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        icon7 = QIcon()
        icon7.addFile(u"images/icons/Icon awesome-folder-open.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_save_3.setIcon(icon7)
        self.pb_save_3.setIconSize(QSize(20, 20))

        self.horizontalLayout_15.addWidget(self.pb_save_3)


        self.verticalLayout_51.addLayout(self.horizontalLayout_15)

        self.pte_mynote_2 = QPlainTextEdit(self.frame_17)
        self.pte_mynote_2.setObjectName(u"pte_mynote_2")
        self.pte_mynote_2.setToolTipDuration(2)
        self.pte_mynote_2.setStyleSheet(u"QPlainTextEdit:hover {\n"
"  \n"
"  \n"
" border-color: #5EDDF3;\n"
"	background-color: rgb(37, 41, 48);\n"
"}")

        self.verticalLayout_51.addWidget(self.pte_mynote_2)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_17.addItem(self.horizontalSpacer_7)

        self.pb_play_2 = QPushButton(self.frame_17)
        self.pb_play_2.setObjectName(u"pb_play_2")
        self.pb_play_2.setFont(font3)
        self.pb_play_2.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	icon:url(:/images/images/icons/Icon awesome-play.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_play_2.setIcon(icon4)
        self.pb_play_2.setIconSize(QSize(16, 16))

        self.horizontalLayout_17.addWidget(self.pb_play_2)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_17.addItem(self.horizontalSpacer_8)


        self.verticalLayout_51.addLayout(self.horizontalLayout_17)


        self.gridLayout_18.addWidget(self.frame_17, 1, 0, 2, 1)

        self.frame_18 = QFrame(self.frame_9)
        self.frame_18.setObjectName(u"frame_18")
        self.frame_18.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"   QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_18.setFrameShape(QFrame.StyledPanel)
        self.frame_18.setFrameShadow(QFrame.Raised)
        self.verticalLayout_36 = QVBoxLayout(self.frame_18)
        self.verticalLayout_36.setSpacing(6)
        self.verticalLayout_36.setObjectName(u"verticalLayout_36")
        self.verticalLayout_36.setContentsMargins(-1, 0, -1, -1)
        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.horizontalLayout_49 = QHBoxLayout()
        self.horizontalLayout_49.setSpacing(5)
        self.horizontalLayout_49.setObjectName(u"horizontalLayout_49")
        self.label_56 = QLabel(self.frame_18)
        self.label_56.setObjectName(u"label_56")
        self.label_56.setFont(font5)
        self.label_56.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_56.setPixmap(QPixmap(u"images/icons/icons8-voice-50.png"))

        self.horizontalLayout_49.addWidget(self.label_56)

        self.label_66 = QLabel(self.frame_18)
        self.label_66.setObjectName(u"label_66")
        self.label_66.setFont(font6)
        self.label_66.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_49.addWidget(self.label_66)


        self.horizontalLayout_14.addLayout(self.horizontalLayout_49)

        self.horizontalSpacer_6 = QSpacerItem(13, 13, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_14.addItem(self.horizontalSpacer_6)

        self.pb_copy_2 = QPushButton(self.frame_18)
        self.pb_copy_2.setObjectName(u"pb_copy_2")
        self.pb_copy_2.setMinimumSize(QSize(28, 28))
        self.pb_copy_2.setMaximumSize(QSize(28, 28))
        self.pb_copy_2.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_copy_2.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"              icon:url(:/images/images/icons/copy-white.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        icon8 = QIcon()
        icon8.addFile(u"images/icons/copy-black.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_copy_2.setIcon(icon8)
        self.pb_copy_2.setIconSize(QSize(20, 20))

        self.horizontalLayout_14.addWidget(self.pb_copy_2)

        self.pb_save_2 = QPushButton(self.frame_18)
        self.pb_save_2.setObjectName(u"pb_save_2")
        self.pb_save_2.setMinimumSize(QSize(28, 28))
        self.pb_save_2.setMaximumSize(QSize(28, 28))
        self.pb_save_2.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_save_2.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"              icon:url(:/images/images/icons/disk-black.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        icon9 = QIcon()
        icon9.addFile(u"images/icons/disk-white.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_save_2.setIcon(icon9)
        self.pb_save_2.setIconSize(QSize(20, 20))

        self.horizontalLayout_14.addWidget(self.pb_save_2)


        self.verticalLayout_36.addLayout(self.horizontalLayout_14)

        self.recognizetext = QLabel(self.frame_18)
        self.recognizetext.setObjectName(u"recognizetext")
        self.recognizetext.setMinimumSize(QSize(0, 100))
        self.recognizetext.setToolTipDuration(2)
        self.recognizetext.setStyleSheet(u"QLabel:hover {\n"
"  \n"
"  \n"
" \n"
"	background-color: rgb(37, 41, 48);\n"
"}")

        self.verticalLayout_36.addWidget(self.recognizetext)


        self.gridLayout_18.addWidget(self.frame_18, 2, 1, 1, 1)


        self.verticalLayout_21.addWidget(self.frame_9)

        self.stackedWidget.addWidget(self.SSL_Generator)
        self.Hamnosys_home = QWidget()
        self.Hamnosys_home.setObjectName(u"Hamnosys_home")
        self.verticalLayout_34 = QVBoxLayout(self.Hamnosys_home)
        self.verticalLayout_34.setObjectName(u"verticalLayout_34")
        self.frame_10 = QFrame(self.Hamnosys_home)
        self.frame_10.setObjectName(u"frame_10")
        self.frame_10.setStyleSheet(u"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #282c34, stop:1 rgb(33, 37, 43)); /* gradient fill with dark blue to lighter blue */\n"
"\n"
"  border-radius: 5px; /* rounded corners */\n"
"  padding: 10px; /* add some padding to the frame */\n"
"  color: #FFFFFF; /* white text color */")
        self.frame_10.setFrameShape(QFrame.StyledPanel)
        self.frame_10.setFrameShadow(QFrame.Raised)
        self.gridLayout_19 = QGridLayout(self.frame_10)
        self.gridLayout_19.setObjectName(u"gridLayout_19")
        self.frame_22 = QFrame(self.frame_10)
        self.frame_22.setObjectName(u"frame_22")
        self.frame_22.setMinimumSize(QSize(0, 151))
        self.frame_22.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
" QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_22.setFrameShape(QFrame.StyledPanel)
        self.frame_22.setFrameShadow(QFrame.Raised)
        self.verticalLayout_35 = QVBoxLayout(self.frame_22)
        self.verticalLayout_35.setSpacing(13)
        self.verticalLayout_35.setObjectName(u"verticalLayout_35")
        self.verticalLayout_35.setContentsMargins(-1, 5, -1, -1)
        self.horizontalLayout_35 = QHBoxLayout()
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setSpacing(3)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.label_53 = QLabel(self.frame_22)
        self.label_53.setObjectName(u"label_53")
        self.label_53.setFont(font5)
        self.label_53.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_53.setPixmap(QPixmap(u"images/icons/icons8-manual-50.png"))

        self.horizontalLayout_16.addWidget(self.label_53)

        self.label_22 = QLabel(self.frame_22)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setFont(font6)
        self.label_22.setStyleSheet(u" QLabel {\n"
"        \n"
"	\n"
"	background-color: none;\n"
"padding:0px;\n"
"       \n"
"    }\n"
"\n"
"")

        self.horizontalLayout_16.addWidget(self.label_22)


        self.horizontalLayout_35.addLayout(self.horizontalLayout_16)

        self.horizontalSpacer_9 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_35.addItem(self.horizontalSpacer_9)

        self.pb_manual_open = QPushButton(self.frame_22)
        self.pb_manual_open.setObjectName(u"pb_manual_open")
        self.pb_manual_open.setMinimumSize(QSize(28, 28))
        self.pb_manual_open.setMaximumSize(QSize(28, 28))
        self.pb_manual_open.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_manual_open.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"               icon:url(:/images/images/icons/assasass.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        icon10 = QIcon()
        icon10.addFile(u"images/icons/Icon ionic-md-open.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_manual_open.setIcon(icon10)
        self.pb_manual_open.setIconSize(QSize(16, 20))

        self.horizontalLayout_35.addWidget(self.pb_manual_open)


        self.verticalLayout_35.addLayout(self.horizontalLayout_35)

        self.label_21 = QLabel(self.frame_22)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setMinimumSize(QSize(0, 59))
        self.label_21.setStyleSheet(u"  QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(35, 39, 46);\n"
"       \n"
"    }")
        self.label_21.setWordWrap(True)

        self.verticalLayout_35.addWidget(self.label_21)


        self.gridLayout_19.addWidget(self.frame_22, 1, 1, 2, 1)

        self.frame_24 = QFrame(self.frame_10)
        self.frame_24.setObjectName(u"frame_24")
        self.frame_24.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
" QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_24.setFrameShape(QFrame.StyledPanel)
        self.frame_24.setFrameShadow(QFrame.Raised)
        self.verticalLayout_33 = QVBoxLayout(self.frame_24)
        self.verticalLayout_33.setSpacing(13)
        self.verticalLayout_33.setObjectName(u"verticalLayout_33")
        self.verticalLayout_33.setContentsMargins(-1, 5, -1, -1)
        self.horizontalLayout_36 = QHBoxLayout()
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setSpacing(5)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_54 = QLabel(self.frame_24)
        self.label_54.setObjectName(u"label_54")
        self.label_54.setFont(font5)
        self.label_54.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_54.setPixmap(QPixmap(u"images/icons/icons8-automatic-50.png"))

        self.horizontalLayout_18.addWidget(self.label_54)

        self.label_24 = QLabel(self.frame_24)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setFont(font6)
        self.label_24.setStyleSheet(u" QLabel {\n"
"        \n"
"	\n"
"	background-color: none;\n"
"padding:0px;\n"
"       \n"
"    }\n"
"\n"
"")

        self.horizontalLayout_18.addWidget(self.label_24)


        self.horizontalLayout_36.addLayout(self.horizontalLayout_18)

        self.horizontalSpacer_12 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_36.addItem(self.horizontalSpacer_12)

        self.pb_auto_open = QPushButton(self.frame_24)
        self.pb_auto_open.setObjectName(u"pb_auto_open")
        self.pb_auto_open.setMinimumSize(QSize(28, 28))
        self.pb_auto_open.setMaximumSize(QSize(28, 28))
        self.pb_auto_open.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_auto_open.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"               icon:url(:/images/images/icons/assasass.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.pb_auto_open.setIcon(icon10)
        self.pb_auto_open.setIconSize(QSize(16, 20))

        self.horizontalLayout_36.addWidget(self.pb_auto_open)


        self.verticalLayout_33.addLayout(self.horizontalLayout_36)

        self.label_23 = QLabel(self.frame_24)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setMinimumSize(QSize(0, 59))
        self.label_23.setStyleSheet(u"  QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(35, 39, 46);\n"
"       \n"
"    }")
        self.label_23.setWordWrap(True)

        self.verticalLayout_33.addWidget(self.label_23)


        self.gridLayout_19.addWidget(self.frame_24, 3, 1, 1, 1)

        self.frame_26 = QFrame(self.frame_10)
        self.frame_26.setObjectName(u"frame_26")
        self.frame_26.setMinimumSize(QSize(300, 0))
        self.frame_26.setMaximumSize(QSize(300, 16777215))
        self.frame_26.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 9px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_26.setFrameShape(QFrame.StyledPanel)
        self.frame_26.setFrameShadow(QFrame.Raised)
        self.verticalLayout_42 = QVBoxLayout(self.frame_26)
        self.verticalLayout_42.setSpacing(13)
        self.verticalLayout_42.setObjectName(u"verticalLayout_42")
        self.verticalLayout_42.setContentsMargins(-1, 5, -1, -1)
        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalLayout_32 = QHBoxLayout()
        self.horizontalLayout_32.setSpacing(5)
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.label_48 = QLabel(self.frame_26)
        self.label_48.setObjectName(u"label_48")
        self.label_48.setFont(font5)
        self.label_48.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_48.setPixmap(QPixmap(u"images/icons/icons8-thinking-bubble-50.png"))

        self.horizontalLayout_32.addWidget(self.label_48)

        self.label_49 = QLabel(self.frame_26)
        self.label_49.setObjectName(u"label_49")
        self.label_49.setFont(font6)
        self.label_49.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_32.addWidget(self.label_49)


        self.horizontalLayout_19.addLayout(self.horizontalLayout_32)

        self.horizontalSpacer_15 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_19.addItem(self.horizontalSpacer_15)

        self.pb_pdf = QPushButton(self.frame_26)
        self.pb_pdf.setObjectName(u"pb_pdf")
        self.pb_pdf.setMinimumSize(QSize(28, 28))
        self.pb_pdf.setMaximumSize(QSize(28, 28))
        self.pb_pdf.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_pdf.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"              icon:url(:/images/images/icons/Icon awesome-file-pdf.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        icon11 = QIcon()
        icon11.addFile(u"images/icons/icons8-pdf-50.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_pdf.setIcon(icon11)
        self.pb_pdf.setIconSize(QSize(20, 20))

        self.horizontalLayout_19.addWidget(self.pb_pdf)


        self.verticalLayout_42.addLayout(self.horizontalLayout_19)

        self.tips = QLabel(self.frame_26)
        self.tips.setObjectName(u"tips")
        self.tips.setMinimumSize(QSize(0, 85))
        self.tips.setStyleSheet(u"  QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(35, 39, 46);\n"
"       \n"
"    }")
        self.tips.setWordWrap(True)

        self.verticalLayout_42.addWidget(self.tips)


        self.gridLayout_19.addWidget(self.frame_26, 0, 0, 2, 1)

        self.frame_25 = QFrame(self.frame_10)
        self.frame_25.setObjectName(u"frame_25")
        self.frame_25.setMaximumSize(QSize(300, 16777215))
        self.frame_25.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 9px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_25.setFrameShape(QFrame.StyledPanel)
        self.frame_25.setFrameShadow(QFrame.Raised)
        self.verticalLayout_50 = QVBoxLayout(self.frame_25)
        self.verticalLayout_50.setSpacing(13)
        self.verticalLayout_50.setObjectName(u"verticalLayout_50")
        self.verticalLayout_50.setContentsMargins(-1, 5, -1, -1)
        self.horizontalLayout_34 = QHBoxLayout()
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.horizontalLayout_33 = QHBoxLayout()
        self.horizontalLayout_33.setSpacing(5)
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.label_50 = QLabel(self.frame_25)
        self.label_50.setObjectName(u"label_50")
        self.label_50.setFont(font5)
        self.label_50.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_50.setPixmap(QPixmap(u"images/icons/icons8-list-48.png"))

        self.horizontalLayout_33.addWidget(self.label_50)

        self.label_51 = QLabel(self.frame_25)
        self.label_51.setObjectName(u"label_51")
        self.label_51.setFont(font6)
        self.label_51.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_33.addWidget(self.label_51)


        self.horizontalLayout_34.addLayout(self.horizontalLayout_33)

        self.horizontalSpacer_17 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_34.addItem(self.horizontalSpacer_17)


        self.verticalLayout_50.addLayout(self.horizontalLayout_34)

        self.HamnosysList = QListWidget(self.frame_25)
        self.HamnosysList.setObjectName(u"HamnosysList")
        font7 = QFont()
        font7.setFamilies([u"Hamnosysunicode"])
        font7.setPointSize(10)
        font7.setBold(False)
        font7.setItalic(False)
        self.HamnosysList.setFont(font7)
        self.HamnosysList.setStyleSheet(u"QListWidget {\n"
"    \n"
"	background-color: rgb(37, 41, 48);\n"
"    \n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QListWidget::item {\n"
"    color: white;\n"
"   background-color: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0, stop: 0 rgb(61, 68, 82), stop: 1 rgb(37, 41, 48));\n"
"    border: 1px solid rgb(37, 41, 48);\n"
"    border-radius: 3px;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QListWidget::item:selected {\n"
"    background-color: #5EDDF3;\n"
"    color: black;\n"
"}\n"
"\n"
"QListWidget::item:hover {\n"
"    background-color: #5EDDF3;\n"
"color: black;\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_50.addWidget(self.HamnosysList)


        self.gridLayout_19.addWidget(self.frame_25, 2, 0, 2, 1)

        self.frame_27 = QFrame(self.frame_10)
        self.frame_27.setObjectName(u"frame_27")
        self.frame_27.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
" QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_27.setFrameShape(QFrame.StyledPanel)
        self.frame_27.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_20 = QHBoxLayout(self.frame_27)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.label_52 = QLabel(self.frame_27)
        self.label_52.setObjectName(u"label_52")
        self.label_52.setFont(font5)
        self.label_52.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_52.setPixmap(QPixmap(u"images/icons/cil-loop-circular.png"))

        self.horizontalLayout_20.addWidget(self.label_52)

        self.label_26 = QLabel(self.frame_27)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setFont(font6)
        self.label_26.setStyleSheet(u" QLabel {\n"
"        \n"
"	\n"
"	background-color: none;\n"
"padding:0px;\n"
"       \n"
"    }\n"
"\n"
"")

        self.horizontalLayout_20.addWidget(self.label_26)

        self.horizontalSpacer_13 = QSpacerItem(163, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_20.addItem(self.horizontalSpacer_13)

        self.pb_converteropen = QPushButton(self.frame_27)
        self.pb_converteropen.setObjectName(u"pb_converteropen")
        self.pb_converteropen.setMinimumSize(QSize(28, 28))
        self.pb_converteropen.setMaximumSize(QSize(28, 28))
        self.pb_converteropen.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_converteropen.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"               icon:url(:/images/images/icons/assasass.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.pb_converteropen.setIcon(icon10)
        self.pb_converteropen.setIconSize(QSize(16, 20))

        self.horizontalLayout_20.addWidget(self.pb_converteropen)


        self.gridLayout_19.addWidget(self.frame_27, 0, 1, 1, 1)


        self.verticalLayout_34.addWidget(self.frame_10)

        self.stackedWidget.addWidget(self.Hamnosys_home)
        self.Edit_database = QWidget()
        self.Edit_database.setObjectName(u"Edit_database")
        self.verticalLayout_26 = QVBoxLayout(self.Edit_database)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.frame_3 = QFrame(self.Edit_database)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setStyleSheet(u"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #282c34, stop:1 rgb(33, 37, 43)); /* gradient fill with dark blue to lighter blue */\n"
"\n"
"  border-radius: 5px; /* rounded corners */\n"
"  padding: 10px; /* add some padding to the frame */\n"
"  color: #FFFFFF; /* white text color */")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.gridLayout_5 = QGridLayout(self.frame_3)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.frame_6 = QFrame(self.frame_3)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setMaximumSize(QSize(300, 16777215))
        self.frame_6.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_6.setFrameShape(QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Raised)
        self.verticalLayout_23 = QVBoxLayout(self.frame_6)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.verticalLayout_23.setContentsMargins(6, 6, 6, 6)
        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setSpacing(3)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_4 = QLabel(self.frame_6)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMinimumSize(QSize(36, 36))
        self.label_4.setMaximumSize(QSize(36, 36))
        self.label_4.setPixmap(QPixmap(u"images/icons/cil-magnifying-glass.png"))

        self.horizontalLayout_8.addWidget(self.label_4)

        self.lineEdit_2 = QLineEdit(self.frame_6)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setStyleSheet(u" QLineEdit {\n"
"               \n"
"	color: rgb(255, 255, 255);\n"
"                border-radius: 8px;\n"
"                padding: 8px;\n"
"            }\n"
"            QLineEdit:hover {\n"
"                border-color: #5EDDF3;\n"
"            }")

        self.horizontalLayout_8.addWidget(self.lineEdit_2)


        self.verticalLayout_23.addLayout(self.horizontalLayout_8)

        self.lw_dataset = QListWidget(self.frame_6)
        self.lw_dataset.setObjectName(u"lw_dataset")
        self.lw_dataset.setStyleSheet(u"QListWidget {\n"
"    \n"
"	background-color: rgb(37, 41, 48);\n"
"    \n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QListWidget::item {\n"
"    color: white;\n"
"   background-color: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0, stop: 0 rgb(61, 68, 82), stop: 1 rgb(37, 41, 48));\n"
"    border: 1px solid rgb(37, 41, 48);\n"
"    border-radius: 3px;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QListWidget::item:selected {\n"
"    background-color: #5EDDF3;\n"
"    color: black;\n"
"}\n"
"\n"
"QListWidget::item:hover {\n"
"    background-color: #5EDDF3;\n"
"color: black;\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_23.addWidget(self.lw_dataset)


        self.gridLayout_5.addWidget(self.frame_6, 1, 0, 2, 1)

        self.frame_8 = QFrame(self.frame_3)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"     QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_8.setFrameShape(QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Raised)
        self.verticalLayout_27 = QVBoxLayout(self.frame_8)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.verticalLayout_27.setContentsMargins(3, 3, 3, 0)
        self.tab_widget_edit = QTabWidget(self.frame_8)
        self.tab_widget_edit.setObjectName(u"tab_widget_edit")
        self.tab_widget_edit.setStyleSheet(u"QTabBar::tab {\n"
"                background-color: #323232;\n"
"                color: white;\n"
"                \n"
"                border-top-left-radius: 4px;\n"
"                border-top-right-radius: 4px;\n"
"                padding: 8px;\n"
"                margin-right: 2px;\n"
"            }\n"
"            QTabBar::tab:selected, QTabBar::tab:hover {\n"
"                background-color: #5EDDF3;\n"
"			\n"
"               \n"
"	color: rgb(0, 0, 0);\n"
"            }\n"
"            QTabWidget::pane {\n"
"                \n"
"                border-top-left-radius: 4px;\n"
"                border-top-right-radius: 4px;\n"
"                top: -2px;\n"
"            }\n"
"            QTabWidget::tab-bar {\n"
"                left: 0px;\n"
"            }\n"
"            QTabWidget::tab-bar:top {\n"
"                top: 0px;\n"
"            }")
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.verticalLayout_24 = QVBoxLayout(self.tab)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.gridLayout_3 = QGridLayout()
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.label_8 = QLabel(self.tab)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setEnabled(False)
        self.label_8.setStyleSheet(u"background-color: None;")

        self.gridLayout_3.addWidget(self.label_8, 0, 0, 1, 1)

        self.label_7 = QLabel(self.tab)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setEnabled(False)
        self.label_7.setStyleSheet(u"background-color: None;")

        self.gridLayout_3.addWidget(self.label_7, 1, 0, 1, 1)

        self.le_name_edit = QLineEdit(self.tab)
        self.le_name_edit.setObjectName(u"le_name_edit")
        self.le_name_edit.setStyleSheet(u" QLineEdit {\n"
"               \n"
"	color: rgb(255, 255, 255);\n"
"                border-radius: 8px;\n"
"                padding: 8px;\n"
"            }\n"
"           QLineEdit:hover {\n"
"   border-color: #5EDDF3;\n"
"  \n"
" \n"
"	background-color: rgb(37, 41, 48);\n"
"}")

        self.gridLayout_3.addWidget(self.le_name_edit, 0, 1, 1, 1)

        self.te_sigml_edit = QPlainTextEdit(self.tab)
        self.te_sigml_edit.setObjectName(u"te_sigml_edit")
        font8 = QFont()
        font8.setFamilies([u"Courier New"])
        self.te_sigml_edit.setFont(font8)
        self.te_sigml_edit.viewport().setProperty("cursor", QCursor(Qt.IBeamCursor))
        self.te_sigml_edit.setStyleSheet(u"QPlainTextEdit:hover {\n"
"  \n"
"   border-color: #5EDDF3;\n"
" \n"
"	background-color: rgb(37, 41, 48);\n"
"}")

        self.gridLayout_3.addWidget(self.te_sigml_edit, 1, 1, 1, 1)


        self.verticalLayout_24.addLayout(self.gridLayout_3)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer)

        self.pb_edit = QPushButton(self.tab)
        self.pb_edit.setObjectName(u"pb_edit")
        self.pb_edit.setMinimumSize(QSize(131, 0))
        self.pb_edit.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	icon:url(:/images/images/icons/icons8-confirm-50.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon12 = QIcon()
        icon12.addFile(u"images/icons/icons8-confirm-32.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_edit.setIcon(icon12)

        self.horizontalLayout_7.addWidget(self.pb_edit)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_2)


        self.verticalLayout_24.addLayout(self.horizontalLayout_7)

        icon13 = QIcon()
        icon13.addFile(u"images/icons/Icon feather-edit-2.png", QSize(), QIcon.Normal, QIcon.Off)
        self.tab_widget_edit.addTab(self.tab, icon13, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.verticalLayout_25 = QVBoxLayout(self.tab_2)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_25.addItem(self.verticalSpacer_2)

        self.label_5 = QLabel(self.tab_2)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setStyleSheet(u"background-color: None;")
        self.label_5.setWordWrap(True)

        self.verticalLayout_25.addWidget(self.label_5)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_25.addItem(self.verticalSpacer)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_3)

        self.pb_confirm_delete = QPushButton(self.tab_2)
        self.pb_confirm_delete.setObjectName(u"pb_confirm_delete")
        self.pb_confirm_delete.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	icon:url(:/images/images/icons/icons8-confirm-50.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_confirm_delete.setIcon(icon12)

        self.horizontalLayout_10.addWidget(self.pb_confirm_delete)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_4)


        self.verticalLayout_25.addLayout(self.horizontalLayout_10)

        icon14 = QIcon()
        icon14.addFile(u"images/icons/Icon material-delete.png", QSize(), QIcon.Normal, QIcon.Off)
        self.tab_widget_edit.addTab(self.tab_2, icon14, "")

        self.verticalLayout_27.addWidget(self.tab_widget_edit)


        self.gridLayout_5.addWidget(self.frame_8, 2, 1, 1, 1)

        self.frame_5 = QFrame(self.frame_3)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setMaximumSize(QSize(16777215, 76))
        self.frame_5.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_2 = QLabel(self.frame_5)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMaximumSize(QSize(55, 16777215))
        font9 = QFont()
        font9.setFamilies([u"Segoe UI"])
        font9.setPointSize(12)
        font9.setBold(True)
        font9.setItalic(False)
        self.label_2.setFont(font9)
        self.label_2.setStyleSheet(u"QLabel {{\n"
"                color: {QColor('#5EDDF3').name()};\n"
"                font-size: 24px;\n"
"                background-color: #222222;\n"
"                border-radius: 8px;\n"
"                padding: 16px;\n"
"            }}")

        self.horizontalLayout_6.addWidget(self.label_2)

        self.label_3 = QLabel(self.frame_5)
        self.label_3.setObjectName(u"label_3")
        font10 = QFont()
        font10.setFamilies([u"Segoe UI Semibold"])
        font10.setPointSize(12)
        font10.setBold(True)
        font10.setItalic(False)
        self.label_3.setFont(font10)
        self.label_3.setStyleSheet(u"\n"
"\n"
"               \n"
" background : None;\n"
"padding:0px;\n"
"  \n"
"\n"
"")

        self.horizontalLayout_6.addWidget(self.label_3)


        self.gridLayout_5.addWidget(self.frame_5, 0, 0, 1, 1)

        self.frame_7 = QFrame(self.frame_3)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setMaximumSize(QSize(16777215, 160))
        self.frame_7.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"     QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_7.setFrameShape(QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Raised)
        self.verticalLayout_28 = QVBoxLayout(self.frame_7)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.verticalLayout_28.setContentsMargins(0, -1, -1, -1)
        self.gridLayout_4 = QGridLayout()
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.label_6 = QLabel(self.frame_7)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setStyleSheet(u"background-color: None;")

        self.gridLayout_4.addWidget(self.label_6, 0, 0, 1, 1)

        self.label_9 = QLabel(self.frame_7)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setStyleSheet(u"background-color: None;")

        self.gridLayout_4.addWidget(self.label_9, 1, 0, 1, 1)

        self.tb_sigml = QTextBrowser(self.frame_7)
        self.tb_sigml.setObjectName(u"tb_sigml")
        self.tb_sigml.setMaximumSize(QSize(16777215, 150))
        self.tb_sigml.setFont(font8)
        self.tb_sigml.setStyleSheet(u" QTextBrowser:hover {\n"
"        \n"
"     \n"
"	\n"
"	background-color: rgb(39, 43, 50);\n"
"    }")
        self.tb_sigml.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        self.gridLayout_4.addWidget(self.tb_sigml, 1, 1, 1, 1)

        self.label_10 = QLabel(self.frame_7)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setStyleSheet(u" QLabel:hover {\n"
"        \n"
"     \n"
"	\n"
"	background-color: rgb(39, 43, 50);\n"
"    }")

        self.gridLayout_4.addWidget(self.label_10, 0, 1, 1, 1)


        self.verticalLayout_28.addLayout(self.gridLayout_4)


        self.gridLayout_5.addWidget(self.frame_7, 0, 1, 2, 1)


        self.verticalLayout_26.addWidget(self.frame_3)

        self.stackedWidget.addWidget(self.Edit_database)
        self.SSL_learn_page = QWidget()
        self.SSL_learn_page.setObjectName(u"SSL_learn_page")
        self.verticalLayout_22 = QVBoxLayout(self.SSL_learn_page)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.frame_4 = QFrame(self.SSL_learn_page)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setStyleSheet(u"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #282c34, stop:1 rgb(33, 37, 43)); /* gradient fill with dark blue to lighter blue */\n"
"\n"
"  border-radius: 5px; /* rounded corners */\n"
"  padding: 10px; /* add some padding to the frame */\n"
"  color: #FFFFFF; /* white text color */")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.gridLayout_10 = QGridLayout(self.frame_4)
        self.gridLayout_10.setObjectName(u"gridLayout_10")
        self.frame_11 = QFrame(self.frame_4)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setMaximumSize(QSize(300, 16777215))
        self.frame_11.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"     \n"
"    }")
        self.frame_11.setFrameShape(QFrame.StyledPanel)
        self.frame_11.setFrameShadow(QFrame.Raised)
        self.gridLayout_6 = QGridLayout(self.frame_11)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.pb_alp = QPushButton(self.frame_11)
        self.pb_alp.setObjectName(u"pb_alp")
        self.pb_alp.setFont(font3)
        self.pb_alp.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon15 = QIcon()
        icon15.addFile(u"images/icons/Group 34.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_alp.setIcon(icon15)

        self.gridLayout_6.addWidget(self.pb_alp, 0, 0, 1, 2)

        self.pb_num = QPushButton(self.frame_11)
        self.pb_num.setObjectName(u"pb_num")
        self.pb_num.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon16 = QIcon()
        icon16.addFile(u"images/icons/icons8-numbers-30.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_num.setIcon(icon16)

        self.gridLayout_6.addWidget(self.pb_num, 0, 2, 1, 1)

        self.pb_wea = QPushButton(self.frame_11)
        self.pb_wea.setObjectName(u"pb_wea")
        self.pb_wea.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon17 = QIcon()
        icon17.addFile(u"images/icons/icons8-asia-50.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_wea.setIcon(icon17)

        self.gridLayout_6.addWidget(self.pb_wea, 1, 0, 1, 1)

        self.pb_eng = QPushButton(self.frame_11)
        self.pb_eng.setObjectName(u"pb_eng")
        self.pb_eng.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon18 = QIcon()
        icon18.addFile(u"images/icons/ABC.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_eng.setIcon(icon18)
        self.pb_eng.setChecked(False)

        self.gridLayout_6.addWidget(self.pb_eng, 1, 1, 1, 2)


        self.gridLayout_10.addWidget(self.frame_11, 0, 0, 1, 1)

        self.frame_12 = QFrame(self.frame_4)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setMinimumSize(QSize(0, 200))
        self.frame_12.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
" QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_12.setFrameShape(QFrame.StyledPanel)
        self.frame_12.setFrameShadow(QFrame.Raised)
        self.verticalLayout_40 = QVBoxLayout(self.frame_12)
        self.verticalLayout_40.setObjectName(u"verticalLayout_40")
        self.listWidget = QListWidget(self.frame_12)
        self.listWidget.setObjectName(u"listWidget")
        self.listWidget.setStyleSheet(u"QListWidget {\n"
"    \n"
"	background-color: rgb(37, 41, 48);\n"
"    \n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QListWidget::item {\n"
"    color: white;\n"
"   background-color: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0, stop: 0 rgb(61, 68, 82), stop: 1 rgb(37, 41, 48));\n"
"    border: 1px solid rgb(37, 41, 48);\n"
"    border-radius: 3px;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QListWidget::item:selected {\n"
"    background-color: #5EDDF3;\n"
"    color: black;\n"
"}\n"
"\n"
"QListWidget::item:hover {\n"
"    background-color: #5EDDF3;\n"
"color: black;\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_40.addWidget(self.listWidget)


        self.gridLayout_10.addWidget(self.frame_12, 0, 1, 2, 1)

        self.frame_16 = QFrame(self.frame_4)
        self.frame_16.setObjectName(u"frame_16")
        self.frame_16.setMaximumSize(QSize(300, 126))
        self.frame_16.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 9px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_16.setFrameShape(QFrame.StyledPanel)
        self.frame_16.setFrameShadow(QFrame.Raised)
        self.gridLayout_7 = QGridLayout(self.frame_16)
        self.gridLayout_7.setObjectName(u"gridLayout_7")
        self.pb_cit = QPushButton(self.frame_16)
        self.pb_cit.setObjectName(u"pb_cit")
        self.pb_cit.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")

        self.gridLayout_7.addWidget(self.pb_cit, 0, 0, 1, 1)

        self.pb_place = QPushButton(self.frame_16)
        self.pb_place.setObjectName(u"pb_place")
        self.pb_place.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")

        self.gridLayout_7.addWidget(self.pb_place, 0, 1, 1, 2)

        self.pb_verb = QPushButton(self.frame_16)
        self.pb_verb.setObjectName(u"pb_verb")
        self.pb_verb.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_verb.setChecked(False)

        self.gridLayout_7.addWidget(self.pb_verb, 0, 3, 1, 2)

        self.pb_noun = QPushButton(self.frame_16)
        self.pb_noun.setObjectName(u"pb_noun")
        self.pb_noun.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_noun.setChecked(False)

        self.gridLayout_7.addWidget(self.pb_noun, 1, 0, 1, 2)

        self.pb_person = QPushButton(self.frame_16)
        self.pb_person.setObjectName(u"pb_person")
        self.pb_person.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")

        self.gridLayout_7.addWidget(self.pb_person, 1, 2, 1, 2)

        self.pb_vrb_3 = QPushButton(self.frame_16)
        self.pb_vrb_3.setObjectName(u"pb_vrb_3")
        self.pb_vrb_3.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_vrb_3.setChecked(False)

        self.gridLayout_7.addWidget(self.pb_vrb_3, 1, 4, 1, 1)


        self.gridLayout_10.addWidget(self.frame_16, 1, 0, 2, 1)

        self.frame_13 = QFrame(self.frame_4)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"   QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_13.setFrameShape(QFrame.StyledPanel)
        self.frame_13.setFrameShadow(QFrame.Raised)
        self.verticalLayout_29 = QVBoxLayout(self.frame_13)
        self.verticalLayout_29.setSpacing(13)
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.verticalLayout_29.setContentsMargins(-1, 5, -1, -1)
        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_55 = QLabel(self.frame_13)
        self.label_55.setObjectName(u"label_55")
        self.label_55.setFont(font5)
        self.label_55.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_55.setPixmap(QPixmap(u"images/icons/icons8-note-64.png"))

        self.horizontalLayout_13.addWidget(self.label_55)

        self.label_25 = QLabel(self.frame_13)
        self.label_25.setObjectName(u"label_25")
        self.label_25.setFont(font6)
        self.label_25.setStyleSheet(u" QLabel {\n"
"        \n"
"	\n"
"	background-color: none;\n"
"padding:0px;\n"
"       \n"
"    }\n"
"\n"
"")

        self.horizontalLayout_13.addWidget(self.label_25)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_13.addItem(self.horizontalSpacer_5)

        self.pb_copy = QPushButton(self.frame_13)
        self.pb_copy.setObjectName(u"pb_copy")
        self.pb_copy.setMinimumSize(QSize(28, 28))
        self.pb_copy.setMaximumSize(QSize(28, 28))
        self.pb_copy.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_copy.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"                  icon:url(:/images/images/icons/copy-white.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.pb_copy.setIcon(icon8)
        self.pb_copy.setIconSize(QSize(20, 20))

        self.horizontalLayout_13.addWidget(self.pb_copy)

        self.pb_save = QPushButton(self.frame_13)
        self.pb_save.setObjectName(u"pb_save")
        self.pb_save.setMinimumSize(QSize(28, 28))
        self.pb_save.setMaximumSize(QSize(28, 28))
        self.pb_save.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_save.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"                icon: url(:/images/images/icons/disk-black.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.pb_save.setIcon(icon9)
        self.pb_save.setIconSize(QSize(20, 20))

        self.horizontalLayout_13.addWidget(self.pb_save)


        self.verticalLayout_29.addLayout(self.horizontalLayout_13)

        self.pte_mynote = QPlainTextEdit(self.frame_13)
        self.pte_mynote.setObjectName(u"pte_mynote")
        self.pte_mynote.setStyleSheet(u"QPlainTextEdit:hover {\n"
"  \n"
"  \n"
" border-color: #5EDDF3;\n"
"	background-color: rgb(37, 41, 48);\n"
"}")

        self.verticalLayout_29.addWidget(self.pte_mynote)


        self.gridLayout_10.addWidget(self.frame_13, 2, 1, 2, 1)

        self.frame_20 = QFrame(self.frame_4)
        self.frame_20.setObjectName(u"frame_20")
        self.frame_20.setMaximumSize(QSize(300, 16777215))
        self.frame_20.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 9px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_20.setFrameShape(QFrame.StyledPanel)
        self.frame_20.setFrameShadow(QFrame.Raised)
        self.gridLayout_9 = QGridLayout(self.frame_20)
        self.gridLayout_9.setObjectName(u"gridLayout_9")
        self.pb_cit_2 = QPushButton(self.frame_20)
        self.pb_cit_2.setObjectName(u"pb_cit_2")
        self.pb_cit_2.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon19 = QIcon()
        icon19.addFile(u"images/icons/icons8-running-50.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_cit_2.setIcon(icon19)

        self.gridLayout_9.addWidget(self.pb_cit_2, 0, 0, 1, 1)

        self.pb_rel = QPushButton(self.frame_20)
        self.pb_rel.setObjectName(u"pb_rel")
        self.pb_rel.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon20 = QIcon()
        icon20.addFile(u"images/icons/religion.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_rel.setIcon(icon20)

        self.gridLayout_9.addWidget(self.pb_rel, 0, 1, 1, 2)

        self.pb_vrb_7 = QPushButton(self.frame_20)
        self.pb_vrb_7.setObjectName(u"pb_vrb_7")
        self.pb_vrb_7.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_vrb_7.setChecked(False)

        self.gridLayout_9.addWidget(self.pb_vrb_7, 1, 0, 1, 1)

        self.pb_vrb_8 = QPushButton(self.frame_20)
        self.pb_vrb_8.setObjectName(u"pb_vrb_8")
        self.pb_vrb_8.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_vrb_8.setChecked(False)

        self.gridLayout_9.addWidget(self.pb_vrb_8, 1, 1, 1, 1)

        self.pb_vrb_9 = QPushButton(self.frame_20)
        self.pb_vrb_9.setObjectName(u"pb_vrb_9")
        self.pb_vrb_9.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_vrb_9.setChecked(False)

        self.gridLayout_9.addWidget(self.pb_vrb_9, 1, 2, 1, 1)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.gridLayout_9.addItem(self.verticalSpacer_3, 2, 0, 1, 1)


        self.gridLayout_10.addWidget(self.frame_20, 3, 0, 1, 1)


        self.verticalLayout_22.addWidget(self.frame_4)

        self.stackedWidget.addWidget(self.SSL_learn_page)
        self.SSL_translate_page = QWidget()
        self.SSL_translate_page.setObjectName(u"SSL_translate_page")
        self.verticalLayout_100 = QVBoxLayout(self.SSL_translate_page)
        self.verticalLayout_100.setObjectName(u"verticalLayout_100")
        self.frame_40 = QFrame(self.SSL_translate_page)
        self.frame_40.setObjectName(u"frame_40")
        self.frame_40.setStyleSheet(u"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #282c34, stop:1 rgb(33, 37, 43)); /* gradient fill with dark blue to lighter blue */\n"
"\n"
"  border-radius: 5px; /* rounded corners */\n"
"  padding: 10px; /* add some padding to the frame */\n"
"  color: #FFFFFF; /* white text color */")
        self.frame_40.setFrameShape(QFrame.StyledPanel)
        self.frame_40.setFrameShadow(QFrame.Raised)
        self.gridLayout_39 = QGridLayout(self.frame_40)
        self.gridLayout_39.setObjectName(u"gridLayout_39")
        self.frame_44 = QFrame(self.frame_40)
        self.frame_44.setObjectName(u"frame_44")
        self.frame_44.setMinimumSize(QSize(300, 0))
        self.frame_44.setMaximumSize(QSize(300, 16777215))
        self.frame_44.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 9px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_44.setFrameShape(QFrame.StyledPanel)
        self.frame_44.setFrameShadow(QFrame.Raised)
        self.verticalLayout_94 = QVBoxLayout(self.frame_44)
        self.verticalLayout_94.setObjectName(u"verticalLayout_94")
        self.verticalLayout_94.setContentsMargins(-1, -1, 6, 0)
        self.TabWidget_HandMode_2 = QTabWidget(self.frame_44)
        self.TabWidget_HandMode_2.setObjectName(u"TabWidget_HandMode_2")
        self.TabWidget_HandMode_2.setStyleSheet(u"QTabBar::tab {\n"
"                background-color: #323232;\n"
"                color: white;\n"
"                \n"
"                border-top-left-radius: 4px;\n"
"                border-top-right-radius: 4px;\n"
"                padding: 8px;\n"
"                margin-right: 2px;\n"
"            }\n"
"            QTabBar::tab:selected, QTabBar::tab:hover {\n"
"                background-color: #5EDDF3;\n"
"			\n"
"               \n"
"	color: rgb(0, 0, 0);\n"
"            }\n"
"            QTabWidget::pane {\n"
"                \n"
"                border-top-left-radius: 4px;\n"
"                border-top-right-radius: 4px;\n"
"                top: -2px;\n"
"            }\n"
"            QTabWidget::tab-bar {\n"
"                left: 0px;\n"
"            }\n"
"            QTabWidget::tab-bar:top {\n"
"                top: 0px;\n"
"            }")
        self.singlehand_2 = QWidget()
        self.singlehand_2.setObjectName(u"singlehand_2")
        self.verticalLayout_47 = QVBoxLayout(self.singlehand_2)
        self.verticalLayout_47.setObjectName(u"verticalLayout_47")
        self.verticalSpacer_26 = QSpacerItem(20, 18, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_47.addItem(self.verticalSpacer_26)

        self.upload_status_2 = QLabel(self.singlehand_2)
        self.upload_status_2.setObjectName(u"upload_status_2")
        self.upload_status_2.setStyleSheet(u"background:None;")

        self.verticalLayout_47.addWidget(self.upload_status_2)

        self.verticalSpacer_27 = QSpacerItem(20, 19, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_47.addItem(self.verticalSpacer_27)

        self.horizontalLayout_77 = QHBoxLayout()
        self.horizontalLayout_77.setObjectName(u"horizontalLayout_77")
        self.horizontalSpacer_63 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_77.addItem(self.horizontalSpacer_63)

        self.pb_upload_4 = QPushButton(self.singlehand_2)
        self.pb_upload_4.setObjectName(u"pb_upload_4")
        self.pb_upload_4.setFont(font3)
        self.pb_upload_4.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	icon: url(:/icons/images/icons/Icon awesome-upload.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon21 = QIcon()
        icon21.addFile(u"images/icons/Icon awesome-upload-w.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_upload_4.setIcon(icon21)

        self.horizontalLayout_77.addWidget(self.pb_upload_4)

        self.horizontalSpacer_64 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_77.addItem(self.horizontalSpacer_64)


        self.verticalLayout_47.addLayout(self.horizontalLayout_77)

        self.verticalSpacer_28 = QSpacerItem(20, 18, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_47.addItem(self.verticalSpacer_28)

        self.TabWidget_HandMode_2.addTab(self.singlehand_2, "")
        self.bothhands_2 = QWidget()
        self.bothhands_2.setObjectName(u"bothhands_2")
        self.verticalLayout_95 = QVBoxLayout(self.bothhands_2)
        self.verticalLayout_95.setObjectName(u"verticalLayout_95")
        self.verticalSpacer_29 = QSpacerItem(20, 52, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_95.addItem(self.verticalSpacer_29)

        self.horizontalLayout_78 = QHBoxLayout()
        self.horizontalLayout_78.setObjectName(u"horizontalLayout_78")
        self.horizontalSpacer_69 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_78.addItem(self.horizontalSpacer_69)

        self.pb_upload_5 = QPushButton(self.bothhands_2)
        self.pb_upload_5.setObjectName(u"pb_upload_5")
        self.pb_upload_5.setFont(font3)
        self.pb_upload_5.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	icon: url(:/icons/images/icons/Icon awesome-upload.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_upload_5.setIcon(icon21)

        self.horizontalLayout_78.addWidget(self.pb_upload_5)

        self.horizontalSpacer_70 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_78.addItem(self.horizontalSpacer_70)


        self.verticalLayout_95.addLayout(self.horizontalLayout_78)

        self.verticalSpacer_30 = QSpacerItem(20, 52, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_95.addItem(self.verticalSpacer_30)

        self.TabWidget_HandMode_2.addTab(self.bothhands_2, "")

        self.verticalLayout_94.addWidget(self.TabWidget_HandMode_2)


        self.gridLayout_39.addWidget(self.frame_44, 0, 0, 2, 1)

        self.frame_45 = QFrame(self.frame_40)
        self.frame_45.setObjectName(u"frame_45")
        self.frame_45.setMaximumSize(QSize(16777215, 130))
        self.frame_45.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"     QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_45.setFrameShape(QFrame.StyledPanel)
        self.frame_45.setFrameShadow(QFrame.Raised)
        self.verticalLayout_96 = QVBoxLayout(self.frame_45)
        self.verticalLayout_96.setObjectName(u"verticalLayout_96")
        self.verticalLayout_96.setContentsMargins(-1, 3, -1, -1)
        self.horizontalLayout_79 = QHBoxLayout()
        self.horizontalLayout_79.setObjectName(u"horizontalLayout_79")
        self.horizontalLayout_80 = QHBoxLayout()
        self.horizontalLayout_80.setObjectName(u"horizontalLayout_80")
        self.label_63 = QLabel(self.frame_45)
        self.label_63.setObjectName(u"label_63")
        self.label_63.setFont(font5)
        self.label_63.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_63.setPixmap(QPixmap(u"images/icons/xczcx.png"))

        self.horizontalLayout_80.addWidget(self.label_63)

        self.label_64 = QLabel(self.frame_45)
        self.label_64.setObjectName(u"label_64")
        font11 = QFont()
        font11.setFamilies([u"Segoe UI Semibold"])
        font11.setPointSize(12)
        self.label_64.setFont(font11)
        self.label_64.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_80.addWidget(self.label_64)


        self.horizontalLayout_79.addLayout(self.horizontalLayout_80)

        self.horizontalSpacer_30 = QSpacerItem(13, 13, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_79.addItem(self.horizontalSpacer_30)

        self.horizontalLayout_42 = QHBoxLayout()
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.label_20 = QLabel(self.frame_45)
        self.label_20.setObjectName(u"label_20")
        font12 = QFont()
        font12.setPointSize(9)
        self.label_20.setFont(font12)
        self.label_20.setStyleSheet(u"background:None;\n"
"padding: 0px;")

        self.horizontalLayout_42.addWidget(self.label_20)

        self.le_autohamno_name_2 = QLineEdit(self.frame_45)
        self.le_autohamno_name_2.setObjectName(u"le_autohamno_name_2")
        self.le_autohamno_name_2.setStyleSheet(u"padding: 0px;")
        self.le_autohamno_name_2.setReadOnly(True)

        self.horizontalLayout_42.addWidget(self.le_autohamno_name_2)


        self.horizontalLayout_79.addLayout(self.horizontalLayout_42)


        self.verticalLayout_96.addLayout(self.horizontalLayout_79)

        self.recog_info_2 = QTextBrowser(self.frame_45)
        self.recog_info_2.setObjectName(u"recog_info_2")
        font13 = QFont()
        font13.setFamilies([u"Hamnosysunicode"])
        self.recog_info_2.setFont(font13)
        self.recog_info_2.setStyleSheet(u" QTextBrowser:hover {\n"
"        \n"
"     \n"
"	\n"
"	background-color: rgb(39, 43, 50);\n"
"    }")
        self.recog_info_2.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        self.verticalLayout_96.addWidget(self.recog_info_2)


        self.gridLayout_39.addWidget(self.frame_45, 0, 1, 1, 1)

        self.frame_46 = QFrame(self.frame_40)
        self.frame_46.setObjectName(u"frame_46")
        self.frame_46.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"     QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_46.setFrameShape(QFrame.StyledPanel)
        self.frame_46.setFrameShadow(QFrame.Raised)
        self.verticalLayout_97 = QVBoxLayout(self.frame_46)
        self.verticalLayout_97.setObjectName(u"verticalLayout_97")
        self.horizontalLayout_39 = QHBoxLayout()
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.horizontalLayout_43 = QHBoxLayout()
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.label_59 = QLabel(self.frame_46)
        self.label_59.setObjectName(u"label_59")
        self.label_59.setFont(font5)
        self.label_59.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_59.setPixmap(QPixmap(u"images/icons/Icon material-perm-data-setting.png"))

        self.horizontalLayout_43.addWidget(self.label_59)

        self.label_60 = QLabel(self.frame_46)
        self.label_60.setObjectName(u"label_60")
        self.label_60.setFont(font11)
        self.label_60.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_43.addWidget(self.label_60)


        self.horizontalLayout_39.addLayout(self.horizontalLayout_43)

        self.horizontalSpacer_28 = QSpacerItem(13, 13, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_39.addItem(self.horizontalSpacer_28)

        self.horizontalLayout_81 = QHBoxLayout()
        self.horizontalLayout_81.setSpacing(2)
        self.horizontalLayout_81.setObjectName(u"horizontalLayout_81")
        self.image_fullView_2 = QPushButton(self.frame_46)
        self.image_fullView_2.setObjectName(u"image_fullView_2")
        self.image_fullView_2.setMinimumSize(QSize(28, 28))
        self.image_fullView_2.setMaximumSize(QSize(28, 28))
        self.image_fullView_2.setFont(font4)
        self.image_fullView_2.setCursor(QCursor(Qt.PointingHandCursor))
        self.image_fullView_2.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"                 \n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.image_fullView_2.setIcon(icon3)
        self.image_fullView_2.setIconSize(QSize(20, 20))

        self.horizontalLayout_81.addWidget(self.image_fullView_2)

        self.pb_copy_9 = QPushButton(self.frame_46)
        self.pb_copy_9.setObjectName(u"pb_copy_9")
        self.pb_copy_9.setMinimumSize(QSize(28, 28))
        self.pb_copy_9.setMaximumSize(QSize(28, 28))
        self.pb_copy_9.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_copy_9.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"                 icon: url(:/images/images/icons/copy-white.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.pb_copy_9.setIcon(icon8)
        self.pb_copy_9.setIconSize(QSize(16, 16))

        self.horizontalLayout_81.addWidget(self.pb_copy_9)

        self.pb_save_9 = QPushButton(self.frame_46)
        self.pb_save_9.setObjectName(u"pb_save_9")
        self.pb_save_9.setMinimumSize(QSize(28, 28))
        self.pb_save_9.setMaximumSize(QSize(28, 28))
        self.pb_save_9.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_save_9.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"                icon: url(:/images/images/icons/disk-black.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.pb_save_9.setIcon(icon9)
        self.pb_save_9.setIconSize(QSize(16, 16))

        self.horizontalLayout_81.addWidget(self.pb_save_9)


        self.horizontalLayout_39.addLayout(self.horizontalLayout_81)


        self.verticalLayout_97.addLayout(self.horizontalLayout_39)

        self.scrollArea_21 = QScrollArea(self.frame_46)
        self.scrollArea_21.setObjectName(u"scrollArea_21")
        self.scrollArea_21.setWidgetResizable(True)
        self.scrollAreaWidgetContents_22 = QWidget()
        self.scrollAreaWidgetContents_22.setObjectName(u"scrollAreaWidgetContents_22")
        self.scrollAreaWidgetContents_22.setGeometry(QRect(0, 0, 418, 107))
        self.verticalLayout_98 = QVBoxLayout(self.scrollAreaWidgetContents_22)
        self.verticalLayout_98.setObjectName(u"verticalLayout_98")
        self.detected_image_2 = QLabel(self.scrollAreaWidgetContents_22)
        self.detected_image_2.setObjectName(u"detected_image_2")
        self.detected_image_2.setStyleSheet(u"background: None;")

        self.verticalLayout_98.addWidget(self.detected_image_2)

        self.scrollArea_21.setWidget(self.scrollAreaWidgetContents_22)

        self.verticalLayout_97.addWidget(self.scrollArea_21)

        self.horizontalLayout_82 = QHBoxLayout()
        self.horizontalLayout_82.setObjectName(u"horizontalLayout_82")
        self.horizontalLayout_83 = QHBoxLayout()
        self.horizontalLayout_83.setObjectName(u"horizontalLayout_83")
        self.label_27 = QLabel(self.frame_46)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setStyleSheet(u"background:None;")

        self.horizontalLayout_83.addWidget(self.label_27)

        self.hamnoLineEdit_3 = QLineEdit(self.frame_46)
        self.hamnoLineEdit_3.setObjectName(u"hamnoLineEdit_3")
        self.hamnoLineEdit_3.setMinimumSize(QSize(0, 30))
        font14 = QFont()
        font14.setFamilies([u"Hamnosysunicode"])
        font14.setPointSize(20)
        self.hamnoLineEdit_3.setFont(font14)
        self.hamnoLineEdit_3.setStyleSheet(u"padding: 0px;")
        self.hamnoLineEdit_3.setReadOnly(True)

        self.horizontalLayout_83.addWidget(self.hamnoLineEdit_3)


        self.horizontalLayout_82.addLayout(self.horizontalLayout_83)

        self.pb_view_sigml_3 = QPushButton(self.frame_46)
        self.pb_view_sigml_3.setObjectName(u"pb_view_sigml_3")
        self.pb_view_sigml_3.setMinimumSize(QSize(89, 0))
        self.pb_view_sigml_3.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	    icon:url(:/images/images/icons/asbj.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon22 = QIcon()
        icon22.addFile(u"images/icons/Icon awesome-code.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_view_sigml_3.setIcon(icon22)

        self.horizontalLayout_82.addWidget(self.pb_view_sigml_3)


        self.verticalLayout_97.addLayout(self.horizontalLayout_82)


        self.gridLayout_39.addWidget(self.frame_46, 1, 1, 2, 1)

        self.frame_47 = QFrame(self.frame_40)
        self.frame_47.setObjectName(u"frame_47")
        self.frame_47.setMinimumSize(QSize(0, 82))
        self.frame_47.setMaximumSize(QSize(300, 16777215))
        self.frame_47.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_47.setFrameShape(QFrame.StyledPanel)
        self.frame_47.setFrameShadow(QFrame.Raised)
        self.verticalLayout_99 = QVBoxLayout(self.frame_47)
        self.verticalLayout_99.setObjectName(u"verticalLayout_99")
        self.verticalLayout_99.setContentsMargins(-1, 6, -1, 6)
        self.horizontalLayout_84 = QHBoxLayout()
        self.horizontalLayout_84.setObjectName(u"horizontalLayout_84")
        self.label_28 = QLabel(self.frame_47)
        self.label_28.setObjectName(u"label_28")
        self.label_28.setFont(font12)
        self.label_28.setStyleSheet(u"background:None;\n"
"padding: 0px;")

        self.horizontalLayout_84.addWidget(self.label_28)

        self.doubleSpinBox_2 = QDoubleSpinBox(self.frame_47)
        self.doubleSpinBox_2.setObjectName(u"doubleSpinBox_2")
        self.doubleSpinBox_2.setStyleSheet(u"padding:4px;")
        self.doubleSpinBox_2.setDecimals(1)
        self.doubleSpinBox_2.setMaximum(1.000000000000000)
        self.doubleSpinBox_2.setSingleStep(0.100000000000000)
        self.doubleSpinBox_2.setValue(0.500000000000000)

        self.horizontalLayout_84.addWidget(self.doubleSpinBox_2)

        self.horizontalSpacer_31 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_84.addItem(self.horizontalSpacer_31)


        self.verticalLayout_99.addLayout(self.horizontalLayout_84)

        self.horizontalLayout_85 = QHBoxLayout()
        self.horizontalLayout_85.setObjectName(u"horizontalLayout_85")
        self.horizontalSpacer_33 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_85.addItem(self.horizontalSpacer_33)

        self.pb_autodetct_2 = QPushButton(self.frame_47)
        self.pb_autodetct_2.setObjectName(u"pb_autodetct_2")
        self.pb_autodetct_2.setEnabled(False)
        font15 = QFont()
        font15.setFamilies([u"Segoe UI"])
        font15.setBold(False)
        font15.setItalic(False)
        self.pb_autodetct_2.setFont(font15)
        self.pb_autodetct_2.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	icon: url(:/images/images/icons/Icon material-settings-applications.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon23 = QIcon()
        icon23.addFile(u"images/icons/bjsabjdas.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_autodetct_2.setIcon(icon23)

        self.horizontalLayout_85.addWidget(self.pb_autodetct_2)

        self.horizontalSpacer_71 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_85.addItem(self.horizontalSpacer_71)


        self.verticalLayout_99.addLayout(self.horizontalLayout_85)


        self.gridLayout_39.addWidget(self.frame_47, 2, 0, 1, 1)


        self.verticalLayout_100.addWidget(self.frame_40)

        self.stackedWidget.addWidget(self.SSL_translate_page)
        self.ManualHamno = QWidget()
        self.ManualHamno.setObjectName(u"ManualHamno")
        self.verticalLayout_62 = QVBoxLayout(self.ManualHamno)
        self.verticalLayout_62.setObjectName(u"verticalLayout_62")
        self.frame_32 = QFrame(self.ManualHamno)
        self.frame_32.setObjectName(u"frame_32")
        self.frame_32.setStyleSheet(u"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #282c34, stop:1 rgb(33, 37, 43)); /* gradient fill with dark blue to lighter blue */\n"
"\n"
"  border-radius: 5px; /* rounded corners */\n"
"  padding: 10px; /* add some padding to the frame */\n"
"  color: #FFFFFF; /* white text color */")
        self.frame_32.setFrameShape(QFrame.StyledPanel)
        self.frame_32.setFrameShadow(QFrame.Raised)
        self.verticalLayout_93 = QVBoxLayout(self.frame_32)
        self.verticalLayout_93.setSpacing(6)
        self.verticalLayout_93.setObjectName(u"verticalLayout_93")
        self.verticalLayout_93.setContentsMargins(0, 0, 0, 0)
        self.tabWidget = QTabWidget(self.frame_32)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setStyleSheet(u"QTabBar::tab {\n"
"                background-color: #323232;\n"
"                color: white;\n"
"                \n"
"                border-top-left-radius: 4px;\n"
"                border-top-right-radius: 4px;\n"
"                padding: 4px;\n"
"                margin-right: 2px;\n"
"            }\n"
"            QTabBar::tab:selected, QTabBar::tab:hover {\n"
"                background-color: #5EDDF3;\n"
"			\n"
"               \n"
"	color: rgb(0, 0, 0);\n"
"            }\n"
"            QTabWidget::pane {\n"
"                \n"
"                border-top-left-radius: 4px;\n"
"                border-top-right-radius: 4px;\n"
"                top: -2px;\n"
"            }\n"
"            QTabWidget::tab-bar {\n"
"                left: 0px;\n"
"            }\n"
"            QTabWidget::tab-bar:top {\n"
"                top: 0px;\n"
"            }")
        self.tabWidget.setTabShape(QTabWidget.Rounded)
        self.tabWidget.setElideMode(Qt.ElideRight)
        self.widget = QWidget()
        self.widget.setObjectName(u"widget")
        self.verticalLayout_52 = QVBoxLayout(self.widget)
        self.verticalLayout_52.setObjectName(u"verticalLayout_52")
        self.tabWidget_2 = QTabWidget(self.widget)
        self.tabWidget_2.setObjectName(u"tabWidget_2")
        self.tabWidget_2.setTabPosition(QTabWidget.North)
        self.tab_5 = QWidget()
        self.tab_5.setObjectName(u"tab_5")
        self.verticalLayout_53 = QVBoxLayout(self.tab_5)
        self.verticalLayout_53.setObjectName(u"verticalLayout_53")
        self.scrollArea_2 = QScrollArea(self.tab_5)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 964, 274))
        self.verticalLayout_54 = QVBoxLayout(self.scrollAreaWidgetContents_2)
        self.verticalLayout_54.setObjectName(u"verticalLayout_54")
        self.horizontalLayout_21 = QHBoxLayout()
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.gridLayout_13 = QGridLayout()
        self.gridLayout_13.setObjectName(u"gridLayout_13")
        self.hs_s_7 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_7.setObjectName(u"hs_s_7")
        icon24 = QIcon()
        icon24.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_7_hampinch12.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_7.setIcon(icon24)
        self.hs_s_7.setIconSize(QSize(100, 100))

        self.gridLayout_13.addWidget(self.hs_s_7, 1, 0, 1, 1)

        self.hs_s_1 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_1.setObjectName(u"hs_s_1")
        icon25 = QIcon()
        icon25.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_1_hamfist.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_1.setIcon(icon25)
        self.hs_s_1.setIconSize(QSize(100, 100))
        self.hs_s_1.setChecked(False)

        self.gridLayout_13.addWidget(self.hs_s_1, 0, 0, 1, 1)

        self.hs_s_9 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_9.setObjectName(u"hs_s_9")
        icon26 = QIcon()
        icon26.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_9_hampinch12open.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_9.setIcon(icon26)
        self.hs_s_9.setIconSize(QSize(100, 100))

        self.gridLayout_13.addWidget(self.hs_s_9, 1, 2, 1, 1)

        self.hs_s_10 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_10.setObjectName(u"hs_s_10")
        icon27 = QIcon()
        icon27.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_10_hamcee12.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_10.setIcon(icon27)
        self.hs_s_10.setIconSize(QSize(100, 100))

        self.gridLayout_13.addWidget(self.hs_s_10, 1, 3, 1, 1)

        self.hs_s_3 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_3.setObjectName(u"hs_s_3")
        icon28 = QIcon()
        icon28.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_3_hamfinger2.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_3.setIcon(icon28)
        self.hs_s_3.setIconSize(QSize(100, 100))

        self.gridLayout_13.addWidget(self.hs_s_3, 0, 2, 1, 1)

        self.hs_s_8 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_8.setObjectName(u"hs_s_8")
        icon29 = QIcon()
        icon29.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_8_hampinchall.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_8.setIcon(icon29)
        self.hs_s_8.setIconSize(QSize(100, 100))

        self.gridLayout_13.addWidget(self.hs_s_8, 1, 1, 1, 1)

        self.hs_s_12 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_12.setObjectName(u"hs_s_12")
        icon30 = QIcon()
        icon30.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_12_hamceeopen.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_12.setIcon(icon30)
        self.hs_s_12.setIconSize(QSize(100, 100))

        self.gridLayout_13.addWidget(self.hs_s_12, 1, 5, 1, 1)

        self.hs_s_5 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_5.setObjectName(u"hs_s_5")
        icon31 = QIcon()
        icon31.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_5_hamfinger23spread.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_5.setIcon(icon31)
        self.hs_s_5.setIconSize(QSize(100, 100))

        self.gridLayout_13.addWidget(self.hs_s_5, 0, 4, 1, 1)

        self.hs_s_4 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_4.setObjectName(u"hs_s_4")
        icon32 = QIcon()
        icon32.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_4_hamfinger23.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_4.setIcon(icon32)
        self.hs_s_4.setIconSize(QSize(100, 100))

        self.gridLayout_13.addWidget(self.hs_s_4, 0, 3, 1, 1)

        self.hs_s_11 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_11.setObjectName(u"hs_s_11")
        icon33 = QIcon()
        icon33.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_11_hamceeall.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_11.setIcon(icon33)
        self.hs_s_11.setIconSize(QSize(100, 100))

        self.gridLayout_13.addWidget(self.hs_s_11, 1, 4, 1, 1)

        self.hs_s_2 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_2.setObjectName(u"hs_s_2")
        icon34 = QIcon()
        icon34.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_2_hamflathand.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_2.setIcon(icon34)
        self.hs_s_2.setIconSize(QSize(100, 100))
        self.hs_s_2.setCheckable(True)
        self.hs_s_2.setChecked(False)

        self.gridLayout_13.addWidget(self.hs_s_2, 0, 1, 1, 1)

        self.hs_s_6 = QRadioButton(self.scrollAreaWidgetContents_2)
        self.hs_s_6.setObjectName(u"hs_s_6")
        icon35 = QIcon()
        icon35.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/bhs_6_hamfinger2345.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_s_6.setIcon(icon35)
        self.hs_s_6.setIconSize(QSize(100, 100))

        self.gridLayout_13.addWidget(self.hs_s_6, 0, 5, 1, 1)


        self.horizontalLayout_21.addLayout(self.gridLayout_13)

        self.horizontalSpacer_37 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_21.addItem(self.horizontalSpacer_37)


        self.verticalLayout_54.addLayout(self.horizontalLayout_21)

        self.verticalSpacer_5 = QSpacerItem(20, 198, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_54.addItem(self.verticalSpacer_5)

        self.scrollArea_2.setWidget(self.scrollAreaWidgetContents_2)

        self.verticalLayout_53.addWidget(self.scrollArea_2)

        self.tabWidget_2.addTab(self.tab_5, "")
        self.tab_6 = QWidget()
        self.tab_6.setObjectName(u"tab_6")
        self.verticalLayout_55 = QVBoxLayout(self.tab_6)
        self.verticalLayout_55.setObjectName(u"verticalLayout_55")
        self.scrollArea_3 = QScrollArea(self.tab_6)
        self.scrollArea_3.setObjectName(u"scrollArea_3")
        self.scrollArea_3.setWidgetResizable(True)
        self.scrollAreaWidgetContents_3 = QWidget()
        self.scrollAreaWidgetContents_3.setObjectName(u"scrollAreaWidgetContents_3")
        self.scrollAreaWidgetContents_3.setGeometry(QRect(0, 0, 964, 526))
        self.verticalLayout_56 = QVBoxLayout(self.scrollAreaWidgetContents_3)
        self.verticalLayout_56.setObjectName(u"verticalLayout_56")
        self.horizontalLayout_51 = QHBoxLayout()
        self.horizontalLayout_51.setObjectName(u"horizontalLayout_51")
        self.gridLayout_15 = QGridLayout()
        self.gridLayout_15.setObjectName(u"gridLayout_15")
        self.hs_m_1 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_1.setObjectName(u"hs_m_1")
        icon36 = QIcon()
        icon36.addFile(u"../FYP Repo/Qt-App-class-based - Copy/HamnoImages/E00A.jpg", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_m_1.setIcon(icon36)
        self.hs_m_1.setIconSize(QSize(100, 100))
        self.hs_m_1.setCheckable(True)
        self.hs_m_1.setChecked(False)

        self.gridLayout_15.addWidget(self.hs_m_1, 0, 0, 1, 1)

        self.hs_m_18 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_18.setObjectName(u"hs_m_18")
        self.hs_m_18.setIcon(icon36)
        self.hs_m_18.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_18, 2, 5, 1, 1)

        self.hs_m_5 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_5.setObjectName(u"hs_m_5")
        self.hs_m_5.setIcon(icon36)
        self.hs_m_5.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_5, 0, 4, 1, 1)

        self.hs_m_6 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_6.setObjectName(u"hs_m_6")
        self.hs_m_6.setIcon(icon36)
        self.hs_m_6.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_6, 0, 5, 1, 1)

        self.hs_m_14 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_14.setObjectName(u"hs_m_14")
        self.hs_m_14.setIcon(icon36)
        self.hs_m_14.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_14, 2, 1, 1, 1)

        self.hs_m_3 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_3.setObjectName(u"hs_m_3")
        self.hs_m_3.setIcon(icon36)
        self.hs_m_3.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_3, 0, 2, 1, 1)

        self.hs_m_16 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_16.setObjectName(u"hs_m_16")
        self.hs_m_16.setIcon(icon36)
        self.hs_m_16.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_16, 2, 3, 1, 1)

        self.hs_m_4 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_4.setObjectName(u"hs_m_4")
        self.hs_m_4.setIcon(icon36)
        self.hs_m_4.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_4, 0, 3, 1, 1)

        self.hs_m_11 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_11.setObjectName(u"hs_m_11")
        self.hs_m_11.setIcon(icon36)
        self.hs_m_11.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_11, 1, 4, 1, 1)

        self.hs_m_2 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_2.setObjectName(u"hs_m_2")
        self.hs_m_2.setIcon(icon36)
        self.hs_m_2.setIconSize(QSize(100, 100))
        self.hs_m_2.setCheckable(True)

        self.gridLayout_15.addWidget(self.hs_m_2, 0, 1, 1, 1)

        self.hs_m_13 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_13.setObjectName(u"hs_m_13")
        self.hs_m_13.setIcon(icon36)
        self.hs_m_13.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_13, 2, 0, 1, 1)

        self.hs_m_12 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_12.setObjectName(u"hs_m_12")
        self.hs_m_12.setIcon(icon36)
        self.hs_m_12.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_12, 1, 5, 1, 1)

        self.hs_m_9 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_9.setObjectName(u"hs_m_9")
        self.hs_m_9.setIcon(icon36)
        self.hs_m_9.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_9, 1, 2, 1, 1)

        self.hs_m_7 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_7.setObjectName(u"hs_m_7")
        self.hs_m_7.setIcon(icon36)
        self.hs_m_7.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_7, 1, 0, 1, 1)

        self.hs_m_8 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_8.setObjectName(u"hs_m_8")
        self.hs_m_8.setIcon(icon36)
        self.hs_m_8.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_8, 1, 1, 1, 1)

        self.hs_m_10 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_10.setObjectName(u"hs_m_10")
        self.hs_m_10.setIcon(icon36)
        self.hs_m_10.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_10, 1, 3, 1, 1)

        self.hs_m_15 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_15.setObjectName(u"hs_m_15")
        self.hs_m_15.setIcon(icon36)
        self.hs_m_15.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_15, 2, 2, 1, 1)

        self.hs_m_17 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_17.setObjectName(u"hs_m_17")
        self.hs_m_17.setIcon(icon36)
        self.hs_m_17.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_17, 2, 4, 1, 1)

        self.hs_m_19 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_19.setObjectName(u"hs_m_19")
        self.hs_m_19.setIcon(icon36)
        self.hs_m_19.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_19, 3, 0, 1, 1)

        self.hs_m_20 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_20.setObjectName(u"hs_m_20")
        self.hs_m_20.setIcon(icon36)
        self.hs_m_20.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_20, 3, 1, 1, 1)

        self.hs_m_21 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_21.setObjectName(u"hs_m_21")
        self.hs_m_21.setIcon(icon36)
        self.hs_m_21.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_21, 3, 2, 1, 1)

        self.hs_m_22 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_22.setObjectName(u"hs_m_22")
        self.hs_m_22.setIcon(icon36)
        self.hs_m_22.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_22, 3, 3, 1, 1)

        self.hs_m_23 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_23.setObjectName(u"hs_m_23")
        self.hs_m_23.setIcon(icon36)
        self.hs_m_23.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_23, 3, 4, 1, 1)

        self.hs_m_24 = QRadioButton(self.scrollAreaWidgetContents_3)
        self.hs_m_24.setObjectName(u"hs_m_24")
        self.hs_m_24.setIcon(icon36)
        self.hs_m_24.setIconSize(QSize(100, 100))

        self.gridLayout_15.addWidget(self.hs_m_24, 3, 5, 1, 1)


        self.horizontalLayout_51.addLayout(self.gridLayout_15)

        self.horizontalSpacer_38 = QSpacerItem(21, 88, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_51.addItem(self.horizontalSpacer_38)


        self.verticalLayout_56.addLayout(self.horizontalLayout_51)

        self.verticalSpacer_6 = QSpacerItem(20, 25, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_56.addItem(self.verticalSpacer_6)

        self.scrollArea_3.setWidget(self.scrollAreaWidgetContents_3)

        self.verticalLayout_55.addWidget(self.scrollArea_3)

        self.tabWidget_2.addTab(self.tab_6, "")
        self.tab_18 = QWidget()
        self.tab_18.setObjectName(u"tab_18")
        self.verticalLayout_57 = QVBoxLayout(self.tab_18)
        self.verticalLayout_57.setObjectName(u"verticalLayout_57")
        self.scrollArea_4 = QScrollArea(self.tab_18)
        self.scrollArea_4.setObjectName(u"scrollArea_4")
        self.scrollArea_4.setWidgetResizable(True)
        self.scrollAreaWidgetContents_4 = QWidget()
        self.scrollAreaWidgetContents_4.setObjectName(u"scrollAreaWidgetContents_4")
        self.scrollAreaWidgetContents_4.setGeometry(QRect(0, 0, 964, 526))
        self.verticalLayout_58 = QVBoxLayout(self.scrollAreaWidgetContents_4)
        self.verticalLayout_58.setObjectName(u"verticalLayout_58")
        self.horizontalLayout_52 = QHBoxLayout()
        self.horizontalLayout_52.setObjectName(u"horizontalLayout_52")
        self.gridLayout_17 = QGridLayout()
        self.gridLayout_17.setObjectName(u"gridLayout_17")
        self.hs_o_22 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_22.setObjectName(u"hs_o_22")
        self.hs_o_22.setIcon(icon36)
        self.hs_o_22.setIconSize(QSize(100, 100))
        self.hs_o_22.setCheckable(True)
        self.hs_o_22.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_22, 3, 3, 1, 1)

        self.hs_o_12 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_12.setObjectName(u"hs_o_12")
        self.hs_o_12.setIcon(icon36)
        self.hs_o_12.setIconSize(QSize(100, 100))
        self.hs_o_12.setCheckable(True)
        self.hs_o_12.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_12, 1, 5, 1, 1)

        self.hs_o_14 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_14.setObjectName(u"hs_o_14")
        self.hs_o_14.setIcon(icon36)
        self.hs_o_14.setIconSize(QSize(100, 100))
        self.hs_o_14.setCheckable(True)
        self.hs_o_14.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_14, 2, 1, 1, 1)

        self.hs_o_23 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_23.setObjectName(u"hs_o_23")
        self.hs_o_23.setIcon(icon36)
        self.hs_o_23.setIconSize(QSize(100, 100))
        self.hs_o_23.setCheckable(True)
        self.hs_o_23.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_23, 3, 4, 1, 1)

        self.hs_o_5 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_5.setObjectName(u"hs_o_5")
        self.hs_o_5.setIcon(icon36)
        self.hs_o_5.setIconSize(QSize(100, 100))
        self.hs_o_5.setCheckable(True)
        self.hs_o_5.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_5, 0, 4, 1, 1)

        self.hs_o_3 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_3.setObjectName(u"hs_o_3")
        self.hs_o_3.setIcon(icon36)
        self.hs_o_3.setIconSize(QSize(100, 100))
        self.hs_o_3.setCheckable(True)
        self.hs_o_3.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_3, 0, 2, 1, 1)

        self.hs_o_1 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_1.setObjectName(u"hs_o_1")
        self.hs_o_1.setIcon(icon36)
        self.hs_o_1.setIconSize(QSize(100, 100))
        self.hs_o_1.setCheckable(True)
        self.hs_o_1.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_1, 0, 0, 1, 1)

        self.hs_o_19 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_19.setObjectName(u"hs_o_19")
        self.hs_o_19.setIcon(icon36)
        self.hs_o_19.setIconSize(QSize(100, 100))
        self.hs_o_19.setCheckable(True)
        self.hs_o_19.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_19, 3, 0, 1, 1)

        self.hs_o_15 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_15.setObjectName(u"hs_o_15")
        self.hs_o_15.setIcon(icon36)
        self.hs_o_15.setIconSize(QSize(100, 100))
        self.hs_o_15.setCheckable(True)
        self.hs_o_15.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_15, 2, 2, 1, 1)

        self.hs_o_4 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_4.setObjectName(u"hs_o_4")
        self.hs_o_4.setIcon(icon36)
        self.hs_o_4.setIconSize(QSize(100, 100))
        self.hs_o_4.setCheckable(True)
        self.hs_o_4.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_4, 0, 3, 1, 1)

        self.hs_o_7 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_7.setObjectName(u"hs_o_7")
        self.hs_o_7.setIcon(icon36)
        self.hs_o_7.setIconSize(QSize(100, 100))
        self.hs_o_7.setCheckable(True)
        self.hs_o_7.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_7, 1, 0, 1, 1)

        self.hs_o_13 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_13.setObjectName(u"hs_o_13")
        self.hs_o_13.setIcon(icon36)
        self.hs_o_13.setIconSize(QSize(100, 100))
        self.hs_o_13.setCheckable(True)
        self.hs_o_13.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_13, 2, 0, 1, 1)

        self.hs_o_6 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_6.setObjectName(u"hs_o_6")
        self.hs_o_6.setIcon(icon36)
        self.hs_o_6.setIconSize(QSize(100, 100))
        self.hs_o_6.setCheckable(True)
        self.hs_o_6.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_6, 0, 5, 1, 1)

        self.hs_o_8 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_8.setObjectName(u"hs_o_8")
        self.hs_o_8.setIcon(icon36)
        self.hs_o_8.setIconSize(QSize(100, 100))
        self.hs_o_8.setCheckable(True)
        self.hs_o_8.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_8, 1, 1, 1, 1)

        self.hs_o_10 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_10.setObjectName(u"hs_o_10")
        self.hs_o_10.setIcon(icon36)
        self.hs_o_10.setIconSize(QSize(100, 100))
        self.hs_o_10.setCheckable(True)
        self.hs_o_10.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_10, 1, 3, 1, 1)

        self.hs_o_18 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_18.setObjectName(u"hs_o_18")
        self.hs_o_18.setIcon(icon36)
        self.hs_o_18.setIconSize(QSize(100, 100))
        self.hs_o_18.setCheckable(True)
        self.hs_o_18.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_18, 2, 5, 1, 1)

        self.hs_o_11 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_11.setObjectName(u"hs_o_11")
        self.hs_o_11.setIcon(icon36)
        self.hs_o_11.setIconSize(QSize(100, 100))
        self.hs_o_11.setCheckable(True)
        self.hs_o_11.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_11, 1, 4, 1, 1)

        self.hs_o_9 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_9.setObjectName(u"hs_o_9")
        self.hs_o_9.setIcon(icon36)
        self.hs_o_9.setIconSize(QSize(100, 100))
        self.hs_o_9.setCheckable(True)
        self.hs_o_9.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_9, 1, 2, 1, 1)

        self.hs_o_24 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_24.setObjectName(u"hs_o_24")
        self.hs_o_24.setIcon(icon36)
        self.hs_o_24.setIconSize(QSize(100, 100))
        self.hs_o_24.setCheckable(True)
        self.hs_o_24.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_24, 3, 5, 1, 1)

        self.hs_o_21 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_21.setObjectName(u"hs_o_21")
        self.hs_o_21.setIcon(icon36)
        self.hs_o_21.setIconSize(QSize(100, 100))
        self.hs_o_21.setCheckable(True)
        self.hs_o_21.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_21, 3, 2, 1, 1)

        self.hs_o_20 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_20.setObjectName(u"hs_o_20")
        self.hs_o_20.setIcon(icon36)
        self.hs_o_20.setIconSize(QSize(100, 100))
        self.hs_o_20.setCheckable(True)
        self.hs_o_20.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_20, 3, 1, 1, 1)

        self.hs_o_17 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_17.setObjectName(u"hs_o_17")
        self.hs_o_17.setIcon(icon36)
        self.hs_o_17.setIconSize(QSize(100, 100))
        self.hs_o_17.setCheckable(True)
        self.hs_o_17.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_17, 2, 4, 1, 1)

        self.hs_o_16 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_16.setObjectName(u"hs_o_16")
        self.hs_o_16.setIcon(icon36)
        self.hs_o_16.setIconSize(QSize(100, 100))
        self.hs_o_16.setCheckable(True)
        self.hs_o_16.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_16, 2, 3, 1, 1)

        self.hs_o_2 = QRadioButton(self.scrollAreaWidgetContents_4)
        self.hs_o_2.setObjectName(u"hs_o_2")
        self.hs_o_2.setIcon(icon36)
        self.hs_o_2.setIconSize(QSize(100, 100))
        self.hs_o_2.setCheckable(True)
        self.hs_o_2.setChecked(False)

        self.gridLayout_17.addWidget(self.hs_o_2, 0, 1, 1, 1)


        self.horizontalLayout_52.addLayout(self.gridLayout_17)

        self.horizontalSpacer_39 = QSpacerItem(18, 38, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_52.addItem(self.horizontalSpacer_39)


        self.verticalLayout_58.addLayout(self.horizontalLayout_52)

        self.verticalSpacer_7 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_58.addItem(self.verticalSpacer_7)

        self.scrollArea_4.setWidget(self.scrollAreaWidgetContents_4)

        self.verticalLayout_57.addWidget(self.scrollArea_4)

        self.tabWidget_2.addTab(self.tab_18, "")
        self.tab_4 = QWidget()
        self.tab_4.setObjectName(u"tab_4")
        self.verticalLayout_59 = QVBoxLayout(self.tab_4)
        self.verticalLayout_59.setObjectName(u"verticalLayout_59")
        self.scrollArea_5 = QScrollArea(self.tab_4)
        self.scrollArea_5.setObjectName(u"scrollArea_5")
        self.scrollArea_5.setWidgetResizable(True)
        self.scrollAreaWidgetContents_5 = QWidget()
        self.scrollAreaWidgetContents_5.setObjectName(u"scrollAreaWidgetContents_5")
        self.scrollAreaWidgetContents_5.setGeometry(QRect(0, 0, 964, 526))
        self.verticalLayout_60 = QVBoxLayout(self.scrollAreaWidgetContents_5)
        self.verticalLayout_60.setObjectName(u"verticalLayout_60")
        self.horizontalLayout_53 = QHBoxLayout()
        self.horizontalLayout_53.setObjectName(u"horizontalLayout_53")
        self.gridLayout_20 = QGridLayout()
        self.gridLayout_20.setObjectName(u"gridLayout_20")
        self.hs_f_8 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_8.setObjectName(u"hs_f_8")
        icon37 = QIcon()
        icon37.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_08_hamextfingerul.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_8.setIcon(icon37)
        self.hs_f_8.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_8, 1, 1, 1, 1)

        self.hs_f_1 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_1.setObjectName(u"hs_f_1")
        icon38 = QIcon()
        icon38.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_01_hamextfingeru.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_1.setIcon(icon38)
        self.hs_f_1.setIconSize(QSize(100, 100))
        self.hs_f_1.setCheckable(True)
        self.hs_f_1.setChecked(False)

        self.gridLayout_20.addWidget(self.hs_f_1, 0, 0, 1, 1)

        self.hs_f_9 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_9.setObjectName(u"hs_f_9")
        icon39 = QIcon()
        icon39.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_09_hamextfingerol.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_9.setIcon(icon39)
        self.hs_f_9.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_9, 1, 2, 1, 1)

        self.hs_f_5 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_5.setObjectName(u"hs_f_5")
        icon40 = QIcon()
        icon40.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_05_hamextfingerd.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_5.setIcon(icon40)
        self.hs_f_5.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_5, 0, 4, 1, 1)

        self.hs_f_13 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_13.setObjectName(u"hs_f_13")
        icon41 = QIcon()
        icon41.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_13_hamextfingeri.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_13.setIcon(icon41)
        self.hs_f_13.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_13, 2, 0, 1, 1)

        self.hs_f_18 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_18.setObjectName(u"hs_f_18")
        icon42 = QIcon()
        icon42.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_18_hamextfingeruo.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_18.setIcon(icon42)
        self.hs_f_18.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_18, 2, 5, 1, 1)

        self.hs_f_10 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_10.setObjectName(u"hs_f_10")
        icon43 = QIcon()
        icon43.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_10_hamextfingero.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_10.setIcon(icon43)
        self.hs_f_10.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_10, 1, 3, 1, 1)

        self.hs_f_4 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_4.setObjectName(u"hs_f_4")
        icon44 = QIcon()
        icon44.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_04_hamextfingerdr.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_4.setIcon(icon44)
        self.hs_f_4.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_4, 0, 3, 1, 1)

        self.hs_f_7 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_7.setObjectName(u"hs_f_7")
        icon45 = QIcon()
        icon45.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_07_hamextfingerl.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_7.setIcon(icon45)
        self.hs_f_7.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_7, 1, 0, 1, 1)

        self.hs_f_3 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_3.setObjectName(u"hs_f_3")
        icon46 = QIcon()
        icon46.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_03_hamextfingerr.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_3.setIcon(icon46)
        self.hs_f_3.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_3, 0, 2, 1, 1)

        self.hs_f_6 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_6.setObjectName(u"hs_f_6")
        icon47 = QIcon()
        icon47.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_06_hamextfingerdl.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_6.setIcon(icon47)
        self.hs_f_6.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_6, 0, 5, 1, 1)

        self.hs_f_11 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_11.setObjectName(u"hs_f_11")
        icon48 = QIcon()
        icon48.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_11_hamextfingeror.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_11.setIcon(icon48)
        self.hs_f_11.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_11, 1, 4, 1, 1)

        self.hs_f_17 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_17.setObjectName(u"hs_f_17")
        icon49 = QIcon()
        icon49.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_17_hamextfingerdo.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_17.setIcon(icon49)
        self.hs_f_17.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_17, 2, 4, 1, 1)

        self.hs_f_12 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_12.setObjectName(u"hs_f_12")
        icon50 = QIcon()
        icon50.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_12_hamextfingeril .png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_12.setIcon(icon50)
        self.hs_f_12.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_12, 1, 5, 1, 1)

        self.hs_f_16 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_16.setObjectName(u"hs_f_16")
        icon51 = QIcon()
        icon51.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_16_hamextfingerdi.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_16.setIcon(icon51)
        self.hs_f_16.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_16, 2, 3, 1, 1)

        self.hs_f_2 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_2.setObjectName(u"hs_f_2")
        icon52 = QIcon()
        icon52.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_02_hamextfingerur.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_2.setIcon(icon52)
        self.hs_f_2.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_2, 0, 1, 1, 1)

        self.hs_f_15 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_15.setObjectName(u"hs_f_15")
        icon53 = QIcon()
        icon53.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_15_hamextfingeri.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_15.setIcon(icon53)
        self.hs_f_15.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_15, 2, 2, 1, 1)

        self.hs_f_14 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_14.setObjectName(u"hs_f_14")
        icon54 = QIcon()
        icon54.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_14_hamextfingeri.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_14.setIcon(icon54)
        self.hs_f_14.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_14, 2, 1, 1, 1)

        self.hs_f_19 = QRadioButton(self.scrollAreaWidgetContents_5)
        self.hs_f_19.setObjectName(u"hs_f_19")
        icon55 = QIcon()
        icon55.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/EFD/EFD_19_None.png", QSize(), QIcon.Normal, QIcon.Off)
        self.hs_f_19.setIcon(icon55)
        self.hs_f_19.setIconSize(QSize(100, 100))

        self.gridLayout_20.addWidget(self.hs_f_19, 3, 0, 1, 1)


        self.horizontalLayout_53.addLayout(self.gridLayout_20)

        self.horizontalSpacer_40 = QSpacerItem(21, 68, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_53.addItem(self.horizontalSpacer_40)


        self.verticalLayout_60.addLayout(self.horizontalLayout_53)

        self.verticalSpacer_17 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_60.addItem(self.verticalSpacer_17)

        self.scrollArea_5.setWidget(self.scrollAreaWidgetContents_5)

        self.verticalLayout_59.addWidget(self.scrollArea_5)

        self.tabWidget_2.addTab(self.tab_4, "")

        self.verticalLayout_52.addWidget(self.tabWidget_2)

        self.tabWidget.addTab(self.widget, "")
        self.tab_21 = QWidget()
        self.tab_21.setObjectName(u"tab_21")
        self.verticalLayout_61 = QVBoxLayout(self.tab_21)
        self.verticalLayout_61.setObjectName(u"verticalLayout_61")
        self.scrollArea_6 = QScrollArea(self.tab_21)
        self.scrollArea_6.setObjectName(u"scrollArea_6")
        self.scrollArea_6.setWidgetResizable(True)
        self.scrollAreaWidgetContents_6 = QWidget()
        self.scrollAreaWidgetContents_6.setObjectName(u"scrollAreaWidgetContents_6")
        self.scrollAreaWidgetContents_6.setGeometry(QRect(0, 0, 964, 274))
        self.verticalLayout_63 = QVBoxLayout(self.scrollAreaWidgetContents_6)
        self.verticalLayout_63.setObjectName(u"verticalLayout_63")
        self.horizontalLayout_54 = QHBoxLayout()
        self.horizontalLayout_54.setObjectName(u"horizontalLayout_54")
        self.gridLayout_23 = QGridLayout()
        self.gridLayout_23.setObjectName(u"gridLayout_23")
        self.po_1 = QRadioButton(self.scrollAreaWidgetContents_6)
        self.po_1.setObjectName(u"po_1")
        icon56 = QIcon()
        icon56.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/palm_orientation/1_hampalmu.png", QSize(), QIcon.Normal, QIcon.Off)
        self.po_1.setIcon(icon56)
        self.po_1.setIconSize(QSize(100, 100))
        self.po_1.setCheckable(True)
        self.po_1.setChecked(False)

        self.gridLayout_23.addWidget(self.po_1, 0, 0, 1, 1)

        self.po_2 = QRadioButton(self.scrollAreaWidgetContents_6)
        self.po_2.setObjectName(u"po_2")
        icon57 = QIcon()
        icon57.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/palm_orientation/2_hampalmur.png", QSize(), QIcon.Normal, QIcon.Off)
        self.po_2.setIcon(icon57)
        self.po_2.setIconSize(QSize(100, 100))

        self.gridLayout_23.addWidget(self.po_2, 0, 1, 1, 1)

        self.po_3 = QRadioButton(self.scrollAreaWidgetContents_6)
        self.po_3.setObjectName(u"po_3")
        icon58 = QIcon()
        icon58.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/palm_orientation/3_hampalmr.png", QSize(), QIcon.Normal, QIcon.Off)
        self.po_3.setIcon(icon58)
        self.po_3.setIconSize(QSize(100, 100))

        self.gridLayout_23.addWidget(self.po_3, 0, 2, 1, 1)

        self.po_4 = QRadioButton(self.scrollAreaWidgetContents_6)
        self.po_4.setObjectName(u"po_4")
        icon59 = QIcon()
        icon59.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/palm_orientation/4_hampalmdr.png", QSize(), QIcon.Normal, QIcon.Off)
        self.po_4.setIcon(icon59)
        self.po_4.setIconSize(QSize(100, 100))

        self.gridLayout_23.addWidget(self.po_4, 0, 3, 1, 1)

        self.po_5 = QRadioButton(self.scrollAreaWidgetContents_6)
        self.po_5.setObjectName(u"po_5")
        icon60 = QIcon()
        icon60.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/palm_orientation/5_hampalmd.png", QSize(), QIcon.Normal, QIcon.Off)
        self.po_5.setIcon(icon60)
        self.po_5.setIconSize(QSize(100, 100))

        self.gridLayout_23.addWidget(self.po_5, 0, 4, 1, 1)

        self.po_6 = QRadioButton(self.scrollAreaWidgetContents_6)
        self.po_6.setObjectName(u"po_6")
        icon61 = QIcon()
        icon61.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/palm_orientation/6_hampalmdl.png", QSize(), QIcon.Normal, QIcon.Off)
        self.po_6.setIcon(icon61)
        self.po_6.setIconSize(QSize(100, 100))

        self.gridLayout_23.addWidget(self.po_6, 0, 5, 1, 1)

        self.po_7 = QRadioButton(self.scrollAreaWidgetContents_6)
        self.po_7.setObjectName(u"po_7")
        icon62 = QIcon()
        icon62.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/palm_orientation/7_hampalml.png", QSize(), QIcon.Normal, QIcon.Off)
        self.po_7.setIcon(icon62)
        self.po_7.setIconSize(QSize(100, 100))

        self.gridLayout_23.addWidget(self.po_7, 1, 0, 1, 1)

        self.po_8 = QRadioButton(self.scrollAreaWidgetContents_6)
        self.po_8.setObjectName(u"po_8")
        icon63 = QIcon()
        icon63.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/palm_orientation/8_hampalmul.png", QSize(), QIcon.Normal, QIcon.Off)
        self.po_8.setIcon(icon63)
        self.po_8.setIconSize(QSize(100, 100))

        self.gridLayout_23.addWidget(self.po_8, 1, 1, 1, 1)


        self.horizontalLayout_54.addLayout(self.gridLayout_23)

        self.horizontalSpacer_41 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_54.addItem(self.horizontalSpacer_41)


        self.verticalLayout_63.addLayout(self.horizontalLayout_54)

        self.verticalSpacer_8 = QSpacerItem(20, 243, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_63.addItem(self.verticalSpacer_8)

        self.scrollArea_6.setWidget(self.scrollAreaWidgetContents_6)

        self.verticalLayout_61.addWidget(self.scrollArea_6)

        self.tabWidget.addTab(self.tab_21, "")
        self.tab1 = QWidget()
        self.tab1.setObjectName(u"tab1")
        self.verticalLayout_64 = QVBoxLayout(self.tab1)
        self.verticalLayout_64.setObjectName(u"verticalLayout_64")
        self.tabWidget_3 = QTabWidget(self.tab1)
        self.tabWidget_3.setObjectName(u"tabWidget_3")
        self.tab_7 = QWidget()
        self.tab_7.setObjectName(u"tab_7")
        self.verticalLayout_65 = QVBoxLayout(self.tab_7)
        self.verticalLayout_65.setObjectName(u"verticalLayout_65")
        self.tabWidget_4 = QTabWidget(self.tab_7)
        self.tabWidget_4.setObjectName(u"tabWidget_4")
        self.tab_9 = QWidget()
        self.tab_9.setObjectName(u"tab_9")
        self.verticalLayout_66 = QVBoxLayout(self.tab_9)
        self.verticalLayout_66.setObjectName(u"verticalLayout_66")
        self.scrollArea_7 = QScrollArea(self.tab_9)
        self.scrollArea_7.setObjectName(u"scrollArea_7")
        self.scrollArea_7.setWidgetResizable(True)
        self.scrollAreaWidgetContents_7 = QWidget()
        self.scrollAreaWidgetContents_7.setObjectName(u"scrollAreaWidgetContents_7")
        self.scrollAreaWidgetContents_7.setGeometry(QRect(0, 0, 964, 400))
        self.verticalLayout_67 = QVBoxLayout(self.scrollAreaWidgetContents_7)
        self.verticalLayout_67.setObjectName(u"verticalLayout_67")
        self.horizontalLayout_55 = QHBoxLayout()
        self.horizontalLayout_55.setObjectName(u"horizontalLayout_55")
        self.gridLayout_24 = QGridLayout()
        self.gridLayout_24.setObjectName(u"gridLayout_24")
        self.lctn_3 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_3.setObjectName(u"lctn_3")
        icon64 = QIcon()
        icon64.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/03_hamforehead.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_3.setIcon(icon64)
        self.lctn_3.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_3, 0, 2, 1, 1)

        self.lctn_6 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_6.setObjectName(u"lctn_6")
        icon65 = QIcon()
        icon65.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/05_hameyes_lowereyelids.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_6.setIcon(icon65)
        self.lctn_6.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_6, 0, 5, 1, 1)

        self.lctn_12 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_12.setObjectName(u"lctn_12")
        icon66 = QIcon()
        icon66.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/10_hamcheek.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_12.setIcon(icon66)
        self.lctn_12.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_12, 1, 5, 1, 1)

        self.lctn_5 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_5.setObjectName(u"lctn_5")
        icon67 = QIcon()
        icon67.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/05_hameyes.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_5.setIcon(icon67)
        self.lctn_5.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_5, 0, 4, 1, 1)

        self.lctn_7 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_7.setObjectName(u"lctn_7")
        icon68 = QIcon()
        icon68.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/05_hameyes_uppereyelids.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_7.setIcon(icon68)
        self.lctn_7.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_7, 1, 0, 1, 1)

        self.lctn_1 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_1.setObjectName(u"lctn_1")
        icon69 = QIcon()
        icon69.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/01_hamhead.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_1.setIcon(icon69)
        self.lctn_1.setIconSize(QSize(100, 100))
        self.lctn_1.setCheckable(True)
        self.lctn_1.setChecked(False)

        self.gridLayout_24.addWidget(self.lctn_1, 0, 0, 1, 1)

        self.lctn_2 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_2.setObjectName(u"lctn_2")
        icon70 = QIcon()
        icon70.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/02_hamheadtop.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_2.setIcon(icon70)
        self.lctn_2.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_2, 0, 1, 1, 1)

        self.lctn_8 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_8.setObjectName(u"lctn_8")
        icon71 = QIcon()
        icon71.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/06_hamnose .png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_8.setIcon(icon71)
        self.lctn_8.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_8, 1, 1, 1, 1)

        self.lctn_11 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_11.setObjectName(u"lctn_11")
        icon72 = QIcon()
        icon72.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/09_hamearblode.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_11.setIcon(icon72)
        self.lctn_11.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_11, 1, 4, 1, 1)

        self.lctn_4 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_4.setObjectName(u"lctn_4")
        icon73 = QIcon()
        icon73.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/04_hameyebrows.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_4.setIcon(icon73)
        self.lctn_4.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_4, 0, 3, 1, 1)

        self.lctn_9 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_9.setObjectName(u"lctn_9")
        icon74 = QIcon()
        icon74.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/07_hamnostrils.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_9.setIcon(icon74)
        self.lctn_9.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_9, 1, 2, 1, 1)

        self.lctn_10 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_10.setObjectName(u"lctn_10")
        icon75 = QIcon()
        icon75.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/08_hamear.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_10.setIcon(icon75)
        self.lctn_10.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_10, 1, 3, 1, 1)

        self.lctn_13 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_13.setObjectName(u"lctn_13")
        icon76 = QIcon()
        icon76.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/11_hamlips.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_13.setIcon(icon76)
        self.lctn_13.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_13, 2, 0, 1, 1)

        self.lctn_14 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_14.setObjectName(u"lctn_14")
        icon77 = QIcon()
        icon77.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/11_hamlips_lowerlips.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_14.setIcon(icon77)
        self.lctn_14.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_14, 2, 1, 1, 1)

        self.lctn_15 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_15.setObjectName(u"lctn_15")
        icon78 = QIcon()
        icon78.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/11_hamlips_upperlips.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_15.setIcon(icon78)
        self.lctn_15.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_15, 2, 2, 1, 1)

        self.lctn_16 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_16.setObjectName(u"lctn_16")
        icon79 = QIcon()
        icon79.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/12_hamtongue.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_16.setIcon(icon79)
        self.lctn_16.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_16, 2, 3, 1, 1)

        self.lctn_17 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_17.setObjectName(u"lctn_17")
        icon80 = QIcon()
        icon80.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/12_hamtongue_lower surfaceofthetongue.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_17.setIcon(icon80)
        self.lctn_17.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_17, 2, 4, 1, 1)

        self.lctn_18 = QRadioButton(self.scrollAreaWidgetContents_7)
        self.lctn_18.setObjectName(u"lctn_18")
        icon81 = QIcon()
        icon81.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/12_hamtongue_uppersufaceoftongue.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_18.setIcon(icon81)
        self.lctn_18.setIconSize(QSize(100, 100))

        self.gridLayout_24.addWidget(self.lctn_18, 2, 5, 1, 1)


        self.horizontalLayout_55.addLayout(self.gridLayout_24)

        self.horizontalSpacer_42 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_55.addItem(self.horizontalSpacer_42)


        self.verticalLayout_67.addLayout(self.horizontalLayout_55)

        self.verticalSpacer_9 = QSpacerItem(20, 24, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_67.addItem(self.verticalSpacer_9)

        self.scrollArea_7.setWidget(self.scrollAreaWidgetContents_7)

        self.verticalLayout_66.addWidget(self.scrollArea_7)

        self.tabWidget_4.addTab(self.tab_9, "")
        self.tab_10 = QWidget()
        self.tab_10.setObjectName(u"tab_10")
        self.verticalLayout_68 = QVBoxLayout(self.tab_10)
        self.verticalLayout_68.setObjectName(u"verticalLayout_68")
        self.scrollArea_8 = QScrollArea(self.tab_10)
        self.scrollArea_8.setObjectName(u"scrollArea_8")
        self.scrollArea_8.setWidgetResizable(True)
        self.scrollAreaWidgetContents_8 = QWidget()
        self.scrollAreaWidgetContents_8.setObjectName(u"scrollAreaWidgetContents_8")
        self.scrollAreaWidgetContents_8.setGeometry(QRect(0, 0, 964, 400))
        self.verticalLayout_69 = QVBoxLayout(self.scrollAreaWidgetContents_8)
        self.verticalLayout_69.setObjectName(u"verticalLayout_69")
        self.horizontalLayout_56 = QHBoxLayout()
        self.horizontalLayout_56.setObjectName(u"horizontalLayout_56")
        self.gridLayout_26 = QGridLayout()
        self.gridLayout_26.setObjectName(u"gridLayout_26")
        self.lctn_21 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_21.setObjectName(u"lctn_21")
        icon82 = QIcon()
        icon82.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/13_hamteeth_upper teeth row.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_21.setIcon(icon82)
        self.lctn_21.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_21, 0, 2, 1, 1)

        self.lctn_24 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_24.setObjectName(u"lctn_24")
        icon83 = QIcon()
        icon83.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/16_hamneck.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_24.setIcon(icon83)
        self.lctn_24.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_24, 0, 5, 1, 1)

        self.lctn_30 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_30.setObjectName(u"lctn_30")
        icon84 = QIcon()
        icon84.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/23_hamupperarm.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_30.setIcon(icon84)
        self.lctn_30.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_30, 1, 5, 1, 1)

        self.lctn_23 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_23.setObjectName(u"lctn_23")
        icon85 = QIcon()
        icon85.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/15_hamunderchin.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_23.setIcon(icon85)
        self.lctn_23.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_23, 0, 4, 1, 1)

        self.lctn_25 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_25.setObjectName(u"lctn_25")
        icon86 = QIcon()
        icon86.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/17_hamshouldertop.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_25.setIcon(icon86)
        self.lctn_25.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_25, 1, 0, 1, 1)

        self.lctn_19 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_19.setObjectName(u"lctn_19")
        icon87 = QIcon()
        icon87.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/13_hamteeth .png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_19.setIcon(icon87)
        self.lctn_19.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_19, 0, 0, 1, 1)

        self.lctn_20 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_20.setObjectName(u"lctn_20")
        icon88 = QIcon()
        icon88.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/13_hamteeth_lowerteethrow.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_20.setIcon(icon88)
        self.lctn_20.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_20, 0, 1, 1, 1)

        self.lctn_26 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_26.setObjectName(u"lctn_26")
        icon89 = QIcon()
        icon89.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/18_hamshoulders.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_26.setIcon(icon89)
        self.lctn_26.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_26, 1, 1, 1, 1)

        self.lctn_29 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_29.setObjectName(u"lctn_29")
        icon90 = QIcon()
        icon90.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/21_hambelowstomach.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_29.setIcon(icon90)
        self.lctn_29.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_29, 1, 4, 1, 1)

        self.lctn_22 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_22.setObjectName(u"lctn_22")
        icon91 = QIcon()
        icon91.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/14_hamchin.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_22.setIcon(icon91)
        self.lctn_22.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_22, 0, 3, 1, 1)

        self.lctn_27 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_27.setObjectName(u"lctn_27")
        icon92 = QIcon()
        icon92.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/19_hamchest .png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_27.setIcon(icon92)
        self.lctn_27.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_27, 1, 2, 1, 1)

        self.lctn_28 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_28.setObjectName(u"lctn_28")
        icon93 = QIcon()
        icon93.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/20_hamstomach.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_28.setIcon(icon93)
        self.lctn_28.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_28, 1, 3, 1, 1)

        self.lctn_31 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_31.setObjectName(u"lctn_31")
        icon94 = QIcon()
        icon94.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/24_hamelbow.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_31.setIcon(icon94)
        self.lctn_31.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_31, 2, 0, 1, 1)

        self.lctn_32 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_32.setObjectName(u"lctn_32")
        icon95 = QIcon()
        icon95.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/26_hamlowerarm .png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_32.setIcon(icon95)
        self.lctn_32.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_32, 2, 1, 1, 1)

        self.lctn_33 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_33.setObjectName(u"lctn_33")
        icon96 = QIcon()
        icon96.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/27_hamwristback.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_33.setIcon(icon96)
        self.lctn_33.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_33, 2, 2, 1, 1)

        self.lctn_34 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_34.setObjectName(u"lctn_34")
        icon97 = QIcon()
        icon97.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/29_hamthumbball.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_34.setIcon(icon97)
        self.lctn_34.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_34, 2, 3, 1, 1)

        self.lctn_35 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_35.setObjectName(u"lctn_35")
        icon98 = QIcon()
        icon98.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/39_hamfingertip.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_35.setIcon(icon98)
        self.lctn_35.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_35, 2, 4, 1, 1)

        self.lctn_36 = QRadioButton(self.scrollAreaWidgetContents_8)
        self.lctn_36.setObjectName(u"lctn_36")
        icon99 = QIcon()
        icon99.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/40_hamfingernail.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_36.setIcon(icon99)
        self.lctn_36.setIconSize(QSize(100, 100))

        self.gridLayout_26.addWidget(self.lctn_36, 2, 5, 1, 1)


        self.horizontalLayout_56.addLayout(self.gridLayout_26)

        self.horizontalSpacer_43 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_56.addItem(self.horizontalSpacer_43)


        self.verticalLayout_69.addLayout(self.horizontalLayout_56)

        self.verticalSpacer_10 = QSpacerItem(20, 24, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_69.addItem(self.verticalSpacer_10)

        self.scrollArea_8.setWidget(self.scrollAreaWidgetContents_8)

        self.verticalLayout_68.addWidget(self.scrollArea_8)

        self.tabWidget_4.addTab(self.tab_10, "")
        self.tab_11 = QWidget()
        self.tab_11.setObjectName(u"tab_11")
        self.verticalLayout_70 = QVBoxLayout(self.tab_11)
        self.verticalLayout_70.setObjectName(u"verticalLayout_70")
        self.scrollArea_9 = QScrollArea(self.tab_11)
        self.scrollArea_9.setObjectName(u"scrollArea_9")
        self.scrollArea_9.setWidgetResizable(True)
        self.scrollAreaWidgetContents_9 = QWidget()
        self.scrollAreaWidgetContents_9.setObjectName(u"scrollAreaWidgetContents_9")
        self.scrollAreaWidgetContents_9.setGeometry(QRect(0, 0, 964, 400))
        self.verticalLayout_71 = QVBoxLayout(self.scrollAreaWidgetContents_9)
        self.verticalLayout_71.setObjectName(u"verticalLayout_71")
        self.horizontalLayout_57 = QHBoxLayout()
        self.horizontalLayout_57.setObjectName(u"horizontalLayout_57")
        self.gridLayout_27 = QGridLayout()
        self.gridLayout_27.setObjectName(u"gridLayout_27")
        self.lctn_39 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_39.setObjectName(u"lctn_39")
        self.lctn_39.setEnabled(False)
        self.lctn_39.setIcon(icon36)
        self.lctn_39.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_39, 0, 2, 1, 1)

        self.lctn_42 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_42.setObjectName(u"lctn_42")
        self.lctn_42.setEnabled(False)
        self.lctn_42.setIcon(icon36)
        self.lctn_42.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_42, 0, 5, 1, 1)

        self.lctn_48 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_48.setObjectName(u"lctn_48")
        self.lctn_48.setEnabled(False)
        self.lctn_48.setIcon(icon36)
        self.lctn_48.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_48, 1, 5, 1, 1)

        self.lctn_41 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_41.setObjectName(u"lctn_41")
        self.lctn_41.setEnabled(False)
        self.lctn_41.setIcon(icon36)
        self.lctn_41.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_41, 0, 4, 1, 1)

        self.lctn_43 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_43.setObjectName(u"lctn_43")
        self.lctn_43.setEnabled(False)
        self.lctn_43.setIcon(icon36)
        self.lctn_43.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_43, 1, 0, 1, 1)

        self.lctn_37 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_37.setObjectName(u"lctn_37")
        icon100 = QIcon()
        icon100.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/42_hamfingermidjoint .png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_37.setIcon(icon100)
        self.lctn_37.setIconSize(QSize(100, 100))
        self.lctn_37.setCheckable(True)
        self.lctn_37.setChecked(False)

        self.gridLayout_27.addWidget(self.lctn_37, 0, 0, 1, 1)

        self.lctn_38 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_38.setObjectName(u"lctn_38")
        icon101 = QIcon()
        icon101.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/location/43_hamfingerbase.png", QSize(), QIcon.Normal, QIcon.Off)
        self.lctn_38.setIcon(icon101)
        self.lctn_38.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_38, 0, 1, 1, 1)

        self.lctn_44 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_44.setObjectName(u"lctn_44")
        self.lctn_44.setEnabled(False)
        self.lctn_44.setIcon(icon36)
        self.lctn_44.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_44, 1, 1, 1, 1)

        self.lctn_47 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_47.setObjectName(u"lctn_47")
        self.lctn_47.setEnabled(False)
        self.lctn_47.setIcon(icon36)
        self.lctn_47.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_47, 1, 4, 1, 1)

        self.lctn_40 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_40.setObjectName(u"lctn_40")
        self.lctn_40.setEnabled(False)
        self.lctn_40.setIcon(icon36)
        self.lctn_40.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_40, 0, 3, 1, 1)

        self.lctn_45 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_45.setObjectName(u"lctn_45")
        self.lctn_45.setEnabled(False)
        self.lctn_45.setIcon(icon36)
        self.lctn_45.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_45, 1, 2, 1, 1)

        self.lctn_46 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_46.setObjectName(u"lctn_46")
        self.lctn_46.setEnabled(False)
        self.lctn_46.setIcon(icon36)
        self.lctn_46.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_46, 1, 3, 1, 1)

        self.lctn_49 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_49.setObjectName(u"lctn_49")
        self.lctn_49.setEnabled(False)
        self.lctn_49.setIcon(icon36)
        self.lctn_49.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_49, 2, 0, 1, 1)

        self.lctn_50 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_50.setObjectName(u"lctn_50")
        self.lctn_50.setEnabled(False)
        self.lctn_50.setIcon(icon36)
        self.lctn_50.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_50, 2, 1, 1, 1)

        self.lctn_51 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_51.setObjectName(u"lctn_51")
        self.lctn_51.setEnabled(False)
        self.lctn_51.setIcon(icon36)
        self.lctn_51.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_51, 2, 2, 1, 1)

        self.lctn_52 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_52.setObjectName(u"lctn_52")
        self.lctn_52.setEnabled(False)
        self.lctn_52.setIcon(icon36)
        self.lctn_52.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_52, 2, 3, 1, 1)

        self.lctn_53 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_53.setObjectName(u"lctn_53")
        self.lctn_53.setEnabled(False)
        self.lctn_53.setIcon(icon36)
        self.lctn_53.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_53, 2, 4, 1, 1)

        self.lctn_54 = QRadioButton(self.scrollAreaWidgetContents_9)
        self.lctn_54.setObjectName(u"lctn_54")
        self.lctn_54.setEnabled(False)
        self.lctn_54.setIcon(icon36)
        self.lctn_54.setIconSize(QSize(100, 100))

        self.gridLayout_27.addWidget(self.lctn_54, 2, 5, 1, 1)


        self.horizontalLayout_57.addLayout(self.gridLayout_27)

        self.horizontalSpacer_44 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_57.addItem(self.horizontalSpacer_44)


        self.verticalLayout_71.addLayout(self.horizontalLayout_57)

        self.verticalSpacer_11 = QSpacerItem(20, 24, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_71.addItem(self.verticalSpacer_11)

        self.scrollArea_9.setWidget(self.scrollAreaWidgetContents_9)

        self.verticalLayout_70.addWidget(self.scrollArea_9)

        self.tabWidget_4.addTab(self.tab_11, "")

        self.verticalLayout_65.addWidget(self.tabWidget_4)

        self.tabWidget_3.addTab(self.tab_7, "")
        self.tab_8 = QWidget()
        self.tab_8.setObjectName(u"tab_8")
        self.verticalLayout_72 = QVBoxLayout(self.tab_8)
        self.verticalLayout_72.setObjectName(u"verticalLayout_72")
        self.scrollArea_10 = QScrollArea(self.tab_8)
        self.scrollArea_10.setObjectName(u"scrollArea_10")
        self.scrollArea_10.setWidgetResizable(True)
        self.scrollAreaWidgetContents_10 = QWidget()
        self.scrollAreaWidgetContents_10.setObjectName(u"scrollAreaWidgetContents_10")
        self.scrollAreaWidgetContents_10.setGeometry(QRect(0, 0, 964, 148))
        self.verticalLayout_73 = QVBoxLayout(self.scrollAreaWidgetContents_10)
        self.verticalLayout_73.setObjectName(u"verticalLayout_73")
        self.horizontalLayout_58 = QHBoxLayout()
        self.horizontalLayout_58.setObjectName(u"horizontalLayout_58")
        self.gridLayout_28 = QGridLayout()
        self.gridLayout_28.setObjectName(u"gridLayout_28")
        self.lct_m_3 = QRadioButton(self.scrollAreaWidgetContents_10)
        self.lct_m_3.setObjectName(u"lct_m_3")
        self.lct_m_3.setIcon(icon36)
        self.lct_m_3.setIconSize(QSize(100, 100))

        self.gridLayout_28.addWidget(self.lct_m_3, 0, 2, 1, 1)

        self.lct_m_1 = QRadioButton(self.scrollAreaWidgetContents_10)
        self.lct_m_1.setObjectName(u"lct_m_1")
        self.lct_m_1.setIcon(icon36)
        self.lct_m_1.setIconSize(QSize(100, 100))
        self.lct_m_1.setCheckable(True)
        self.lct_m_1.setChecked(False)

        self.gridLayout_28.addWidget(self.lct_m_1, 0, 0, 1, 1)

        self.lct_m_4 = QRadioButton(self.scrollAreaWidgetContents_10)
        self.lct_m_4.setObjectName(u"lct_m_4")
        self.lct_m_4.setIcon(icon36)
        self.lct_m_4.setIconSize(QSize(100, 100))

        self.gridLayout_28.addWidget(self.lct_m_4, 0, 3, 1, 1)

        self.lct_m_2 = QRadioButton(self.scrollAreaWidgetContents_10)
        self.lct_m_2.setObjectName(u"lct_m_2")
        self.lct_m_2.setIcon(icon36)
        self.lct_m_2.setIconSize(QSize(100, 100))

        self.gridLayout_28.addWidget(self.lct_m_2, 0, 1, 1, 1)

        self.lct_m_5 = QRadioButton(self.scrollAreaWidgetContents_10)
        self.lct_m_5.setObjectName(u"lct_m_5")
        self.lct_m_5.setIcon(icon36)
        self.lct_m_5.setIconSize(QSize(100, 100))

        self.gridLayout_28.addWidget(self.lct_m_5, 0, 4, 1, 1)

        self.lct_m_6 = QRadioButton(self.scrollAreaWidgetContents_10)
        self.lct_m_6.setObjectName(u"lct_m_6")
        self.lct_m_6.setIcon(icon36)
        self.lct_m_6.setIconSize(QSize(100, 100))

        self.gridLayout_28.addWidget(self.lct_m_6, 0, 5, 1, 1)


        self.horizontalLayout_58.addLayout(self.gridLayout_28)

        self.horizontalSpacer_45 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_58.addItem(self.horizontalSpacer_45)


        self.verticalLayout_73.addLayout(self.horizontalLayout_58)

        self.verticalSpacer_12 = QSpacerItem(20, 306, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_73.addItem(self.verticalSpacer_12)

        self.scrollArea_10.setWidget(self.scrollAreaWidgetContents_10)

        self.verticalLayout_72.addWidget(self.scrollArea_10)

        self.tabWidget_3.addTab(self.tab_8, "")

        self.verticalLayout_64.addWidget(self.tabWidget_3)

        self.tabWidget.addTab(self.tab1, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.verticalLayout_74 = QVBoxLayout(self.tab_3)
        self.verticalLayout_74.setObjectName(u"verticalLayout_74")
        self.tabWidget_5 = QTabWidget(self.tab_3)
        self.tabWidget_5.setObjectName(u"tabWidget_5")
        self.tab_19 = QWidget()
        self.tab_19.setObjectName(u"tab_19")
        self.verticalLayout_75 = QVBoxLayout(self.tab_19)
        self.verticalLayout_75.setObjectName(u"verticalLayout_75")
        self.scrollArea_11 = QScrollArea(self.tab_19)
        self.scrollArea_11.setObjectName(u"scrollArea_11")
        self.scrollArea_11.setWidgetResizable(True)
        self.scrollAreaWidgetContents_11 = QWidget()
        self.scrollAreaWidgetContents_11.setObjectName(u"scrollAreaWidgetContents_11")
        self.scrollAreaWidgetContents_11.setGeometry(QRect(0, 0, 964, 274))
        self.verticalLayout_76 = QVBoxLayout(self.scrollAreaWidgetContents_11)
        self.verticalLayout_76.setObjectName(u"verticalLayout_76")
        self.horizontalLayout_59 = QHBoxLayout()
        self.horizontalLayout_59.setObjectName(u"horizontalLayout_59")
        self.gridLayout_29 = QGridLayout()
        self.gridLayout_29.setObjectName(u"gridLayout_29")
        self.rb_mv_type_6 = QRadioButton(self.scrollAreaWidgetContents_11)
        self.rb_mv_type_6.setObjectName(u"rb_mv_type_6")
        icon102 = QIcon()
        icon102.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_types/6_Fingerplay.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mv_type_6.setIcon(icon102)
        self.rb_mv_type_6.setIconSize(QSize(100, 100))

        self.gridLayout_29.addWidget(self.rb_mv_type_6, 0, 5, 1, 1)

        self.rb_mv_type_2 = QRadioButton(self.scrollAreaWidgetContents_11)
        self.rb_mv_type_2.setObjectName(u"rb_mv_type_2")
        icon103 = QIcon()
        icon103.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_types/2_curved.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mv_type_2.setIcon(icon103)
        self.rb_mv_type_2.setIconSize(QSize(100, 100))

        self.gridLayout_29.addWidget(self.rb_mv_type_2, 0, 1, 1, 1)

        self.rb_mv_type_3 = QRadioButton(self.scrollAreaWidgetContents_11)
        self.rb_mv_type_3.setObjectName(u"rb_mv_type_3")
        icon104 = QIcon()
        icon104.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_types/3_wavy_zigzag.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mv_type_3.setIcon(icon104)
        self.rb_mv_type_3.setIconSize(QSize(100, 100))

        self.gridLayout_29.addWidget(self.rb_mv_type_3, 0, 2, 1, 1)

        self.rb_mv_type_4 = QRadioButton(self.scrollAreaWidgetContents_11)
        self.rb_mv_type_4.setObjectName(u"rb_mv_type_4")
        icon105 = QIcon()
        icon105.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_types/4_circular.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mv_type_4.setIcon(icon105)
        self.rb_mv_type_4.setIconSize(QSize(100, 100))

        self.gridLayout_29.addWidget(self.rb_mv_type_4, 0, 3, 1, 1)

        self.rb_mv_type_1 = QRadioButton(self.scrollAreaWidgetContents_11)
        self.rb_mv_type_1.setObjectName(u"rb_mv_type_1")
        icon106 = QIcon()
        icon106.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_types/1_straight.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mv_type_1.setIcon(icon106)
        self.rb_mv_type_1.setIconSize(QSize(100, 100))

        self.gridLayout_29.addWidget(self.rb_mv_type_1, 0, 0, 1, 1)

        self.rb_mv_type_5 = QRadioButton(self.scrollAreaWidgetContents_11)
        self.rb_mv_type_5.setObjectName(u"rb_mv_type_5")
        icon107 = QIcon()
        icon107.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_types/5__replace.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mv_type_5.setIcon(icon107)
        self.rb_mv_type_5.setIconSize(QSize(100, 100))

        self.gridLayout_29.addWidget(self.rb_mv_type_5, 0, 4, 1, 1)

        self.rb_mv_type_7 = QRadioButton(self.scrollAreaWidgetContents_11)
        self.rb_mv_type_7.setObjectName(u"rb_mv_type_7")
        icon108 = QIcon()
        icon108.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_types/7_wrist.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mv_type_7.setIcon(icon108)
        self.rb_mv_type_7.setIconSize(QSize(100, 100))

        self.gridLayout_29.addWidget(self.rb_mv_type_7, 1, 0, 1, 1)

        self.rb_mv_type_8 = QRadioButton(self.scrollAreaWidgetContents_11)
        self.rb_mv_type_8.setObjectName(u"rb_mv_type_8")
        icon109 = QIcon()
        icon109.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_types/8_head.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mv_type_8.setIcon(icon109)
        self.rb_mv_type_8.setIconSize(QSize(100, 100))

        self.gridLayout_29.addWidget(self.rb_mv_type_8, 1, 1, 1, 1)

        self.rb_mv_type_9 = QRadioButton(self.scrollAreaWidgetContents_11)
        self.rb_mv_type_9.setObjectName(u"rb_mv_type_9")
        icon110 = QIcon()
        icon110.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_types/9_none.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mv_type_9.setIcon(icon110)
        self.rb_mv_type_9.setIconSize(QSize(100, 100))

        self.gridLayout_29.addWidget(self.rb_mv_type_9, 1, 2, 1, 1)


        self.horizontalLayout_59.addLayout(self.gridLayout_29)

        self.horizontalSpacer_46 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_59.addItem(self.horizontalSpacer_46)


        self.verticalLayout_76.addLayout(self.horizontalLayout_59)

        self.verticalSpacer_13 = QSpacerItem(20, 197, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_76.addItem(self.verticalSpacer_13)

        self.scrollArea_11.setWidget(self.scrollAreaWidgetContents_11)

        self.verticalLayout_75.addWidget(self.scrollArea_11)

        self.tabWidget_5.addTab(self.tab_19, "")
        self.tab_12 = QWidget()
        self.tab_12.setObjectName(u"tab_12")
        self.verticalLayout_77 = QVBoxLayout(self.tab_12)
        self.verticalLayout_77.setObjectName(u"verticalLayout_77")
        self.scrollArea_12 = QScrollArea(self.tab_12)
        self.scrollArea_12.setObjectName(u"scrollArea_12")
        self.scrollArea_12.setWidgetResizable(True)
        self.scrollAreaWidgetContents_12 = QWidget()
        self.scrollAreaWidgetContents_12.setObjectName(u"scrollAreaWidgetContents_12")
        self.scrollAreaWidgetContents_12.setGeometry(QRect(0, 0, 964, 400))
        self.verticalLayout_78 = QVBoxLayout(self.scrollAreaWidgetContents_12)
        self.verticalLayout_78.setObjectName(u"verticalLayout_78")
        self.horizontalLayout_60 = QHBoxLayout()
        self.horizontalLayout_60.setObjectName(u"horizontalLayout_60")
        self.gridLayout_30 = QGridLayout()
        self.gridLayout_30.setObjectName(u"gridLayout_30")
        self.rb_move_3 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_3.setObjectName(u"rb_move_3")
        self.rb_move_3.setIcon(icon36)
        self.rb_move_3.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_3, 0, 2, 1, 1)

        self.rb_move_6 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_6.setObjectName(u"rb_move_6")
        self.rb_move_6.setIcon(icon36)
        self.rb_move_6.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_6, 0, 5, 1, 1)

        self.rb_move_12 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_12.setObjectName(u"rb_move_12")
        self.rb_move_12.setIcon(icon36)
        self.rb_move_12.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_12, 1, 5, 1, 1)

        self.rb_move_5 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_5.setObjectName(u"rb_move_5")
        self.rb_move_5.setIcon(icon36)
        self.rb_move_5.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_5, 0, 4, 1, 1)

        self.rb_move_7 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_7.setObjectName(u"rb_move_7")
        self.rb_move_7.setIcon(icon36)
        self.rb_move_7.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_7, 1, 0, 1, 1)

        self.rb_move_1 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_1.setObjectName(u"rb_move_1")
        self.rb_move_1.setIcon(icon36)
        self.rb_move_1.setIconSize(QSize(100, 100))
        self.rb_move_1.setChecked(True)

        self.gridLayout_30.addWidget(self.rb_move_1, 0, 0, 1, 1)

        self.rb_move_2 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_2.setObjectName(u"rb_move_2")
        self.rb_move_2.setIcon(icon36)
        self.rb_move_2.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_2, 0, 1, 1, 1)

        self.rb_move_8 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_8.setObjectName(u"rb_move_8")
        self.rb_move_8.setIcon(icon36)
        self.rb_move_8.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_8, 1, 1, 1, 1)

        self.rb_move_11 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_11.setObjectName(u"rb_move_11")
        self.rb_move_11.setIcon(icon36)
        self.rb_move_11.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_11, 1, 4, 1, 1)

        self.rb_move_4 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_4.setObjectName(u"rb_move_4")
        self.rb_move_4.setIcon(icon36)
        self.rb_move_4.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_4, 0, 3, 1, 1)

        self.rb_move_9 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_9.setObjectName(u"rb_move_9")
        self.rb_move_9.setIcon(icon36)
        self.rb_move_9.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_9, 1, 2, 1, 1)

        self.rb_move_10 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_10.setObjectName(u"rb_move_10")
        self.rb_move_10.setIcon(icon36)
        self.rb_move_10.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_10, 1, 3, 1, 1)

        self.rb_move_13 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_13.setObjectName(u"rb_move_13")
        self.rb_move_13.setIcon(icon36)
        self.rb_move_13.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_13, 2, 0, 1, 1)

        self.rb_move_14 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_14.setObjectName(u"rb_move_14")
        self.rb_move_14.setIcon(icon36)
        self.rb_move_14.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_14, 2, 1, 1, 1)

        self.rb_move_15 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_15.setObjectName(u"rb_move_15")
        self.rb_move_15.setIcon(icon36)
        self.rb_move_15.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_15, 2, 2, 1, 1)

        self.rb_move_16 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_16.setObjectName(u"rb_move_16")
        self.rb_move_16.setIcon(icon36)
        self.rb_move_16.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_16, 2, 3, 1, 1)

        self.rb_move_17 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_17.setObjectName(u"rb_move_17")
        self.rb_move_17.setIcon(icon36)
        self.rb_move_17.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_17, 2, 4, 1, 1)

        self.rb_move_18 = QRadioButton(self.scrollAreaWidgetContents_12)
        self.rb_move_18.setObjectName(u"rb_move_18")
        self.rb_move_18.setIcon(icon36)
        self.rb_move_18.setIconSize(QSize(100, 100))

        self.gridLayout_30.addWidget(self.rb_move_18, 2, 5, 1, 1)


        self.horizontalLayout_60.addLayout(self.gridLayout_30)

        self.horizontalSpacer_47 = QSpacerItem(21, 78, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_60.addItem(self.horizontalSpacer_47)


        self.verticalLayout_78.addLayout(self.horizontalLayout_60)

        self.verticalSpacer_14 = QSpacerItem(20, 86, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_78.addItem(self.verticalSpacer_14)

        self.scrollArea_12.setWidget(self.scrollAreaWidgetContents_12)

        self.verticalLayout_77.addWidget(self.scrollArea_12)

        self.tabWidget_5.addTab(self.tab_12, "")
        self.tab_16 = QWidget()
        self.tab_16.setObjectName(u"tab_16")
        self.verticalLayout_79 = QVBoxLayout(self.tab_16)
        self.verticalLayout_79.setObjectName(u"verticalLayout_79")
        self.scrollArea_13 = QScrollArea(self.tab_16)
        self.scrollArea_13.setObjectName(u"scrollArea_13")
        self.scrollArea_13.setWidgetResizable(True)
        self.scrollAreaWidgetContents_13 = QWidget()
        self.scrollAreaWidgetContents_13.setObjectName(u"scrollAreaWidgetContents_13")
        self.scrollAreaWidgetContents_13.setGeometry(QRect(0, 0, 704, 161))
        self.verticalLayout_80 = QVBoxLayout(self.scrollAreaWidgetContents_13)
        self.verticalLayout_80.setObjectName(u"verticalLayout_80")
        self.horizontalLayout_61 = QHBoxLayout()
        self.horizontalLayout_61.setObjectName(u"horizontalLayout_61")
        self.gridLayout_33 = QGridLayout()
        self.gridLayout_33.setObjectName(u"gridLayout_33")
        self.rb_mod_2 = QRadioButton(self.scrollAreaWidgetContents_13)
        self.rb_mod_2.setObjectName(u"rb_mod_2")
        icon111 = QIcon()
        icon111.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_modifiers/02.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mod_2.setIcon(icon111)
        self.rb_mod_2.setIconSize(QSize(100, 100))

        self.gridLayout_33.addWidget(self.rb_mod_2, 0, 1, 1, 1)

        self.rb_mod_1 = QRadioButton(self.scrollAreaWidgetContents_13)
        self.rb_mod_1.setObjectName(u"rb_mod_1")
        icon112 = QIcon()
        icon112.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_modifiers/01.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mod_1.setIcon(icon112)
        self.rb_mod_1.setIconSize(QSize(100, 100))
        self.rb_mod_1.setCheckable(True)
        self.rb_mod_1.setChecked(False)

        self.gridLayout_33.addWidget(self.rb_mod_1, 0, 0, 1, 1)

        self.rb_mod_3 = QRadioButton(self.scrollAreaWidgetContents_13)
        self.rb_mod_3.setObjectName(u"rb_mod_3")
        icon113 = QIcon()
        icon113.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Movement_modifiers/03.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_mod_3.setIcon(icon113)
        self.rb_mod_3.setIconSize(QSize(100, 100))

        self.gridLayout_33.addWidget(self.rb_mod_3, 0, 2, 1, 1)


        self.horizontalLayout_61.addLayout(self.gridLayout_33)

        self.horizontalSpacer_48 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_61.addItem(self.horizontalSpacer_48)


        self.verticalLayout_80.addLayout(self.horizontalLayout_61)

        self.verticalSpacer_15 = QSpacerItem(20, 306, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_80.addItem(self.verticalSpacer_15)

        self.scrollArea_13.setWidget(self.scrollAreaWidgetContents_13)

        self.verticalLayout_79.addWidget(self.scrollArea_13)

        self.tabWidget_5.addTab(self.tab_16, "")
        self.tab_13 = QWidget()
        self.tab_13.setObjectName(u"tab_13")
        self.verticalLayout_81 = QVBoxLayout(self.tab_13)
        self.verticalLayout_81.setObjectName(u"verticalLayout_81")
        self.tabWidget_6 = QTabWidget(self.tab_13)
        self.tabWidget_6.setObjectName(u"tabWidget_6")
        self.tab_14 = QWidget()
        self.tab_14.setObjectName(u"tab_14")
        self.verticalLayout_82 = QVBoxLayout(self.tab_14)
        self.verticalLayout_82.setObjectName(u"verticalLayout_82")
        self.scrollArea_14 = QScrollArea(self.tab_14)
        self.scrollArea_14.setObjectName(u"scrollArea_14")
        self.scrollArea_14.setWidgetResizable(True)
        self.scrollAreaWidgetContents_14 = QWidget()
        self.scrollAreaWidgetContents_14.setObjectName(u"scrollAreaWidgetContents_14")
        self.scrollAreaWidgetContents_14.setGeometry(QRect(0, 0, 807, 148))
        self.verticalLayout_83 = QVBoxLayout(self.scrollAreaWidgetContents_14)
        self.verticalLayout_83.setObjectName(u"verticalLayout_83")
        self.horizontalLayout_62 = QHBoxLayout()
        self.horizontalLayout_62.setObjectName(u"horizontalLayout_62")
        self.gridLayout_34 = QGridLayout()
        self.gridLayout_34.setObjectName(u"gridLayout_34")
        self.rb_double_direct_1 = QRadioButton(self.scrollAreaWidgetContents_14)
        self.rb_double_direct_1.setObjectName(u"rb_double_direct_1")
        icon114 = QIcon()
        icon114.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/two_directions/1.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_double_direct_1.setIcon(icon114)
        self.rb_double_direct_1.setIconSize(QSize(100, 100))

        self.gridLayout_34.addWidget(self.rb_double_direct_1, 0, 0, 1, 1)

        self.rb_double_direct_4 = QRadioButton(self.scrollAreaWidgetContents_14)
        self.rb_double_direct_4.setObjectName(u"rb_double_direct_4")
        icon115 = QIcon()
        icon115.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/two_directions/4.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_double_direct_4.setIcon(icon115)
        self.rb_double_direct_4.setIconSize(QSize(100, 100))

        self.gridLayout_34.addWidget(self.rb_double_direct_4, 0, 3, 1, 1)

        self.rb_double_direct_3 = QRadioButton(self.scrollAreaWidgetContents_14)
        self.rb_double_direct_3.setObjectName(u"rb_double_direct_3")
        icon116 = QIcon()
        icon116.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/two_directions/3.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_double_direct_3.setIcon(icon116)
        self.rb_double_direct_3.setIconSize(QSize(100, 100))

        self.gridLayout_34.addWidget(self.rb_double_direct_3, 0, 2, 1, 1)

        self.rb_double_direct_2 = QRadioButton(self.scrollAreaWidgetContents_14)
        self.rb_double_direct_2.setObjectName(u"rb_double_direct_2")
        icon117 = QIcon()
        icon117.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/two_directions/2.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_double_direct_2.setIcon(icon117)
        self.rb_double_direct_2.setIconSize(QSize(100, 100))

        self.gridLayout_34.addWidget(self.rb_double_direct_2, 0, 1, 1, 1)

        self.rb_double_direct_5 = QRadioButton(self.scrollAreaWidgetContents_14)
        self.rb_double_direct_5.setObjectName(u"rb_double_direct_5")
        icon118 = QIcon()
        icon118.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/two_directions/5.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_double_direct_5.setIcon(icon118)
        self.rb_double_direct_5.setIconSize(QSize(100, 100))

        self.gridLayout_34.addWidget(self.rb_double_direct_5, 0, 4, 1, 1)


        self.horizontalLayout_62.addLayout(self.gridLayout_34)

        self.horizontalSpacer_49 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_62.addItem(self.horizontalSpacer_49)


        self.verticalLayout_83.addLayout(self.horizontalLayout_62)

        self.verticalSpacer_16 = QSpacerItem(20, 259, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_83.addItem(self.verticalSpacer_16)

        self.scrollArea_14.setWidget(self.scrollAreaWidgetContents_14)

        self.verticalLayout_82.addWidget(self.scrollArea_14)

        self.tabWidget_6.addTab(self.tab_14, "")
        self.tab_15 = QWidget()
        self.tab_15.setObjectName(u"tab_15")
        self.verticalLayout_84 = QVBoxLayout(self.tab_15)
        self.verticalLayout_84.setObjectName(u"verticalLayout_84")
        self.scrollArea_15 = QScrollArea(self.tab_15)
        self.scrollArea_15.setObjectName(u"scrollArea_15")
        self.scrollArea_15.setWidgetResizable(True)
        self.scrollAreaWidgetContents_15 = QWidget()
        self.scrollAreaWidgetContents_15.setObjectName(u"scrollAreaWidgetContents_15")
        self.scrollAreaWidgetContents_15.setGeometry(QRect(0, 0, 964, 274))
        self.verticalLayout_85 = QVBoxLayout(self.scrollAreaWidgetContents_15)
        self.verticalLayout_85.setObjectName(u"verticalLayout_85")
        self.horizontalLayout_63 = QHBoxLayout()
        self.horizontalLayout_63.setObjectName(u"horizontalLayout_63")
        self.gridLayout_35 = QGridLayout()
        self.gridLayout_35.setObjectName(u"gridLayout_35")
        self.rb_angle_bounds_6 = QRadioButton(self.scrollAreaWidgetContents_15)
        self.rb_angle_bounds_6.setObjectName(u"rb_angle_bounds_6")
        icon119 = QIcon()
        icon119.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Angle_bounds/6.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_angle_bounds_6.setIcon(icon119)
        self.rb_angle_bounds_6.setIconSize(QSize(100, 100))

        self.gridLayout_35.addWidget(self.rb_angle_bounds_6, 0, 5, 1, 1)

        self.rb_angle_bounds_4 = QRadioButton(self.scrollAreaWidgetContents_15)
        self.rb_angle_bounds_4.setObjectName(u"rb_angle_bounds_4")
        icon120 = QIcon()
        icon120.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Angle_bounds/4.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_angle_bounds_4.setIcon(icon120)
        self.rb_angle_bounds_4.setIconSize(QSize(100, 100))

        self.gridLayout_35.addWidget(self.rb_angle_bounds_4, 0, 3, 1, 1)

        self.rb_angle_bounds_5 = QRadioButton(self.scrollAreaWidgetContents_15)
        self.rb_angle_bounds_5.setObjectName(u"rb_angle_bounds_5")
        icon121 = QIcon()
        icon121.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Angle_bounds/5.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_angle_bounds_5.setIcon(icon121)
        self.rb_angle_bounds_5.setIconSize(QSize(100, 100))

        self.gridLayout_35.addWidget(self.rb_angle_bounds_5, 0, 4, 1, 1)

        self.rb_angle_bounds_1 = QRadioButton(self.scrollAreaWidgetContents_15)
        self.rb_angle_bounds_1.setObjectName(u"rb_angle_bounds_1")
        icon122 = QIcon()
        icon122.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Angle_bounds/1.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_angle_bounds_1.setIcon(icon122)
        self.rb_angle_bounds_1.setIconSize(QSize(100, 100))

        self.gridLayout_35.addWidget(self.rb_angle_bounds_1, 0, 0, 1, 1)

        self.rb_angle_bounds_3 = QRadioButton(self.scrollAreaWidgetContents_15)
        self.rb_angle_bounds_3.setObjectName(u"rb_angle_bounds_3")
        icon123 = QIcon()
        icon123.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Angle_bounds/3.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_angle_bounds_3.setIcon(icon123)
        self.rb_angle_bounds_3.setIconSize(QSize(100, 100))

        self.gridLayout_35.addWidget(self.rb_angle_bounds_3, 0, 2, 1, 1)

        self.rb_angle_bounds_2 = QRadioButton(self.scrollAreaWidgetContents_15)
        self.rb_angle_bounds_2.setObjectName(u"rb_angle_bounds_2")
        icon124 = QIcon()
        icon124.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Angle_bounds/2.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_angle_bounds_2.setIcon(icon124)
        self.rb_angle_bounds_2.setIconSize(QSize(100, 100))

        self.gridLayout_35.addWidget(self.rb_angle_bounds_2, 0, 1, 1, 1)

        self.rb_angle_bounds_7 = QRadioButton(self.scrollAreaWidgetContents_15)
        self.rb_angle_bounds_7.setObjectName(u"rb_angle_bounds_7")
        icon125 = QIcon()
        icon125.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Angle_bounds/7.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_angle_bounds_7.setIcon(icon125)
        self.rb_angle_bounds_7.setIconSize(QSize(100, 100))

        self.gridLayout_35.addWidget(self.rb_angle_bounds_7, 1, 0, 1, 1)

        self.rb_angle_bounds_8 = QRadioButton(self.scrollAreaWidgetContents_15)
        self.rb_angle_bounds_8.setObjectName(u"rb_angle_bounds_8")
        icon126 = QIcon()
        icon126.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Angle_bounds/8.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_angle_bounds_8.setIcon(icon126)
        self.rb_angle_bounds_8.setIconSize(QSize(100, 100))

        self.gridLayout_35.addWidget(self.rb_angle_bounds_8, 1, 1, 1, 1)

        self.rb_angle_bounds_9 = QRadioButton(self.scrollAreaWidgetContents_15)
        self.rb_angle_bounds_9.setObjectName(u"rb_angle_bounds_9")
        icon127 = QIcon()
        icon127.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Angle_bounds/9.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_angle_bounds_9.setIcon(icon127)
        self.rb_angle_bounds_9.setIconSize(QSize(100, 100))

        self.gridLayout_35.addWidget(self.rb_angle_bounds_9, 1, 2, 1, 1)


        self.horizontalLayout_63.addLayout(self.gridLayout_35)

        self.horizontalSpacer_50 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_63.addItem(self.horizontalSpacer_50)


        self.verticalLayout_85.addLayout(self.horizontalLayout_63)

        self.verticalSpacer_18 = QSpacerItem(20, 132, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_85.addItem(self.verticalSpacer_18)

        self.scrollArea_15.setWidget(self.scrollAreaWidgetContents_15)

        self.verticalLayout_84.addWidget(self.scrollArea_15)

        self.tabWidget_6.addTab(self.tab_15, "")
        self.tab_17 = QWidget()
        self.tab_17.setObjectName(u"tab_17")
        self.verticalLayout_86 = QVBoxLayout(self.tab_17)
        self.verticalLayout_86.setObjectName(u"verticalLayout_86")
        self.scrollArea_16 = QScrollArea(self.tab_17)
        self.scrollArea_16.setObjectName(u"scrollArea_16")
        self.scrollArea_16.setWidgetResizable(True)
        self.scrollAreaWidgetContents_16 = QWidget()
        self.scrollAreaWidgetContents_16.setObjectName(u"scrollAreaWidgetContents_16")
        self.scrollAreaWidgetContents_16.setGeometry(QRect(0, 0, 964, 274))
        self.verticalLayout_87 = QVBoxLayout(self.scrollAreaWidgetContents_16)
        self.verticalLayout_87.setObjectName(u"verticalLayout_87")
        self.horizontalLayout_64 = QHBoxLayout()
        self.horizontalLayout_64.setObjectName(u"horizontalLayout_64")
        self.gridLayout_36 = QGridLayout()
        self.gridLayout_36.setObjectName(u"gridLayout_36")
        self.rb_angle_bounds_23 = QRadioButton(self.scrollAreaWidgetContents_16)
        self.rb_angle_bounds_23.setObjectName(u"rb_angle_bounds_23")
        self.rb_angle_bounds_23.setIcon(icon120)
        self.rb_angle_bounds_23.setIconSize(QSize(100, 100))

        self.gridLayout_36.addWidget(self.rb_angle_bounds_23, 0, 3, 1, 1)

        self.rb_angle_bounds_25 = QRadioButton(self.scrollAreaWidgetContents_16)
        self.rb_angle_bounds_25.setObjectName(u"rb_angle_bounds_25")
        self.rb_angle_bounds_25.setIcon(icon119)
        self.rb_angle_bounds_25.setIconSize(QSize(100, 100))

        self.gridLayout_36.addWidget(self.rb_angle_bounds_25, 0, 5, 1, 1)

        self.rb_angle_bounds_26 = QRadioButton(self.scrollAreaWidgetContents_16)
        self.rb_angle_bounds_26.setObjectName(u"rb_angle_bounds_26")
        self.rb_angle_bounds_26.setIcon(icon125)
        self.rb_angle_bounds_26.setIconSize(QSize(100, 100))

        self.gridLayout_36.addWidget(self.rb_angle_bounds_26, 1, 0, 1, 1)

        self.rb_angle_bounds_28 = QRadioButton(self.scrollAreaWidgetContents_16)
        self.rb_angle_bounds_28.setObjectName(u"rb_angle_bounds_28")
        self.rb_angle_bounds_28.setIcon(icon127)
        self.rb_angle_bounds_28.setIconSize(QSize(100, 100))

        self.gridLayout_36.addWidget(self.rb_angle_bounds_28, 1, 2, 1, 1)

        self.rb_angle_bounds_24 = QRadioButton(self.scrollAreaWidgetContents_16)
        self.rb_angle_bounds_24.setObjectName(u"rb_angle_bounds_24")
        self.rb_angle_bounds_24.setIcon(icon121)
        self.rb_angle_bounds_24.setIconSize(QSize(100, 100))

        self.gridLayout_36.addWidget(self.rb_angle_bounds_24, 0, 4, 1, 1)

        self.rb_angle_bounds_22 = QRadioButton(self.scrollAreaWidgetContents_16)
        self.rb_angle_bounds_22.setObjectName(u"rb_angle_bounds_22")
        self.rb_angle_bounds_22.setIcon(icon123)
        self.rb_angle_bounds_22.setIconSize(QSize(100, 100))

        self.gridLayout_36.addWidget(self.rb_angle_bounds_22, 0, 2, 1, 1)

        self.rb_angle_bounds_20 = QRadioButton(self.scrollAreaWidgetContents_16)
        self.rb_angle_bounds_20.setObjectName(u"rb_angle_bounds_20")
        self.rb_angle_bounds_20.setIcon(icon122)
        self.rb_angle_bounds_20.setIconSize(QSize(100, 100))

        self.gridLayout_36.addWidget(self.rb_angle_bounds_20, 0, 0, 1, 1)

        self.rb_angle_bounds_27 = QRadioButton(self.scrollAreaWidgetContents_16)
        self.rb_angle_bounds_27.setObjectName(u"rb_angle_bounds_27")
        self.rb_angle_bounds_27.setIcon(icon126)
        self.rb_angle_bounds_27.setIconSize(QSize(100, 100))

        self.gridLayout_36.addWidget(self.rb_angle_bounds_27, 1, 1, 1, 1)

        self.rb_angle_bounds_21 = QRadioButton(self.scrollAreaWidgetContents_16)
        self.rb_angle_bounds_21.setObjectName(u"rb_angle_bounds_21")
        self.rb_angle_bounds_21.setIcon(icon124)
        self.rb_angle_bounds_21.setIconSize(QSize(100, 100))

        self.gridLayout_36.addWidget(self.rb_angle_bounds_21, 0, 1, 1, 1)


        self.horizontalLayout_64.addLayout(self.gridLayout_36)

        self.horizontalSpacer_51 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_64.addItem(self.horizontalSpacer_51)


        self.verticalLayout_87.addLayout(self.horizontalLayout_64)

        self.verticalSpacer_19 = QSpacerItem(20, 132, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_87.addItem(self.verticalSpacer_19)

        self.scrollArea_16.setWidget(self.scrollAreaWidgetContents_16)

        self.verticalLayout_86.addWidget(self.scrollArea_16)

        self.tabWidget_6.addTab(self.tab_17, "")
        self.tab_20 = QWidget()
        self.tab_20.setObjectName(u"tab_20")
        self.verticalLayout_88 = QVBoxLayout(self.tab_20)
        self.verticalLayout_88.setObjectName(u"verticalLayout_88")
        self.scrollArea_17 = QScrollArea(self.tab_20)
        self.scrollArea_17.setObjectName(u"scrollArea_17")
        self.scrollArea_17.setWidgetResizable(True)
        self.scrollAreaWidgetContents_17 = QWidget()
        self.scrollAreaWidgetContents_17.setObjectName(u"scrollAreaWidgetContents_17")
        self.scrollAreaWidgetContents_17.setGeometry(QRect(0, 0, 964, 148))
        self.verticalLayout_89 = QVBoxLayout(self.scrollAreaWidgetContents_17)
        self.verticalLayout_89.setObjectName(u"verticalLayout_89")
        self.horizontalLayout_65 = QHBoxLayout()
        self.horizontalLayout_65.setObjectName(u"horizontalLayout_65")
        self.gridLayout_37 = QGridLayout()
        self.gridLayout_37.setObjectName(u"gridLayout_37")
        self.rb_modality_1 = QRadioButton(self.scrollAreaWidgetContents_17)
        self.rb_modality_1.setObjectName(u"rb_modality_1")
        icon128 = QIcon()
        icon128.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Modality/1.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_modality_1.setIcon(icon128)
        self.rb_modality_1.setIconSize(QSize(100, 100))

        self.gridLayout_37.addWidget(self.rb_modality_1, 0, 0, 1, 1)

        self.rb_modality_2 = QRadioButton(self.scrollAreaWidgetContents_17)
        self.rb_modality_2.setObjectName(u"rb_modality_2")
        icon129 = QIcon()
        icon129.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Modality/2.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_modality_2.setIcon(icon129)
        self.rb_modality_2.setIconSize(QSize(100, 100))

        self.gridLayout_37.addWidget(self.rb_modality_2, 0, 1, 1, 1)

        self.rb_modality_3 = QRadioButton(self.scrollAreaWidgetContents_17)
        self.rb_modality_3.setObjectName(u"rb_modality_3")
        icon130 = QIcon()
        icon130.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Modality/3.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_modality_3.setIcon(icon130)
        self.rb_modality_3.setIconSize(QSize(100, 100))

        self.gridLayout_37.addWidget(self.rb_modality_3, 0, 2, 1, 1)

        self.rb_modality_4 = QRadioButton(self.scrollAreaWidgetContents_17)
        self.rb_modality_4.setObjectName(u"rb_modality_4")
        icon131 = QIcon()
        icon131.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Modality/4.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_modality_4.setIcon(icon131)
        self.rb_modality_4.setIconSize(QSize(100, 100))

        self.gridLayout_37.addWidget(self.rb_modality_4, 0, 3, 1, 1)

        self.rb_modality_5 = QRadioButton(self.scrollAreaWidgetContents_17)
        self.rb_modality_5.setObjectName(u"rb_modality_5")
        icon132 = QIcon()
        icon132.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Modality/5.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_modality_5.setIcon(icon132)
        self.rb_modality_5.setIconSize(QSize(100, 100))

        self.gridLayout_37.addWidget(self.rb_modality_5, 0, 4, 1, 1)

        self.rb_modality_6 = QRadioButton(self.scrollAreaWidgetContents_17)
        self.rb_modality_6.setObjectName(u"rb_modality_6")
        icon133 = QIcon()
        icon133.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Modality/6.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_modality_6.setIcon(icon133)
        self.rb_modality_6.setIconSize(QSize(100, 100))

        self.gridLayout_37.addWidget(self.rb_modality_6, 0, 5, 1, 1)


        self.horizontalLayout_65.addLayout(self.gridLayout_37)

        self.horizontalSpacer_52 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_65.addItem(self.horizontalSpacer_52)


        self.verticalLayout_89.addLayout(self.horizontalLayout_65)

        self.verticalSpacer_20 = QSpacerItem(20, 242, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_89.addItem(self.verticalSpacer_20)

        self.scrollArea_17.setWidget(self.scrollAreaWidgetContents_17)

        self.verticalLayout_88.addWidget(self.scrollArea_17)

        self.tabWidget_6.addTab(self.tab_20, "")
        self.tab_211 = QWidget()
        self.tab_211.setObjectName(u"tab_211")
        self.verticalLayout_90 = QVBoxLayout(self.tab_211)
        self.verticalLayout_90.setObjectName(u"verticalLayout_90")
        self.scrollArea_18 = QScrollArea(self.tab_211)
        self.scrollArea_18.setObjectName(u"scrollArea_18")
        self.scrollArea_18.setWidgetResizable(True)
        self.scrollAreaWidgetContents_18 = QWidget()
        self.scrollAreaWidgetContents_18.setObjectName(u"scrollAreaWidgetContents_18")
        self.scrollAreaWidgetContents_18.setGeometry(QRect(0, 0, 964, 274))
        self.verticalLayout_91 = QVBoxLayout(self.scrollAreaWidgetContents_18)
        self.verticalLayout_91.setObjectName(u"verticalLayout_91")
        self.horizontalLayout_66 = QHBoxLayout()
        self.horizontalLayout_66.setObjectName(u"horizontalLayout_66")
        self.gridLayout_38 = QGridLayout()
        self.gridLayout_38.setObjectName(u"gridLayout_38")
        self.rb_repeatition_3 = QRadioButton(self.scrollAreaWidgetContents_18)
        self.rb_repeatition_3.setObjectName(u"rb_repeatition_3")
        icon134 = QIcon()
        icon134.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Repetitions/3.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_repeatition_3.setIcon(icon134)
        self.rb_repeatition_3.setIconSize(QSize(100, 100))

        self.gridLayout_38.addWidget(self.rb_repeatition_3, 0, 2, 1, 1)

        self.rb_repeatition_5 = QRadioButton(self.scrollAreaWidgetContents_18)
        self.rb_repeatition_5.setObjectName(u"rb_repeatition_5")
        icon135 = QIcon()
        icon135.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Repetitions/5.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_repeatition_5.setIcon(icon135)
        self.rb_repeatition_5.setIconSize(QSize(100, 100))

        self.gridLayout_38.addWidget(self.rb_repeatition_5, 0, 4, 1, 1)

        self.rb_repeatition_2 = QRadioButton(self.scrollAreaWidgetContents_18)
        self.rb_repeatition_2.setObjectName(u"rb_repeatition_2")
        icon136 = QIcon()
        icon136.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Repetitions/2.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_repeatition_2.setIcon(icon136)
        self.rb_repeatition_2.setIconSize(QSize(100, 100))

        self.gridLayout_38.addWidget(self.rb_repeatition_2, 0, 1, 1, 1)

        self.rb_repeatition_6 = QRadioButton(self.scrollAreaWidgetContents_18)
        self.rb_repeatition_6.setObjectName(u"rb_repeatition_6")
        icon137 = QIcon()
        icon137.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Repetitions/6.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_repeatition_6.setIcon(icon137)
        self.rb_repeatition_6.setIconSize(QSize(100, 100))

        self.gridLayout_38.addWidget(self.rb_repeatition_6, 0, 5, 1, 1)

        self.rb_repeatition_1 = QRadioButton(self.scrollAreaWidgetContents_18)
        self.rb_repeatition_1.setObjectName(u"rb_repeatition_1")
        icon138 = QIcon()
        icon138.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Repetitions/1.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_repeatition_1.setIcon(icon138)
        self.rb_repeatition_1.setIconSize(QSize(100, 100))

        self.gridLayout_38.addWidget(self.rb_repeatition_1, 0, 0, 1, 1)

        self.rb_repeatition_4 = QRadioButton(self.scrollAreaWidgetContents_18)
        self.rb_repeatition_4.setObjectName(u"rb_repeatition_4")
        icon139 = QIcon()
        icon139.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Repetitions/4.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_repeatition_4.setIcon(icon139)
        self.rb_repeatition_4.setIconSize(QSize(100, 100))

        self.gridLayout_38.addWidget(self.rb_repeatition_4, 0, 3, 1, 1)

        self.rb_repeatition_7 = QRadioButton(self.scrollAreaWidgetContents_18)
        self.rb_repeatition_7.setObjectName(u"rb_repeatition_7")
        icon140 = QIcon()
        icon140.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Repetitions/7.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_repeatition_7.setIcon(icon140)
        self.rb_repeatition_7.setIconSize(QSize(100, 100))

        self.gridLayout_38.addWidget(self.rb_repeatition_7, 1, 0, 1, 1)

        self.rb_repeatition_8 = QRadioButton(self.scrollAreaWidgetContents_18)
        self.rb_repeatition_8.setObjectName(u"rb_repeatition_8")
        icon141 = QIcon()
        icon141.addFile(u"../FYP Repo/Qt-App-class-based - Copy/static/HmnosysIMGs/Movements/Repetitions/8.png", QSize(), QIcon.Normal, QIcon.Off)
        self.rb_repeatition_8.setIcon(icon141)
        self.rb_repeatition_8.setIconSize(QSize(100, 100))

        self.gridLayout_38.addWidget(self.rb_repeatition_8, 1, 1, 1, 1)


        self.horizontalLayout_66.addLayout(self.gridLayout_38)

        self.horizontalSpacer_53 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_66.addItem(self.horizontalSpacer_53)


        self.verticalLayout_91.addLayout(self.horizontalLayout_66)

        self.verticalSpacer_21 = QSpacerItem(20, 132, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_91.addItem(self.verticalSpacer_21)

        self.scrollArea_18.setWidget(self.scrollAreaWidgetContents_18)

        self.verticalLayout_90.addWidget(self.scrollArea_18)

        self.tabWidget_6.addTab(self.tab_211, "")
        self.tab_22 = QWidget()
        self.tab_22.setObjectName(u"tab_22")
        self.verticalLayout_92 = QVBoxLayout(self.tab_22)
        self.verticalLayout_92.setObjectName(u"verticalLayout_92")
        self.scrollArea_19 = QScrollArea(self.tab_22)
        self.scrollArea_19.setObjectName(u"scrollArea_19")
        self.scrollArea_19.setWidgetResizable(True)
        self.scrollAreaWidgetContents_19 = QWidget()
        self.scrollAreaWidgetContents_19.setObjectName(u"scrollAreaWidgetContents_19")
        self.scrollAreaWidgetContents_19.setGeometry(QRect(0, 0, 54, 16))
        self.scrollArea_19.setWidget(self.scrollAreaWidgetContents_19)

        self.verticalLayout_92.addWidget(self.scrollArea_19)

        self.tabWidget_6.addTab(self.tab_22, "")

        self.verticalLayout_81.addWidget(self.tabWidget_6)

        self.tabWidget_5.addTab(self.tab_13, "")

        self.verticalLayout_74.addWidget(self.tabWidget_5)

        self.tabWidget.addTab(self.tab_3, "")

        self.verticalLayout_93.addWidget(self.tabWidget)

        self.horizontalLayout_67 = QHBoxLayout()
        self.horizontalLayout_67.setObjectName(u"horizontalLayout_67")
        self.label = QLabel(self.frame_32)
        self.label.setObjectName(u"label")

        self.horizontalLayout_67.addWidget(self.label)

        self.horizontalSpacer_54 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_67.addItem(self.horizontalSpacer_54)

        self.progressBar = QProgressBar(self.frame_32)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setMaximum(8)
        self.progressBar.setValue(0)
        self.progressBar.setAlignment(Qt.AlignJustify|Qt.AlignVCenter)
        self.progressBar.setTextVisible(True)

        self.horizontalLayout_67.addWidget(self.progressBar)

        self.horizontalSpacer_61 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_67.addItem(self.horizontalSpacer_61)

        self.pb_prev = QPushButton(self.frame_32)
        self.pb_prev.setObjectName(u"pb_prev")
        self.pb_prev.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	    icon:url(:/images/images/icons/Icon awesome-chevron-left.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon142 = QIcon()
        icon142.addFile(u"images/icons/zxxz.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_prev.setIcon(icon142)
        self.pb_prev.setAutoDefault(False)

        self.horizontalLayout_67.addWidget(self.pb_prev)

        self.pb_Next = QPushButton(self.frame_32)
        self.pb_Next.setObjectName(u"pb_Next")
        self.pb_Next.setMinimumSize(QSize(89, 0))
        self.pb_Next.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	    icon:url(:/images/images/icons/Icon awesome-chevron-right.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon143 = QIcon()
        icon143.addFile(u"images/icons/ss.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_Next.setIcon(icon143)

        self.horizontalLayout_67.addWidget(self.pb_Next)

        self.pushButton_2 = QPushButton(self.frame_32)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setEnabled(False)
        self.pushButton_2.setMinimumSize(QSize(89, 0))
        self.pushButton_2.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	    icon: url(:/images/images/icons/Icon material-done.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon144 = QIcon()
        icon144.addFile(u"images/icons/assasasa.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pushButton_2.setIcon(icon144)

        self.horizontalLayout_67.addWidget(self.pushButton_2)


        self.verticalLayout_93.addLayout(self.horizontalLayout_67)

        self.horizontalLayout_68 = QHBoxLayout()
        self.horizontalLayout_68.setObjectName(u"horizontalLayout_68")
        self.horizontalLayout_69 = QHBoxLayout()
        self.horizontalLayout_69.setObjectName(u"horizontalLayout_69")
        self.label_11 = QLabel(self.frame_32)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setStyleSheet(u"background:None;")

        self.horizontalLayout_69.addWidget(self.label_11)

        self.hamnoLineEdit = QLineEdit(self.frame_32)
        self.hamnoLineEdit.setObjectName(u"hamnoLineEdit")
        self.hamnoLineEdit.setMinimumSize(QSize(0, 30))
        self.hamnoLineEdit.setFont(font14)
        self.hamnoLineEdit.setStyleSheet(u"padding: 0px;")
        self.hamnoLineEdit.setReadOnly(True)

        self.horizontalLayout_69.addWidget(self.hamnoLineEdit)


        self.horizontalLayout_68.addLayout(self.horizontalLayout_69)

        self.pb_view_sigml = QPushButton(self.frame_32)
        self.pb_view_sigml.setObjectName(u"pb_view_sigml")
        self.pb_view_sigml.setMinimumSize(QSize(89, 0))
        self.pb_view_sigml.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	    icon:url(:/images/images/icons/asbj.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_view_sigml.setIcon(icon22)

        self.horizontalLayout_68.addWidget(self.pb_view_sigml)

        self.horizontalSpacer_56 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_68.addItem(self.horizontalSpacer_56)

        self.horizontalLayout_70 = QHBoxLayout()
        self.horizontalLayout_70.setObjectName(u"horizontalLayout_70")
        self.label_12 = QLabel(self.frame_32)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setStyleSheet(u"background:None;")

        self.horizontalLayout_70.addWidget(self.label_12)

        self.HamnoName = QLineEdit(self.frame_32)
        self.HamnoName.setObjectName(u"HamnoName")
        self.HamnoName.setMinimumSize(QSize(150, 0))
        self.HamnoName.setMaximumSize(QSize(150, 16777215))
        self.HamnoName.setReadOnly(True)

        self.horizontalLayout_70.addWidget(self.HamnoName)


        self.horizontalLayout_68.addLayout(self.horizontalLayout_70)


        self.verticalLayout_93.addLayout(self.horizontalLayout_68)


        self.verticalLayout_62.addWidget(self.frame_32)

        self.stackedWidget.addWidget(self.ManualHamno)
        self.widgets = QWidget()
        self.widgets.setObjectName(u"widgets")
        self.widgets.setStyleSheet(u"b")
        self.verticalLayout = QVBoxLayout(self.widgets)
        self.verticalLayout.setSpacing(10)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(10, 10, 10, 10)
        self.row_1 = QFrame(self.widgets)
        self.row_1.setObjectName(u"row_1")
        self.row_1.setFrameShape(QFrame.StyledPanel)
        self.row_1.setFrameShadow(QFrame.Raised)
        self.verticalLayout_16 = QVBoxLayout(self.row_1)
        self.verticalLayout_16.setSpacing(0)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_16.setContentsMargins(0, 0, 0, 0)
        self.frame_div_content_1 = QFrame(self.row_1)
        self.frame_div_content_1.setObjectName(u"frame_div_content_1")
        self.frame_div_content_1.setMinimumSize(QSize(0, 110))
        self.frame_div_content_1.setMaximumSize(QSize(16777215, 110))
        self.frame_div_content_1.setFrameShape(QFrame.NoFrame)
        self.frame_div_content_1.setFrameShadow(QFrame.Raised)
        self.verticalLayout_17 = QVBoxLayout(self.frame_div_content_1)
        self.verticalLayout_17.setSpacing(0)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.frame_title_wid_1 = QFrame(self.frame_div_content_1)
        self.frame_title_wid_1.setObjectName(u"frame_title_wid_1")
        self.frame_title_wid_1.setMaximumSize(QSize(16777215, 35))
        self.frame_title_wid_1.setFrameShape(QFrame.StyledPanel)
        self.frame_title_wid_1.setFrameShadow(QFrame.Raised)
        self.verticalLayout_18 = QVBoxLayout(self.frame_title_wid_1)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.labelBoxBlenderInstalation = QLabel(self.frame_title_wid_1)
        self.labelBoxBlenderInstalation.setObjectName(u"labelBoxBlenderInstalation")
        self.labelBoxBlenderInstalation.setFont(font3)
        self.labelBoxBlenderInstalation.setStyleSheet(u"")

        self.verticalLayout_18.addWidget(self.labelBoxBlenderInstalation)


        self.verticalLayout_17.addWidget(self.frame_title_wid_1)

        self.frame_content_wid_1 = QFrame(self.frame_div_content_1)
        self.frame_content_wid_1.setObjectName(u"frame_content_wid_1")
        self.frame_content_wid_1.setFrameShape(QFrame.NoFrame)
        self.frame_content_wid_1.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_content_wid_1)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(-1, -1, -1, 0)
        self.lineEdit = QLineEdit(self.frame_content_wid_1)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMinimumSize(QSize(0, 30))
        self.lineEdit.setStyleSheet(u"background-color: rgb(33, 37, 43);")

        self.gridLayout.addWidget(self.lineEdit, 0, 0, 1, 1)

        self.pushButton = QPushButton(self.frame_content_wid_1)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setMinimumSize(QSize(150, 30))
        self.pushButton.setFont(font3)
        self.pushButton.setCursor(QCursor(Qt.PointingHandCursor))
        self.pushButton.setStyleSheet(u"background-color: rgb(52, 59, 72);")
        icon145 = QIcon()
        icon145.addFile(u":/icons/images/icons/cil-folder-open.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pushButton.setIcon(icon145)

        self.gridLayout.addWidget(self.pushButton, 0, 1, 1, 1)

        self.labelVersion_3 = QLabel(self.frame_content_wid_1)
        self.labelVersion_3.setObjectName(u"labelVersion_3")
        self.labelVersion_3.setStyleSheet(u"color: rgb(113, 126, 149);")
        self.labelVersion_3.setLineWidth(1)
        self.labelVersion_3.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)

        self.gridLayout.addWidget(self.labelVersion_3, 1, 0, 1, 2)


        self.horizontalLayout_9.addLayout(self.gridLayout)


        self.verticalLayout_17.addWidget(self.frame_content_wid_1)


        self.verticalLayout_16.addWidget(self.frame_div_content_1)


        self.verticalLayout.addWidget(self.row_1)

        self.row_2 = QFrame(self.widgets)
        self.row_2.setObjectName(u"row_2")
        self.row_2.setMinimumSize(QSize(0, 150))
        self.row_2.setFrameShape(QFrame.StyledPanel)
        self.row_2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_19 = QVBoxLayout(self.row_2)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.checkBox = QCheckBox(self.row_2)
        self.checkBox.setObjectName(u"checkBox")
        self.checkBox.setAutoFillBackground(False)
        self.checkBox.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.checkBox, 0, 0, 1, 1)

        self.radioButton = QRadioButton(self.row_2)
        self.radioButton.setObjectName(u"radioButton")
        self.radioButton.setStyleSheet(u"")

        self.gridLayout_2.addWidget(self.radioButton, 0, 1, 1, 1)

        self.verticalSlider = QSlider(self.row_2)
        self.verticalSlider.setObjectName(u"verticalSlider")
        self.verticalSlider.setStyleSheet(u"")
        self.verticalSlider.setOrientation(Qt.Vertical)

        self.gridLayout_2.addWidget(self.verticalSlider, 0, 2, 3, 1)

        self.verticalScrollBar = QScrollBar(self.row_2)
        self.verticalScrollBar.setObjectName(u"verticalScrollBar")
        self.verticalScrollBar.setStyleSheet(u" QScrollBar:vertical { background: rgb(52, 59, 72); }\n"
" QScrollBar:horizontal { background: rgb(52, 59, 72); }")
        self.verticalScrollBar.setOrientation(Qt.Vertical)

        self.gridLayout_2.addWidget(self.verticalScrollBar, 0, 4, 3, 1)

        self.scrollArea = QScrollArea(self.row_2)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setStyleSheet(u" QScrollBar:vertical {\n"
"    background: rgb(52, 59, 72);\n"
" }\n"
" QScrollBar:horizontal {\n"
"    background: rgb(52, 59, 72);\n"
" }")
        self.scrollArea.setFrameShape(QFrame.NoFrame)
        self.scrollArea.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.scrollArea.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 274, 218))
        self.scrollAreaWidgetContents.setStyleSheet(u" QScrollBar:vertical {\n"
"	border: none;\n"
"    background: rgb(52, 59, 72);\n"
"    width: 14px;\n"
"    margin: 21px 0 21px 0;\n"
"	border-radius: 0px;\n"
" }")
        self.horizontalLayout_11 = QHBoxLayout(self.scrollAreaWidgetContents)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.plainTextEdit = QPlainTextEdit(self.scrollAreaWidgetContents)
        self.plainTextEdit.setObjectName(u"plainTextEdit")
        self.plainTextEdit.setMinimumSize(QSize(200, 200))
        self.plainTextEdit.setStyleSheet(u"background-color: rgb(33, 37, 43);")

        self.horizontalLayout_11.addWidget(self.plainTextEdit)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.gridLayout_2.addWidget(self.scrollArea, 0, 5, 3, 1)

        self.comboBox = QComboBox(self.row_2)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setFont(font3)
        self.comboBox.setAutoFillBackground(False)
        self.comboBox.setStyleSheet(u"background-color: rgb(33, 37, 43);")
        self.comboBox.setIconSize(QSize(16, 16))
        self.comboBox.setFrame(True)

        self.gridLayout_2.addWidget(self.comboBox, 1, 0, 1, 2)

        self.horizontalScrollBar = QScrollBar(self.row_2)
        self.horizontalScrollBar.setObjectName(u"horizontalScrollBar")
        sizePolicy.setHeightForWidth(self.horizontalScrollBar.sizePolicy().hasHeightForWidth())
        self.horizontalScrollBar.setSizePolicy(sizePolicy)
        self.horizontalScrollBar.setStyleSheet(u" QScrollBar:vertical { background: rgb(52, 59, 72); }\n"
" QScrollBar:horizontal { background: rgb(52, 59, 72); }")
        self.horizontalScrollBar.setOrientation(Qt.Horizontal)

        self.gridLayout_2.addWidget(self.horizontalScrollBar, 1, 3, 1, 1)

        self.commandLinkButton = QCommandLinkButton(self.row_2)
        self.commandLinkButton.setObjectName(u"commandLinkButton")
        self.commandLinkButton.setCursor(QCursor(Qt.PointingHandCursor))
        self.commandLinkButton.setStyleSheet(u"")
        icon146 = QIcon()
        icon146.addFile(u":/icons/images/icons/cil-link.png", QSize(), QIcon.Normal, QIcon.Off)
        self.commandLinkButton.setIcon(icon146)

        self.gridLayout_2.addWidget(self.commandLinkButton, 1, 6, 1, 1)

        self.horizontalSlider = QSlider(self.row_2)
        self.horizontalSlider.setObjectName(u"horizontalSlider")
        self.horizontalSlider.setStyleSheet(u"")
        self.horizontalSlider.setOrientation(Qt.Horizontal)

        self.gridLayout_2.addWidget(self.horizontalSlider, 2, 0, 1, 2)


        self.verticalLayout_19.addLayout(self.gridLayout_2)


        self.verticalLayout.addWidget(self.row_2)

        self.row_3 = QFrame(self.widgets)
        self.row_3.setObjectName(u"row_3")
        self.row_3.setMinimumSize(QSize(0, 150))
        self.row_3.setFrameShape(QFrame.StyledPanel)
        self.row_3.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_12 = QHBoxLayout(self.row_3)
        self.horizontalLayout_12.setSpacing(0)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.tableWidget = QTableWidget(self.row_3)
        if (self.tableWidget.columnCount() < 4):
            self.tableWidget.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        if (self.tableWidget.rowCount() < 16):
            self.tableWidget.setRowCount(16)
        font16 = QFont()
        font16.setFamilies([u"Segoe UI"])
        __qtablewidgetitem4 = QTableWidgetItem()
        __qtablewidgetitem4.setFont(font16);
        self.tableWidget.setVerticalHeaderItem(0, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(1, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(2, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(3, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(4, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(5, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(6, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(7, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(8, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(9, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(10, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(11, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(12, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(13, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(14, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        self.tableWidget.setVerticalHeaderItem(15, __qtablewidgetitem19)
        __qtablewidgetitem20 = QTableWidgetItem()
        self.tableWidget.setItem(0, 0, __qtablewidgetitem20)
        __qtablewidgetitem21 = QTableWidgetItem()
        self.tableWidget.setItem(0, 1, __qtablewidgetitem21)
        __qtablewidgetitem22 = QTableWidgetItem()
        self.tableWidget.setItem(0, 2, __qtablewidgetitem22)
        __qtablewidgetitem23 = QTableWidgetItem()
        self.tableWidget.setItem(0, 3, __qtablewidgetitem23)
        self.tableWidget.setObjectName(u"tableWidget")
        sizePolicy3 = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.tableWidget.sizePolicy().hasHeightForWidth())
        self.tableWidget.setSizePolicy(sizePolicy3)
        palette = QPalette()
        brush = QBrush(QColor(221, 221, 221, 255))
        brush.setStyle(Qt.SolidPattern)
        palette.setBrush(QPalette.Active, QPalette.WindowText, brush)
        brush1 = QBrush(QColor(0, 0, 0, 0))
        brush1.setStyle(Qt.SolidPattern)
        palette.setBrush(QPalette.Active, QPalette.Button, brush1)
        palette.setBrush(QPalette.Active, QPalette.Text, brush)
        palette.setBrush(QPalette.Active, QPalette.ButtonText, brush)
        brush2 = QBrush(QColor(0, 0, 0, 255))
        brush2.setStyle(Qt.NoBrush)
        palette.setBrush(QPalette.Active, QPalette.Base, brush2)
        palette.setBrush(QPalette.Active, QPalette.Window, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette.setBrush(QPalette.Active, QPalette.PlaceholderText, brush)
#endif
        palette.setBrush(QPalette.Inactive, QPalette.WindowText, brush)
        palette.setBrush(QPalette.Inactive, QPalette.Button, brush1)
        palette.setBrush(QPalette.Inactive, QPalette.Text, brush)
        palette.setBrush(QPalette.Inactive, QPalette.ButtonText, brush)
        brush3 = QBrush(QColor(0, 0, 0, 255))
        brush3.setStyle(Qt.NoBrush)
        palette.setBrush(QPalette.Inactive, QPalette.Base, brush3)
        palette.setBrush(QPalette.Inactive, QPalette.Window, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette.setBrush(QPalette.Inactive, QPalette.PlaceholderText, brush)
#endif
        palette.setBrush(QPalette.Disabled, QPalette.WindowText, brush)
        palette.setBrush(QPalette.Disabled, QPalette.Button, brush1)
        palette.setBrush(QPalette.Disabled, QPalette.Text, brush)
        palette.setBrush(QPalette.Disabled, QPalette.ButtonText, brush)
        brush4 = QBrush(QColor(0, 0, 0, 255))
        brush4.setStyle(Qt.NoBrush)
        palette.setBrush(QPalette.Disabled, QPalette.Base, brush4)
        palette.setBrush(QPalette.Disabled, QPalette.Window, brush1)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette.setBrush(QPalette.Disabled, QPalette.PlaceholderText, brush)
#endif
        self.tableWidget.setPalette(palette)
        self.tableWidget.setFrameShape(QFrame.NoFrame)
        self.tableWidget.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.tableWidget.setSizeAdjustPolicy(QAbstractScrollArea.AdjustToContents)
        self.tableWidget.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tableWidget.setSelectionMode(QAbstractItemView.SingleSelection)
        self.tableWidget.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tableWidget.setShowGrid(True)
        self.tableWidget.setGridStyle(Qt.SolidLine)
        self.tableWidget.setSortingEnabled(False)
        self.tableWidget.horizontalHeader().setVisible(False)
        self.tableWidget.horizontalHeader().setCascadingSectionResizes(True)
        self.tableWidget.horizontalHeader().setDefaultSectionSize(200)
        self.tableWidget.horizontalHeader().setStretchLastSection(True)
        self.tableWidget.verticalHeader().setVisible(False)
        self.tableWidget.verticalHeader().setCascadingSectionResizes(False)
        self.tableWidget.verticalHeader().setHighlightSections(False)
        self.tableWidget.verticalHeader().setStretchLastSection(True)

        self.horizontalLayout_12.addWidget(self.tableWidget)


        self.verticalLayout.addWidget(self.row_3)

        self.stackedWidget.addWidget(self.widgets)
        self.Ham2Sig = QWidget()
        self.Ham2Sig.setObjectName(u"Ham2Sig")
        self.verticalLayout_32 = QVBoxLayout(self.Ham2Sig)
        self.verticalLayout_32.setObjectName(u"verticalLayout_32")
        self.frame_19 = QFrame(self.Ham2Sig)
        self.frame_19.setObjectName(u"frame_19")
        self.frame_19.setStyleSheet(u"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #282c34, stop:1 rgb(33, 37, 43)); /* gradient fill with dark blue to lighter blue */\n"
"\n"
"  border-radius: 5px; /* rounded corners */\n"
"  padding: 10px; /* add some padding to the frame */\n"
"  color: #FFFFFF; /* white text color */")
        self.frame_19.setFrameShape(QFrame.StyledPanel)
        self.frame_19.setFrameShadow(QFrame.Raised)
        self.gridLayout_22 = QGridLayout(self.frame_19)
        self.gridLayout_22.setObjectName(u"gridLayout_22")
        self.frame_29 = QFrame(self.frame_19)
        self.frame_29.setObjectName(u"frame_29")
        self.frame_29.setMinimumSize(QSize(300, 0))
        self.frame_29.setMaximumSize(QSize(300, 16777215))
        self.frame_29.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 9px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_29.setFrameShape(QFrame.StyledPanel)
        self.frame_29.setFrameShadow(QFrame.Raised)
        self.verticalLayout_38 = QVBoxLayout(self.frame_29)
        self.verticalLayout_38.setSpacing(13)
        self.verticalLayout_38.setObjectName(u"verticalLayout_38")
        self.verticalLayout_38.setContentsMargins(-1, 5, -1, -1)
        self.horizontalLayout_23 = QHBoxLayout()
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.horizontalLayout_31 = QHBoxLayout()
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.label_46 = QLabel(self.frame_29)
        self.label_46.setObjectName(u"label_46")
        self.label_46.setFont(font5)
        self.label_46.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_46.setPixmap(QPixmap(u"images/icons/\ue005\ue011\ue00d.png"))

        self.horizontalLayout_31.addWidget(self.label_46)

        self.label_47 = QLabel(self.frame_29)
        self.label_47.setObjectName(u"label_47")
        font17 = QFont()
        font17.setFamilies([u"Segoe UI Semibold"])
        font17.setPointSize(12)
        font17.setBold(True)
        self.label_47.setFont(font17)
        self.label_47.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_31.addWidget(self.label_47)


        self.horizontalLayout_23.addLayout(self.horizontalLayout_31)

        self.horizontalSpacer_18 = QSpacerItem(13, 13, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_23.addItem(self.horizontalSpacer_18)

        self.paste_hamnosys = QPushButton(self.frame_29)
        self.paste_hamnosys.setObjectName(u"paste_hamnosys")
        self.paste_hamnosys.setMinimumSize(QSize(28, 28))
        self.paste_hamnosys.setMaximumSize(QSize(28, 28))
        self.paste_hamnosys.setCursor(QCursor(Qt.PointingHandCursor))
        self.paste_hamnosys.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"              icon:url(:/images/images/icons/Icon awesome-paste.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.paste_hamnosys.setIcon(icon6)
        self.paste_hamnosys.setIconSize(QSize(16, 20))

        self.horizontalLayout_23.addWidget(self.paste_hamnosys)

        self.open_hamnosys = QPushButton(self.frame_29)
        self.open_hamnosys.setObjectName(u"open_hamnosys")
        self.open_hamnosys.setMinimumSize(QSize(28, 28))
        self.open_hamnosys.setMaximumSize(QSize(28, 28))
        self.open_hamnosys.setCursor(QCursor(Qt.PointingHandCursor))
        self.open_hamnosys.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"             icon:url(:/images/images/icons/bljk.png); \n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.open_hamnosys.setIcon(icon7)
        self.open_hamnosys.setIconSize(QSize(16, 20))

        self.horizontalLayout_23.addWidget(self.open_hamnosys)


        self.verticalLayout_38.addLayout(self.horizontalLayout_23)

        self.pte_hamnosys = QPlainTextEdit(self.frame_29)
        self.pte_hamnosys.setObjectName(u"pte_hamnosys")
        font18 = QFont()
        font18.setFamilies([u"Hamnosysunicode"])
        font18.setPointSize(16)
        self.pte_hamnosys.setFont(font18)
        self.pte_hamnosys.setToolTipDuration(2)
        self.pte_hamnosys.setStyleSheet(u"QPlainTextEdit:hover {\n"
"  \n"
"  \n"
" border-color: #5EDDF3;\n"
"	background-color: rgb(37, 41, 48);\n"
"}")

        self.verticalLayout_38.addWidget(self.pte_hamnosys)


        self.gridLayout_22.addWidget(self.frame_29, 0, 0, 1, 1)

        self.frame_30 = QFrame(self.frame_19)
        self.frame_30.setObjectName(u"frame_30")
        self.frame_30.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"     QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_30.setFrameShape(QFrame.StyledPanel)
        self.frame_30.setFrameShadow(QFrame.Raised)
        self.verticalLayout_37 = QVBoxLayout(self.frame_30)
        self.verticalLayout_37.setSpacing(13)
        self.verticalLayout_37.setObjectName(u"verticalLayout_37")
        self.verticalLayout_37.setContentsMargins(-1, 5, -1, -1)
        self.horizontalLayout_22 = QHBoxLayout()
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.horizontalLayout_29 = QHBoxLayout()
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.label_45 = QLabel(self.frame_30)
        self.label_45.setObjectName(u"label_45")
        self.label_45.setFont(font5)
        self.label_45.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_45.setPixmap(QPixmap(u"images/icons/cil-code.png"))

        self.horizontalLayout_29.addWidget(self.label_45)

        self.label_41 = QLabel(self.frame_30)
        self.label_41.setObjectName(u"label_41")
        self.label_41.setFont(font17)
        self.label_41.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_29.addWidget(self.label_41)


        self.horizontalLayout_22.addLayout(self.horizontalLayout_29)

        self.horizontalSpacer_14 = QSpacerItem(13, 13, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_22.addItem(self.horizontalSpacer_14)

        self.pb_copy_5 = QPushButton(self.frame_30)
        self.pb_copy_5.setObjectName(u"pb_copy_5")
        self.pb_copy_5.setMinimumSize(QSize(28, 28))
        self.pb_copy_5.setMaximumSize(QSize(28, 28))
        self.pb_copy_5.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_copy_5.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"              icon:url(:/images/images/icons/copy-white.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.pb_copy_5.setIcon(icon8)
        self.pb_copy_5.setIconSize(QSize(20, 20))

        self.horizontalLayout_22.addWidget(self.pb_copy_5)

        self.pb_save_5 = QPushButton(self.frame_30)
        self.pb_save_5.setObjectName(u"pb_save_5")
        self.pb_save_5.setMinimumSize(QSize(28, 28))
        self.pb_save_5.setMaximumSize(QSize(28, 28))
        self.pb_save_5.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_save_5.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"              icon:url(:/images/images/icons/disk-black.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.pb_save_5.setIcon(icon9)
        self.pb_save_5.setIconSize(QSize(20, 20))

        self.horizontalLayout_22.addWidget(self.pb_save_5)


        self.verticalLayout_37.addLayout(self.horizontalLayout_22)

        self.tb_sigml_2 = QTextBrowser(self.frame_30)
        self.tb_sigml_2.setObjectName(u"tb_sigml_2")
        font19 = QFont()
        font19.setFamilies([u"Courier New"])
        font19.setPointSize(10)
        self.tb_sigml_2.setFont(font19)
        self.tb_sigml_2.setStyleSheet(u" QTextBrowser:hover {\n"
"        \n"
"     \n"
"	\n"
"	background-color: rgb(39, 43, 50);\n"
"    }")
        self.tb_sigml_2.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        self.verticalLayout_37.addWidget(self.tb_sigml_2)


        self.gridLayout_22.addWidget(self.frame_30, 0, 1, 2, 1)

        self.frame_23 = QFrame(self.frame_19)
        self.frame_23.setObjectName(u"frame_23")
        self.frame_23.setMinimumSize(QSize(0, 82))
        self.frame_23.setMaximumSize(QSize(300, 82))
        self.frame_23.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_23.setFrameShape(QFrame.StyledPanel)
        self.frame_23.setFrameShadow(QFrame.Raised)
        self.gridLayout_21 = QGridLayout(self.frame_23)
        self.gridLayout_21.setObjectName(u"gridLayout_21")
        self.horizontalLayout_26 = QHBoxLayout()
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.horizontalSpacer_19 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_26.addItem(self.horizontalSpacer_19)

        self.pb_convert = QPushButton(self.frame_23)
        self.pb_convert.setObjectName(u"pb_convert")
        self.pb_convert.setFont(font3)
        self.pb_convert.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon147 = QIcon()
        icon147.addFile(u"images/icons/cil-loop-1.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_convert.setIcon(icon147)

        self.horizontalLayout_26.addWidget(self.pb_convert)

        self.horizontalSpacer_20 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_26.addItem(self.horizontalSpacer_20)


        self.gridLayout_21.addLayout(self.horizontalLayout_26, 0, 0, 1, 1)


        self.gridLayout_22.addWidget(self.frame_23, 1, 0, 1, 1)

        self.frame_42 = QFrame(self.frame_19)
        self.frame_42.setObjectName(u"frame_42")
        self.frame_42.setMinimumSize(QSize(0, 82))
        self.frame_42.setMaximumSize(QSize(300, 82))
        self.frame_42.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_42.setFrameShape(QFrame.StyledPanel)
        self.frame_42.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_71 = QHBoxLayout(self.frame_42)
        self.horizontalLayout_71.setObjectName(u"horizontalLayout_71")
        self.horizontalSpacer_57 = QSpacerItem(55, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_71.addItem(self.horizontalSpacer_57)

        self.pb_play_with_avatar = QPushButton(self.frame_42)
        self.pb_play_with_avatar.setObjectName(u"pb_play_with_avatar")
        self.pb_play_with_avatar.setFont(font3)
        self.pb_play_with_avatar.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	icon:url(:/images/images/icons/Icon awesome-play.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_play_with_avatar.setIcon(icon4)

        self.horizontalLayout_71.addWidget(self.pb_play_with_avatar)

        self.horizontalSpacer_58 = QSpacerItem(54, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_71.addItem(self.horizontalSpacer_58)


        self.gridLayout_22.addWidget(self.frame_42, 2, 0, 1, 1)

        self.frame_43 = QFrame(self.frame_19)
        self.frame_43.setObjectName(u"frame_43")
        self.frame_43.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_43.setFrameShape(QFrame.StyledPanel)
        self.frame_43.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_72 = QHBoxLayout(self.frame_43)
        self.horizontalLayout_72.setObjectName(u"horizontalLayout_72")
        self.horizontalSpacer_59 = QSpacerItem(137, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_72.addItem(self.horizontalSpacer_59)

        self.pb_add_SignDataset = QPushButton(self.frame_43)
        self.pb_add_SignDataset.setObjectName(u"pb_add_SignDataset")
        self.pb_add_SignDataset.setFont(font3)
        self.pb_add_SignDataset.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	border-color: rgb(0, 0, 0);\n"
"	\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon148 = QIcon()
        icon148.addFile(u"images/icons/add-database-24.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_add_SignDataset.setIcon(icon148)

        self.horizontalLayout_72.addWidget(self.pb_add_SignDataset)

        self.horizontalSpacer_60 = QSpacerItem(136, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_72.addItem(self.horizontalSpacer_60)


        self.gridLayout_22.addWidget(self.frame_43, 2, 1, 1, 1)


        self.verticalLayout_32.addWidget(self.frame_19)

        self.stackedWidget.addWidget(self.Ham2Sig)
        self.AutoHamnosys = QWidget()
        self.AutoHamnosys.setObjectName(u"AutoHamnosys")
        self.verticalLayout_31 = QVBoxLayout(self.AutoHamnosys)
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.frame_31 = QFrame(self.AutoHamnosys)
        self.frame_31.setObjectName(u"frame_31")
        self.frame_31.setStyleSheet(u"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #282c34, stop:1 rgb(33, 37, 43)); /* gradient fill with dark blue to lighter blue */\n"
"\n"
"  border-radius: 5px; /* rounded corners */\n"
"  padding: 10px; /* add some padding to the frame */\n"
"  color: #FFFFFF; /* white text color */")
        self.frame_31.setFrameShape(QFrame.StyledPanel)
        self.frame_31.setFrameShadow(QFrame.Raised)
        self.gridLayout_25 = QGridLayout(self.frame_31)
        self.gridLayout_25.setObjectName(u"gridLayout_25")
        self.frame_38 = QFrame(self.frame_31)
        self.frame_38.setObjectName(u"frame_38")
        self.frame_38.setMinimumSize(QSize(300, 0))
        self.frame_38.setMaximumSize(QSize(300, 16777215))
        self.frame_38.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 9px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_38.setFrameShape(QFrame.StyledPanel)
        self.frame_38.setFrameShadow(QFrame.Raised)
        self.verticalLayout_48 = QVBoxLayout(self.frame_38)
        self.verticalLayout_48.setObjectName(u"verticalLayout_48")
        self.verticalLayout_48.setContentsMargins(-1, -1, 6, 0)
        self.TabWidget_HandMode = QTabWidget(self.frame_38)
        self.TabWidget_HandMode.setObjectName(u"TabWidget_HandMode")
        self.TabWidget_HandMode.setStyleSheet(u"QTabBar::tab {\n"
"                background-color: #323232;\n"
"                color: white;\n"
"                \n"
"                border-top-left-radius: 4px;\n"
"                border-top-right-radius: 4px;\n"
"                padding: 8px;\n"
"                margin-right: 2px;\n"
"            }\n"
"            QTabBar::tab:selected, QTabBar::tab:hover {\n"
"                background-color: #5EDDF3;\n"
"			\n"
"               \n"
"	color: rgb(0, 0, 0);\n"
"            }\n"
"            QTabWidget::pane {\n"
"                \n"
"                border-top-left-radius: 4px;\n"
"                border-top-right-radius: 4px;\n"
"                top: -2px;\n"
"            }\n"
"            QTabWidget::tab-bar {\n"
"                left: 0px;\n"
"            }\n"
"            QTabWidget::tab-bar:top {\n"
"                top: 0px;\n"
"            }")
        self.singlehand = QWidget()
        self.singlehand.setObjectName(u"singlehand")
        self.verticalLayout_30 = QVBoxLayout(self.singlehand)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.verticalSpacer_25 = QSpacerItem(20, 18, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_30.addItem(self.verticalSpacer_25)

        self.upload_status = QLabel(self.singlehand)
        self.upload_status.setObjectName(u"upload_status")
        self.upload_status.setStyleSheet(u"background:None;")

        self.verticalLayout_30.addWidget(self.upload_status)

        self.verticalSpacer_4 = QSpacerItem(20, 19, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_30.addItem(self.verticalSpacer_4)

        self.horizontalLayout_47 = QHBoxLayout()
        self.horizontalLayout_47.setObjectName(u"horizontalLayout_47")
        self.horizontalSpacer_55 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_47.addItem(self.horizontalSpacer_55)

        self.pb_upload_2 = QPushButton(self.singlehand)
        self.pb_upload_2.setObjectName(u"pb_upload_2")
        self.pb_upload_2.setFont(font3)
        self.pb_upload_2.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	icon: url(:/icons/images/icons/Icon awesome-upload.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_upload_2.setIcon(icon21)

        self.horizontalLayout_47.addWidget(self.pb_upload_2)

        self.horizontalSpacer_62 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_47.addItem(self.horizontalSpacer_62)


        self.verticalLayout_30.addLayout(self.horizontalLayout_47)

        self.verticalSpacer_22 = QSpacerItem(20, 18, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_30.addItem(self.verticalSpacer_22)

        self.TabWidget_HandMode.addTab(self.singlehand, "")
        self.bothhands = QWidget()
        self.bothhands.setObjectName(u"bothhands")
        self.verticalLayout_44 = QVBoxLayout(self.bothhands)
        self.verticalLayout_44.setObjectName(u"verticalLayout_44")
        self.verticalSpacer_23 = QSpacerItem(20, 52, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_44.addItem(self.verticalSpacer_23)

        self.horizontalLayout_73 = QHBoxLayout()
        self.horizontalLayout_73.setObjectName(u"horizontalLayout_73")
        self.horizontalSpacer_66 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_73.addItem(self.horizontalSpacer_66)

        self.pb_upload_3 = QPushButton(self.bothhands)
        self.pb_upload_3.setObjectName(u"pb_upload_3")
        self.pb_upload_3.setFont(font3)
        self.pb_upload_3.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	icon: url(:/icons/images/icons/Icon awesome-upload.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_upload_3.setIcon(icon21)

        self.horizontalLayout_73.addWidget(self.pb_upload_3)

        self.horizontalSpacer_67 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_73.addItem(self.horizontalSpacer_67)


        self.verticalLayout_44.addLayout(self.horizontalLayout_73)

        self.verticalSpacer_24 = QSpacerItem(20, 52, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_44.addItem(self.verticalSpacer_24)

        self.TabWidget_HandMode.addTab(self.bothhands, "")

        self.verticalLayout_48.addWidget(self.TabWidget_HandMode)


        self.gridLayout_25.addWidget(self.frame_38, 0, 0, 2, 1)

        self.frame_39 = QFrame(self.frame_31)
        self.frame_39.setObjectName(u"frame_39")
        self.frame_39.setMaximumSize(QSize(16777215, 130))
        self.frame_39.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"     QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_39.setFrameShape(QFrame.StyledPanel)
        self.frame_39.setFrameShadow(QFrame.Raised)
        self.verticalLayout_45 = QVBoxLayout(self.frame_39)
        self.verticalLayout_45.setObjectName(u"verticalLayout_45")
        self.verticalLayout_45.setContentsMargins(-1, 3, -1, -1)
        self.horizontalLayout_44 = QHBoxLayout()
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.horizontalLayout_45 = QHBoxLayout()
        self.horizontalLayout_45.setObjectName(u"horizontalLayout_45")
        self.label_61 = QLabel(self.frame_39)
        self.label_61.setObjectName(u"label_61")
        self.label_61.setFont(font5)
        self.label_61.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_61.setPixmap(QPixmap(u"images/icons/xczcx.png"))

        self.horizontalLayout_45.addWidget(self.label_61)

        self.label_62 = QLabel(self.frame_39)
        self.label_62.setObjectName(u"label_62")
        self.label_62.setFont(font11)
        self.label_62.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_45.addWidget(self.label_62)


        self.horizontalLayout_44.addLayout(self.horizontalLayout_45)

        self.horizontalSpacer_29 = QSpacerItem(13, 13, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_44.addItem(self.horizontalSpacer_29)

        self.horizontalLayout_41 = QHBoxLayout()
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.label_19 = QLabel(self.frame_39)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setFont(font12)
        self.label_19.setStyleSheet(u"background:None;\n"
"padding: 0px;")

        self.horizontalLayout_41.addWidget(self.label_19)

        self.le_autohamno_name = QLineEdit(self.frame_39)
        self.le_autohamno_name.setObjectName(u"le_autohamno_name")
        self.le_autohamno_name.setStyleSheet(u"padding: 0px;")
        self.le_autohamno_name.setReadOnly(True)

        self.horizontalLayout_41.addWidget(self.le_autohamno_name)


        self.horizontalLayout_44.addLayout(self.horizontalLayout_41)


        self.verticalLayout_45.addLayout(self.horizontalLayout_44)

        self.recog_info = QTextBrowser(self.frame_39)
        self.recog_info.setObjectName(u"recog_info")
        self.recog_info.setFont(font13)
        self.recog_info.setStyleSheet(u" QTextBrowser:hover {\n"
"        \n"
"     \n"
"	\n"
"	background-color: rgb(39, 43, 50);\n"
"    }")
        self.recog_info.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        self.verticalLayout_45.addWidget(self.recog_info)


        self.gridLayout_25.addWidget(self.frame_39, 0, 1, 1, 1)

        self.frame_33 = QFrame(self.frame_31)
        self.frame_33.setObjectName(u"frame_33")
        self.frame_33.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"     QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_33.setFrameShape(QFrame.StyledPanel)
        self.frame_33.setFrameShadow(QFrame.Raised)
        self.verticalLayout_43 = QVBoxLayout(self.frame_33)
        self.verticalLayout_43.setObjectName(u"verticalLayout_43")
        self.horizontalLayout_38 = QHBoxLayout()
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.horizontalLayout_40 = QHBoxLayout()
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.label_57 = QLabel(self.frame_33)
        self.label_57.setObjectName(u"label_57")
        self.label_57.setFont(font5)
        self.label_57.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_57.setPixmap(QPixmap(u"images/icons/Icon material-perm-data-setting.png"))

        self.horizontalLayout_40.addWidget(self.label_57)

        self.label_58 = QLabel(self.frame_33)
        self.label_58.setObjectName(u"label_58")
        self.label_58.setFont(font11)
        self.label_58.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_40.addWidget(self.label_58)


        self.horizontalLayout_38.addLayout(self.horizontalLayout_40)

        self.horizontalSpacer_22 = QSpacerItem(13, 13, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_38.addItem(self.horizontalSpacer_22)

        self.horizontalLayout_37 = QHBoxLayout()
        self.horizontalLayout_37.setSpacing(2)
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.image_fullView = QPushButton(self.frame_33)
        self.image_fullView.setObjectName(u"image_fullView")
        self.image_fullView.setMinimumSize(QSize(28, 28))
        self.image_fullView.setMaximumSize(QSize(28, 28))
        self.image_fullView.setFont(font4)
        self.image_fullView.setCursor(QCursor(Qt.PointingHandCursor))
        self.image_fullView.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"                 \n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.image_fullView.setIcon(icon3)
        self.image_fullView.setIconSize(QSize(20, 20))

        self.horizontalLayout_37.addWidget(self.image_fullView)

        self.pb_copy_6 = QPushButton(self.frame_33)
        self.pb_copy_6.setObjectName(u"pb_copy_6")
        self.pb_copy_6.setMinimumSize(QSize(28, 28))
        self.pb_copy_6.setMaximumSize(QSize(28, 28))
        self.pb_copy_6.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_copy_6.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"                 icon: url(:/images/images/icons/copy-white.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.pb_copy_6.setIcon(icon8)
        self.pb_copy_6.setIconSize(QSize(16, 16))

        self.horizontalLayout_37.addWidget(self.pb_copy_6)

        self.pb_save_6 = QPushButton(self.frame_33)
        self.pb_save_6.setObjectName(u"pb_save_6")
        self.pb_save_6.setMinimumSize(QSize(28, 28))
        self.pb_save_6.setMaximumSize(QSize(28, 28))
        self.pb_save_6.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_save_6.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"                icon: url(:/images/images/icons/disk-black.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	 border-color: black;\n"
"	\n"
"            }")
        self.pb_save_6.setIcon(icon9)
        self.pb_save_6.setIconSize(QSize(16, 16))

        self.horizontalLayout_37.addWidget(self.pb_save_6)


        self.horizontalLayout_38.addLayout(self.horizontalLayout_37)


        self.verticalLayout_43.addLayout(self.horizontalLayout_38)

        self.scrollArea_20 = QScrollArea(self.frame_33)
        self.scrollArea_20.setObjectName(u"scrollArea_20")
        self.scrollArea_20.setWidgetResizable(True)
        self.scrollAreaWidgetContents_21 = QWidget()
        self.scrollAreaWidgetContents_21.setObjectName(u"scrollAreaWidgetContents_21")
        self.scrollAreaWidgetContents_21.setGeometry(QRect(0, 0, 418, 107))
        self.verticalLayout_46 = QVBoxLayout(self.scrollAreaWidgetContents_21)
        self.verticalLayout_46.setObjectName(u"verticalLayout_46")
        self.detected_image = QLabel(self.scrollAreaWidgetContents_21)
        self.detected_image.setObjectName(u"detected_image")
        self.detected_image.setStyleSheet(u"background: None;")

        self.verticalLayout_46.addWidget(self.detected_image)

        self.scrollArea_20.setWidget(self.scrollAreaWidgetContents_21)

        self.verticalLayout_43.addWidget(self.scrollArea_20)

        self.horizontalLayout_75 = QHBoxLayout()
        self.horizontalLayout_75.setObjectName(u"horizontalLayout_75")
        self.horizontalLayout_74 = QHBoxLayout()
        self.horizontalLayout_74.setObjectName(u"horizontalLayout_74")
        self.label_17 = QLabel(self.frame_33)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setStyleSheet(u"background:None;")

        self.horizontalLayout_74.addWidget(self.label_17)

        self.hamnoLineEdit_2 = QLineEdit(self.frame_33)
        self.hamnoLineEdit_2.setObjectName(u"hamnoLineEdit_2")
        self.hamnoLineEdit_2.setMinimumSize(QSize(0, 30))
        self.hamnoLineEdit_2.setFont(font14)
        self.hamnoLineEdit_2.setStyleSheet(u"padding: 0px;")
        self.hamnoLineEdit_2.setReadOnly(True)

        self.horizontalLayout_74.addWidget(self.hamnoLineEdit_2)


        self.horizontalLayout_75.addLayout(self.horizontalLayout_74)

        self.pb_view_sigml_2 = QPushButton(self.frame_33)
        self.pb_view_sigml_2.setObjectName(u"pb_view_sigml_2")
        self.pb_view_sigml_2.setMinimumSize(QSize(89, 0))
        self.pb_view_sigml_2.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	    icon:url(:/images/images/icons/asbj.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_view_sigml_2.setIcon(icon22)

        self.horizontalLayout_75.addWidget(self.pb_view_sigml_2)


        self.verticalLayout_43.addLayout(self.horizontalLayout_75)


        self.gridLayout_25.addWidget(self.frame_33, 1, 1, 2, 1)

        self.frame_37 = QFrame(self.frame_31)
        self.frame_37.setObjectName(u"frame_37")
        self.frame_37.setMinimumSize(QSize(0, 82))
        self.frame_37.setMaximumSize(QSize(300, 16777215))
        self.frame_37.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_37.setFrameShape(QFrame.StyledPanel)
        self.frame_37.setFrameShadow(QFrame.Raised)
        self.verticalLayout_49 = QVBoxLayout(self.frame_37)
        self.verticalLayout_49.setObjectName(u"verticalLayout_49")
        self.verticalLayout_49.setContentsMargins(-1, 6, -1, 6)
        self.horizontalLayout_76 = QHBoxLayout()
        self.horizontalLayout_76.setObjectName(u"horizontalLayout_76")
        self.label_18 = QLabel(self.frame_37)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setFont(font12)
        self.label_18.setStyleSheet(u"background:None;\n"
"padding: 0px;")

        self.horizontalLayout_76.addWidget(self.label_18)

        self.doubleSpinBox = QDoubleSpinBox(self.frame_37)
        self.doubleSpinBox.setObjectName(u"doubleSpinBox")
        self.doubleSpinBox.setStyleSheet(u"padding:4px;")
        self.doubleSpinBox.setDecimals(1)
        self.doubleSpinBox.setMaximum(1.000000000000000)
        self.doubleSpinBox.setSingleStep(0.100000000000000)
        self.doubleSpinBox.setValue(0.500000000000000)

        self.horizontalLayout_76.addWidget(self.doubleSpinBox)

        self.horizontalSpacer_27 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_76.addItem(self.horizontalSpacer_27)


        self.verticalLayout_49.addLayout(self.horizontalLayout_76)

        self.horizontalLayout_46 = QHBoxLayout()
        self.horizontalLayout_46.setObjectName(u"horizontalLayout_46")
        self.horizontalSpacer_23 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_46.addItem(self.horizontalSpacer_23)

        self.pb_autodetct = QPushButton(self.frame_37)
        self.pb_autodetct.setObjectName(u"pb_autodetct")
        self.pb_autodetct.setEnabled(False)
        self.pb_autodetct.setFont(font15)
        self.pb_autodetct.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	icon: url(:/images/images/icons/Icon material-settings-applications.png);\n"
"	border-color: rgb(0, 0, 0);\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_autodetct.setIcon(icon23)

        self.horizontalLayout_46.addWidget(self.pb_autodetct)

        self.horizontalSpacer_68 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_46.addItem(self.horizontalSpacer_68)


        self.verticalLayout_49.addLayout(self.horizontalLayout_46)


        self.gridLayout_25.addWidget(self.frame_37, 2, 0, 1, 1)


        self.verticalLayout_31.addWidget(self.frame_31)

        self.stackedWidget.addWidget(self.AutoHamnosys)
        self.add_to_databse = QWidget()
        self.add_to_databse.setObjectName(u"add_to_databse")
        self.verticalLayout_20 = QVBoxLayout(self.add_to_databse)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.frame_28 = QFrame(self.add_to_databse)
        self.frame_28.setObjectName(u"frame_28")
        self.frame_28.setStyleSheet(u"background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #282c34, stop:1 rgb(33, 37, 43)); /* gradient fill with dark blue to lighter blue */\n"
"\n"
"  border-radius: 5px; /* rounded corners */\n"
"  padding: 10px; /* add some padding to the frame */\n"
"  color: #FFFFFF; /* white text color */")
        self.frame_28.setFrameShape(QFrame.StyledPanel)
        self.frame_28.setFrameShadow(QFrame.Raised)
        self.gridLayout_16 = QGridLayout(self.frame_28)
        self.gridLayout_16.setObjectName(u"gridLayout_16")
        self.frame_34 = QFrame(self.frame_28)
        self.frame_34.setObjectName(u"frame_34")
        self.frame_34.setMinimumSize(QSize(300, 0))
        self.frame_34.setMaximumSize(QSize(300, 16777215))
        self.frame_34.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
"  \n"
"  border-radius: 5px;\n"
"  padding: 9px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_34.setFrameShape(QFrame.StyledPanel)
        self.frame_34.setFrameShadow(QFrame.Raised)
        self.verticalLayout_39 = QVBoxLayout(self.frame_34)
        self.verticalLayout_39.setSpacing(13)
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.verticalLayout_39.setContentsMargins(-1, 5, -1, -1)
        self.horizontalLayout_28 = QHBoxLayout()
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.horizontalLayout_27 = QHBoxLayout()
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.label_43 = QLabel(self.frame_34)
        self.label_43.setObjectName(u"label_43")
        self.label_43.setFont(font5)
        self.label_43.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_43.setPixmap(QPixmap(u"images/icons/\ue005\ue011\ue00d.png"))

        self.horizontalLayout_27.addWidget(self.label_43)

        self.label_44 = QLabel(self.frame_34)
        self.label_44.setObjectName(u"label_44")
        self.label_44.setFont(font11)
        self.label_44.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_27.addWidget(self.label_44)


        self.horizontalLayout_28.addLayout(self.horizontalLayout_27)

        self.horizontalSpacer_24 = QSpacerItem(13, 13, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_28.addItem(self.horizontalSpacer_24)

        self.pb_copy_8 = QPushButton(self.frame_34)
        self.pb_copy_8.setObjectName(u"pb_copy_8")
        self.pb_copy_8.setMinimumSize(QSize(28, 28))
        self.pb_copy_8.setMaximumSize(QSize(28, 28))
        self.pb_copy_8.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_copy_8.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"               icon: url(:/images/images/icons/copy-white.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	\n"
"            }")
        self.pb_copy_8.setIcon(icon8)
        self.pb_copy_8.setIconSize(QSize(16, 16))

        self.horizontalLayout_28.addWidget(self.pb_copy_8)

        self.pb_save_8 = QPushButton(self.frame_34)
        self.pb_save_8.setObjectName(u"pb_save_8")
        self.pb_save_8.setMinimumSize(QSize(28, 28))
        self.pb_save_8.setMaximumSize(QSize(28, 28))
        self.pb_save_8.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_save_8.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"        icon:  url(:/images/images/icons/disk-black.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	\n"
"            }")
        self.pb_save_8.setIcon(icon9)
        self.pb_save_8.setIconSize(QSize(16, 16))

        self.horizontalLayout_28.addWidget(self.pb_save_8)


        self.verticalLayout_39.addLayout(self.horizontalLayout_28)

        self.tb_hamnosys = QTextBrowser(self.frame_34)
        self.tb_hamnosys.setObjectName(u"tb_hamnosys")
        self.tb_hamnosys.setFont(font14)
        self.tb_hamnosys.setStyleSheet(u" QTextBrowser:hover {\n"
"        \n"
"     \n"
"	\n"
"	background-color: rgb(39, 43, 50);\n"
"    }")
        self.tb_hamnosys.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        self.verticalLayout_39.addWidget(self.tb_hamnosys)


        self.gridLayout_16.addWidget(self.frame_34, 0, 0, 1, 1)

        self.frame_35 = QFrame(self.frame_28)
        self.frame_35.setObjectName(u"frame_35")
        self.frame_35.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"     QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_35.setFrameShape(QFrame.StyledPanel)
        self.frame_35.setFrameShadow(QFrame.Raised)
        self.verticalLayout_41 = QVBoxLayout(self.frame_35)
        self.verticalLayout_41.setSpacing(13)
        self.verticalLayout_41.setObjectName(u"verticalLayout_41")
        self.verticalLayout_41.setContentsMargins(-1, 5, -1, -1)
        self.horizontalLayout_25 = QHBoxLayout()
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.horizontalLayout_24 = QHBoxLayout()
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.label_42 = QLabel(self.frame_35)
        self.label_42.setObjectName(u"label_42")
        self.label_42.setFont(font5)
        self.label_42.setStyleSheet(u"background-color: None;\n"
"padding: 0px;")
        self.label_42.setPixmap(QPixmap(u"images/icons/cil-code.png"))

        self.horizontalLayout_24.addWidget(self.label_42)

        self.label_40 = QLabel(self.frame_35)
        self.label_40.setObjectName(u"label_40")
        self.label_40.setFont(font11)
        self.label_40.setStyleSheet(u"background-color: None;\n"
"padding:0px;")

        self.horizontalLayout_24.addWidget(self.label_40)


        self.horizontalLayout_25.addLayout(self.horizontalLayout_24)

        self.horizontalSpacer_16 = QSpacerItem(13, 13, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_25.addItem(self.horizontalSpacer_16)

        self.pb_copy_7 = QPushButton(self.frame_35)
        self.pb_copy_7.setObjectName(u"pb_copy_7")
        self.pb_copy_7.setMinimumSize(QSize(28, 28))
        self.pb_copy_7.setMaximumSize(QSize(28, 28))
        self.pb_copy_7.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_copy_7.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"              icon: url(:/images/images/icons/copy-white.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	\n"
"            }")
        self.pb_copy_7.setIcon(icon8)
        self.pb_copy_7.setIconSize(QSize(20, 20))

        self.horizontalLayout_25.addWidget(self.pb_copy_7)

        self.pb_save_7 = QPushButton(self.frame_35)
        self.pb_save_7.setObjectName(u"pb_save_7")
        self.pb_save_7.setMinimumSize(QSize(28, 28))
        self.pb_save_7.setMaximumSize(QSize(28, 28))
        self.pb_save_7.setCursor(QCursor(Qt.PointingHandCursor))
        self.pb_save_7.setStyleSheet(u"QPushButton{\n"
"border:None;}\n"
"\n"
"QPushButton:hover {\n"
"              icon:  url(:/images/images/icons/disk-black.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	\n"
"	\n"
"            }")
        self.pb_save_7.setIcon(icon9)
        self.pb_save_7.setIconSize(QSize(20, 20))

        self.horizontalLayout_25.addWidget(self.pb_save_7)


        self.verticalLayout_41.addLayout(self.horizontalLayout_25)

        self.tb_sigml_4 = QTextBrowser(self.frame_35)
        self.tb_sigml_4.setObjectName(u"tb_sigml_4")
        self.tb_sigml_4.setFont(font19)
        self.tb_sigml_4.setStyleSheet(u" QTextBrowser:hover {\n"
"        \n"
"     \n"
"	\n"
"	background-color: rgb(39, 43, 50);\n"
"    }")
        self.tb_sigml_4.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        self.verticalLayout_41.addWidget(self.tb_sigml_4)


        self.gridLayout_16.addWidget(self.frame_35, 0, 1, 3, 1)

        self.frame_41 = QFrame(self.frame_28)
        self.frame_41.setObjectName(u"frame_41")
        self.frame_41.setMinimumSize(QSize(0, 82))
        self.frame_41.setMaximumSize(QSize(300, 82))
        self.frame_41.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_41.setFrameShape(QFrame.StyledPanel)
        self.frame_41.setFrameShadow(QFrame.Raised)
        self.gridLayout_32 = QGridLayout(self.frame_41)
        self.gridLayout_32.setObjectName(u"gridLayout_32")
        self.horizontalLayout_48 = QHBoxLayout()
        self.horizontalLayout_48.setObjectName(u"horizontalLayout_48")
        self.horizontalSpacer_32 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_48.addItem(self.horizontalSpacer_32)

        self.pb_add_to_database_2 = QPushButton(self.frame_41)
        self.pb_add_to_database_2.setObjectName(u"pb_add_to_database_2")
        self.pb_add_to_database_2.setFont(font3)
        self.pb_add_to_database_2.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"            icon:  url(:/images/images/icons/bl.png);\n"
"	background-color:rgb(94, 221, 243);\n"
"	border-color: rgb(0, 0, 0);\n"
"	\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        icon149 = QIcon()
        icon149.addFile(u"images/icons/ryfgh.png", QSize(), QIcon.Normal, QIcon.Off)
        self.pb_add_to_database_2.setIcon(icon149)
        self.pb_add_to_database_2.setIconSize(QSize(20, 20))

        self.horizontalLayout_48.addWidget(self.pb_add_to_database_2)

        self.horizontalSpacer_34 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_48.addItem(self.horizontalSpacer_34)


        self.gridLayout_32.addLayout(self.horizontalLayout_48, 0, 0, 1, 1)


        self.gridLayout_16.addWidget(self.frame_41, 1, 0, 1, 1)

        self.frame_36 = QFrame(self.frame_28)
        self.frame_36.setObjectName(u"frame_36")
        self.frame_36.setMinimumSize(QSize(0, 82))
        self.frame_36.setMaximumSize(QSize(300, 82))
        self.frame_36.setStyleSheet(u"QFrame {background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #282c34, stop:1 #3e4553);\n"
" \n"
"  border-radius: 5px;\n"
"  padding: 10px;\n"
"  color: #FFFFFF;\n"
"    }\n"
"    QFrame:hover {\n"
"        \n"
"	\n"
"	background-color: rgb(77, 86, 104);\n"
"       \n"
"    }")
        self.frame_36.setFrameShape(QFrame.StyledPanel)
        self.frame_36.setFrameShadow(QFrame.Raised)
        self.gridLayout_31 = QGridLayout(self.frame_36)
        self.gridLayout_31.setObjectName(u"gridLayout_31")
        self.horizontalLayout_30 = QHBoxLayout()
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.horizontalSpacer_25 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_30.addItem(self.horizontalSpacer_25)

        self.pb_add_to_database = QPushButton(self.frame_36)
        self.pb_add_to_database.setObjectName(u"pb_add_to_database")
        self.pb_add_to_database.setFont(font3)
        self.pb_add_to_database.setStyleSheet(u"\n"
"\n"
"QPushButton:hover {\n"
"              \n"
"	background-color:rgb(94, 221, 243);\n"
"	border-color: rgb(0, 0, 0);\n"
"	\n"
"	color: rgb(0, 0, 0);\n"
"            }")
        self.pb_add_to_database.setIcon(icon148)

        self.horizontalLayout_30.addWidget(self.pb_add_to_database)

        self.horizontalSpacer_26 = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_30.addItem(self.horizontalSpacer_26)


        self.gridLayout_31.addLayout(self.horizontalLayout_30, 0, 0, 1, 1)


        self.gridLayout_16.addWidget(self.frame_36, 2, 0, 1, 1)


        self.verticalLayout_20.addWidget(self.frame_28)

        self.stackedWidget.addWidget(self.add_to_databse)

        self.verticalLayout_15.addWidget(self.stackedWidget)


        self.horizontalLayout_4.addWidget(self.pagesContainer)

        self.extraRightBox = QFrame(self.content)
        self.extraRightBox.setObjectName(u"extraRightBox")
        self.extraRightBox.setMinimumSize(QSize(0, 0))
        self.extraRightBox.setMaximumSize(QSize(0, 16777215))
        self.extraRightBox.setFrameShape(QFrame.NoFrame)
        self.extraRightBox.setFrameShadow(QFrame.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.extraRightBox)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.themeSettingsTopDetail = QFrame(self.extraRightBox)
        self.themeSettingsTopDetail.setObjectName(u"themeSettingsTopDetail")
        self.themeSettingsTopDetail.setMaximumSize(QSize(16777215, 3))
        self.themeSettingsTopDetail.setFrameShape(QFrame.NoFrame)
        self.themeSettingsTopDetail.setFrameShadow(QFrame.Raised)

        self.verticalLayout_7.addWidget(self.themeSettingsTopDetail)

        self.contentSettings = QFrame(self.extraRightBox)
        self.contentSettings.setObjectName(u"contentSettings")
        self.contentSettings.setFrameShape(QFrame.NoFrame)
        self.contentSettings.setFrameShadow(QFrame.Raised)
        self.verticalLayout_13 = QVBoxLayout(self.contentSettings)
        self.verticalLayout_13.setSpacing(0)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.topMenus = QFrame(self.contentSettings)
        self.topMenus.setObjectName(u"topMenus")
        self.topMenus.setFrameShape(QFrame.NoFrame)
        self.topMenus.setFrameShadow(QFrame.Raised)
        self.verticalLayout_14 = QVBoxLayout(self.topMenus)
        self.verticalLayout_14.setSpacing(0)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.btn_message = QPushButton(self.topMenus)
        self.btn_message.setObjectName(u"btn_message")
        sizePolicy.setHeightForWidth(self.btn_message.sizePolicy().hasHeightForWidth())
        self.btn_message.setSizePolicy(sizePolicy)
        self.btn_message.setMinimumSize(QSize(0, 45))
        self.btn_message.setFont(font3)
        self.btn_message.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_message.setLayoutDirection(Qt.LeftToRight)
        self.btn_message.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-envelope-open.png);")

        self.verticalLayout_14.addWidget(self.btn_message)

        self.btn_print = QPushButton(self.topMenus)
        self.btn_print.setObjectName(u"btn_print")
        sizePolicy.setHeightForWidth(self.btn_print.sizePolicy().hasHeightForWidth())
        self.btn_print.setSizePolicy(sizePolicy)
        self.btn_print.setMinimumSize(QSize(0, 45))
        self.btn_print.setFont(font3)
        self.btn_print.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_print.setLayoutDirection(Qt.LeftToRight)
        self.btn_print.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-print.png);")

        self.verticalLayout_14.addWidget(self.btn_print)

        self.btn_logout = QPushButton(self.topMenus)
        self.btn_logout.setObjectName(u"btn_logout")
        sizePolicy.setHeightForWidth(self.btn_logout.sizePolicy().hasHeightForWidth())
        self.btn_logout.setSizePolicy(sizePolicy)
        self.btn_logout.setMinimumSize(QSize(0, 45))
        self.btn_logout.setFont(font3)
        self.btn_logout.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_logout.setLayoutDirection(Qt.LeftToRight)
        self.btn_logout.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-account-logout.png);")

        self.verticalLayout_14.addWidget(self.btn_logout)


        self.verticalLayout_13.addWidget(self.topMenus, 0, Qt.AlignTop)


        self.verticalLayout_7.addWidget(self.contentSettings)


        self.horizontalLayout_4.addWidget(self.extraRightBox)


        self.verticalLayout_6.addWidget(self.content)

        self.bottomBar = QFrame(self.contentBottom)
        self.bottomBar.setObjectName(u"bottomBar")
        self.bottomBar.setMinimumSize(QSize(0, 22))
        self.bottomBar.setMaximumSize(QSize(16777215, 22))
        self.bottomBar.setFrameShape(QFrame.NoFrame)
        self.bottomBar.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.bottomBar)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.creditsLabel = QLabel(self.bottomBar)
        self.creditsLabel.setObjectName(u"creditsLabel")
        self.creditsLabel.setMaximumSize(QSize(16777215, 16))
        self.creditsLabel.setFont(font15)
        self.creditsLabel.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.creditsLabel)

        self.horizontalSpacer_11 = QSpacerItem(95, 19, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_11)

        self.gridLayout_11 = QGridLayout()
        self.gridLayout_11.setObjectName(u"gridLayout_11")
        self.version = QLabel(self.bottomBar)
        self.version.setObjectName(u"version")
        self.version.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_11.addWidget(self.version, 0, 0, 1, 1)

        self.label_14 = QLabel(self.bottomBar)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_11.addWidget(self.label_14, 0, 1, 1, 1)

        self.version_6 = QLabel(self.bottomBar)
        self.version_6.setObjectName(u"version_6")
        self.version_6.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_11.addWidget(self.version_6, 0, 2, 1, 1)


        self.horizontalLayout_5.addLayout(self.gridLayout_11)

        self.horizontalSpacer_35 = QSpacerItem(94, 19, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_35)

        self.gridLayout_14 = QGridLayout()
        self.gridLayout_14.setObjectName(u"gridLayout_14")
        self.version_2 = QLabel(self.bottomBar)
        self.version_2.setObjectName(u"version_2")
        self.version_2.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_14.addWidget(self.version_2, 0, 0, 1, 1)

        self.label_13 = QLabel(self.bottomBar)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_14.addWidget(self.label_13, 0, 1, 1, 1)

        self.version_7 = QLabel(self.bottomBar)
        self.version_7.setObjectName(u"version_7")
        self.version_7.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.gridLayout_14.addWidget(self.version_7, 0, 2, 1, 1)


        self.horizontalLayout_5.addLayout(self.gridLayout_14)

        self.horizontalSpacer_36 = QSpacerItem(95, 19, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_36)

        self.version_3 = QLabel(self.bottomBar)
        self.version_3.setObjectName(u"version_3")
        self.version_3.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.version_3)

        self.frame_size_grip = QFrame(self.bottomBar)
        self.frame_size_grip.setObjectName(u"frame_size_grip")
        self.frame_size_grip.setMinimumSize(QSize(20, 0))
        self.frame_size_grip.setMaximumSize(QSize(20, 16777215))
        self.frame_size_grip.setFrameShape(QFrame.NoFrame)
        self.frame_size_grip.setFrameShadow(QFrame.Raised)

        self.horizontalLayout_5.addWidget(self.frame_size_grip)


        self.verticalLayout_6.addWidget(self.bottomBar)


        self.verticalLayout_2.addWidget(self.contentBottom)


        self.appLayout.addWidget(self.contentBox)


        self.appMargins.addWidget(self.bgApp)

        MainWindow.setCentralWidget(self.styleSheet)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(5)
        self.tab_widget_edit.setCurrentIndex(0)
        self.TabWidget_HandMode_2.setCurrentIndex(0)
        self.tabWidget.setCurrentIndex(0)
        self.tabWidget_2.setCurrentIndex(0)
        self.tabWidget_3.setCurrentIndex(0)
        self.tabWidget_4.setCurrentIndex(0)
        self.tabWidget_5.setCurrentIndex(2)
        self.tabWidget_6.setCurrentIndex(3)
        self.TabWidget_HandMode.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
#if QT_CONFIG(tooltip)
        MainWindow.setToolTip(QCoreApplication.translate("MainWindow", u"Preview fully", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.topLogo.setToolTip(QCoreApplication.translate("MainWindow", u"Official V0.0.1 Logo", None))
#endif // QT_CONFIG(tooltip)
        self.titleLeftApp.setText(QCoreApplication.translate("MainWindow", u"PyDracula", None))
        self.titleLeftDescription.setText(QCoreApplication.translate("MainWindow", u"Modern GUI / Flat Style", None))
#if QT_CONFIG(tooltip)
        self.toggleButton.setToolTip(QCoreApplication.translate("MainWindow", u"        Click to Expand", None))
#endif // QT_CONFIG(tooltip)
        self.toggleButton.setText(QCoreApplication.translate("MainWindow", u"Hide", None))
#if QT_CONFIG(tooltip)
        self.btn_ssl_generate.setToolTip(QCoreApplication.translate("MainWindow", u"        Avatar based Sinhala Sign Language Generator", None))
#endif // QT_CONFIG(tooltip)
        self.btn_ssl_generate.setText(QCoreApplication.translate("MainWindow", u"SSL Generator", None))
#if QT_CONFIG(tooltip)
        self.btn_hamnosys.setToolTip(QCoreApplication.translate("MainWindow", u"        Add New Signs to Database with Hamnosys", None))
#endif // QT_CONFIG(tooltip)
        self.btn_hamnosys.setText(QCoreApplication.translate("MainWindow", u"Hamnosys Service ", None))
#if QT_CONFIG(tooltip)
        self.btn_editDB.setToolTip(QCoreApplication.translate("MainWindow", u"        Edit My Dataset", None))
#endif // QT_CONFIG(tooltip)
        self.btn_editDB.setText(QCoreApplication.translate("MainWindow", u"Edit Database", None))
#if QT_CONFIG(tooltip)
        self.btn_learn.setToolTip(QCoreApplication.translate("MainWindow", u"        Sinhala Sign Language Learning platform", None))
#endif // QT_CONFIG(tooltip)
        self.btn_learn.setText(QCoreApplication.translate("MainWindow", u"SSL Learn", None))
#if QT_CONFIG(tooltip)
        self.btn_translate.setToolTip(QCoreApplication.translate("MainWindow", u"        Sinhala Sign Language Translator", None))
#endif // QT_CONFIG(tooltip)
        self.btn_translate.setText(QCoreApplication.translate("MainWindow", u"SSL Translator", None))
#if QT_CONFIG(tooltip)
        self.toggleLeftBox.setToolTip(QCoreApplication.translate("MainWindow", u"       click for settings", None))
#endif // QT_CONFIG(tooltip)
        self.toggleLeftBox.setText(QCoreApplication.translate("MainWindow", u"Left Box", None))
        self.extraLabel.setText(QCoreApplication.translate("MainWindow", u"Left Box", None))
#if QT_CONFIG(tooltip)
        self.extraCloseColumnBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Close left box", None))
#endif // QT_CONFIG(tooltip)
        self.extraCloseColumnBtn.setText("")
        self.btn_share.setText(QCoreApplication.translate("MainWindow", u"Share", None))
        self.btn_adjustments.setText(QCoreApplication.translate("MainWindow", u"Adjustments", None))
        self.btn_more.setText(QCoreApplication.translate("MainWindow", u"More", None))
        self.textEdit.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p align=\"center\" style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt; font-weight:600; color:#ff79c6;\">PyDracula</span></p>\n"
"<p align=\"center\" style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt; color:#ffffff;\">An interface created using Python and PySide (support for PyQt), and with colors based on the Dracula theme"
                        " created by Zeno Rocha.</span></p>\n"
"<p align=\"center\" style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt; color:#ffffff;\">MIT License</span></p>\n"
"<p align=\"center\" style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:10pt; color:#bd93f9;\">Created by: Wanderson M. Pimenta</span></p>\n"
"<p align=\"center\" style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt; font-weight:600; color:#ff79c6;\">Convert UI</span></p>\n"
"<p align=\"center\" style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" color:#ffffff;\">pyside6-uic main.ui &gt; ui_main.py</span></p>\n"
"<p align=\"center\" style=\" margin-top:12px; margin-bottom:12px; margin-left:0px"
                        "; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:12pt; font-weight:600; color:#ff79c6;\">Convert QRC</span></p>\n"
"<p align=\"center\" style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" color:#ffffff;\">pyside6-rcc resources.qrc -o resources_rc.py</span></p></body></html>", None))
        self.titleRightInfo.setText("")
#if QT_CONFIG(tooltip)
        self.settingsTopBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Settings", None))
#endif // QT_CONFIG(tooltip)
        self.settingsTopBtn.setText("")
#if QT_CONFIG(tooltip)
        self.minimizeAppBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Minimize", None))
#endif // QT_CONFIG(tooltip)
        self.minimizeAppBtn.setText("")
#if QT_CONFIG(tooltip)
        self.maximizeRestoreAppBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Maximize", None))
#endif // QT_CONFIG(tooltip)
        self.maximizeRestoreAppBtn.setText("")
#if QT_CONFIG(tooltip)
        self.closeAppBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Close", None))
#endif // QT_CONFIG(tooltip)
        self.closeAppBtn.setText("")
        self.avail_mics.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Select the Microphone...", None))
#if QT_CONFIG(tooltip)
        self.pb_play.setToolTip(QCoreApplication.translate("MainWindow", u"Start Generation", None))
#endif // QT_CONFIG(tooltip)
        self.pb_play.setText(QCoreApplication.translate("MainWindow", u"  Start", None))
#if QT_CONFIG(tooltip)
        self.pb_pause.setToolTip(QCoreApplication.translate("MainWindow", u"Stop Generation", None))
#endif // QT_CONFIG(tooltip)
        self.pb_pause.setText(QCoreApplication.translate("MainWindow", u"  Stop", None))
#if QT_CONFIG(tooltip)
        self.frame_15.setToolTip(QCoreApplication.translate("MainWindow", u"Audio Vizualizer", None))
#endif // QT_CONFIG(tooltip)
        self.label_67.setText("")
        self.label_68.setText(QCoreApplication.translate("MainWindow", u"Manual Text to Sign", None))
#if QT_CONFIG(tooltip)
        self.pb_copy_3.setToolTip(QCoreApplication.translate("MainWindow", u"Paste", None))
#endif // QT_CONFIG(tooltip)
        self.pb_copy_3.setText("")
#if QT_CONFIG(tooltip)
        self.pb_save_3.setToolTip(QCoreApplication.translate("MainWindow", u"Open File", None))
#endif // QT_CONFIG(tooltip)
        self.pb_save_3.setText("")
#if QT_CONFIG(tooltip)
        self.pte_mynote_2.setToolTip(QCoreApplication.translate("MainWindow", u"Enter your Sinhala Text that need to be generated using avatar", None))
#endif // QT_CONFIG(tooltip)
        self.pte_mynote_2.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Enter the Text...", None))
#if QT_CONFIG(tooltip)
        self.pb_play_2.setToolTip(QCoreApplication.translate("MainWindow", u"Play Manullay entered text", None))
#endif // QT_CONFIG(tooltip)
        self.pb_play_2.setText(QCoreApplication.translate("MainWindow", u"  Play The Text", None))
        self.label_56.setText("")
        self.label_66.setText(QCoreApplication.translate("MainWindow", u"Speech to Text ", None))
#if QT_CONFIG(tooltip)
        self.pb_copy_2.setToolTip(QCoreApplication.translate("MainWindow", u"Copy Text", None))
#endif // QT_CONFIG(tooltip)
        self.pb_copy_2.setText("")
#if QT_CONFIG(tooltip)
        self.pb_save_2.setToolTip(QCoreApplication.translate("MainWindow", u"Save Text", None))
#endif // QT_CONFIG(tooltip)
        self.pb_save_2.setText("")
#if QT_CONFIG(tooltip)
        self.recognizetext.setToolTip(QCoreApplication.translate("MainWindow", u"Recognized Text", None))
#endif // QT_CONFIG(tooltip)
        self.recognizetext.setText("")
        self.label_53.setText("")
        self.label_22.setText(QCoreApplication.translate("MainWindow", u"Manual Hamnosys Tool", None))
#if QT_CONFIG(tooltip)
        self.pb_manual_open.setToolTip(QCoreApplication.translate("MainWindow", u"Open Manual Hamnosys Tool", None))
#endif // QT_CONFIG(tooltip)
        self.pb_manual_open.setText("")
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"This will provide you end to end guidence to select each hamnosys component and get the exact hamnosys sequence for your signs. You can use that Hamnosys sequence to update your dataset.", None))
        self.label_54.setText("")
        self.label_24.setText(QCoreApplication.translate("MainWindow", u"Automatic Hamnosys Tool", None))
#if QT_CONFIG(tooltip)
        self.pb_auto_open.setToolTip(QCoreApplication.translate("MainWindow", u"Open Automatic Hamnosys Tool", None))
#endif // QT_CONFIG(tooltip)
        self.pb_auto_open.setText("")
        self.label_23.setText(QCoreApplication.translate("MainWindow", u"This is an automatic Hamnosys componenets deetecting tool specially built for static signs.You can use that Hamnosys sequence to update your dataset.", None))
        self.label_48.setText("")
        self.label_49.setText(QCoreApplication.translate("MainWindow", u"Do You Know ?", None))
#if QT_CONFIG(tooltip)
        self.pb_pdf.setToolTip(QCoreApplication.translate("MainWindow", u"Open Hamnosys User Manual", None))
#endif // QT_CONFIG(tooltip)
        self.pb_pdf.setText("")
        self.tips.setText("")
        self.label_50.setText("")
        self.label_51.setText(QCoreApplication.translate("MainWindow", u"Hamnosys Notations", None))
        self.label_52.setText("")
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"Hamnosys to Sigml Converter", None))
#if QT_CONFIG(tooltip)
        self.pb_converteropen.setToolTip(QCoreApplication.translate("MainWindow", u"Open Hamnosys to Sigml Converter", None))
#endif // QT_CONFIG(tooltip)
        self.pb_converteropen.setText("")
        self.label_4.setText("")
        self.lineEdit_2.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search...", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Name :", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Sigml :", None))
        self.pb_edit.setText(QCoreApplication.translate("MainWindow", u"Confirm and Update", None))
        self.tab_widget_edit.setTabText(self.tab_widget_edit.indexOf(self.tab), QCoreApplication.translate("MainWindow", u"Edit ", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"*This will permemamtly delete the selected sign from the database", None))
        self.pb_confirm_delete.setText(QCoreApplication.translate("MainWindow", u"Confirm and Delete", None))
        self.tab_widget_edit.setTabText(self.tab_widget_edit.indexOf(self.tab_2), QCoreApplication.translate("MainWindow", u"Delete", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"000", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Total SSL Signs", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Sign Name:", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Sigml:", None))
        self.label_10.setText("")
        self.pb_alp.setText(QCoreApplication.translate("MainWindow", u"Sinhala Alphebet", None))
        self.pb_num.setText(QCoreApplication.translate("MainWindow", u"Numbers", None))
        self.pb_wea.setText(QCoreApplication.translate("MainWindow", u"Weather", None))
        self.pb_eng.setText(QCoreApplication.translate("MainWindow", u"English Alphebet", None))
        self.pb_cit.setText(QCoreApplication.translate("MainWindow", u"Cities", None))
        self.pb_place.setText(QCoreApplication.translate("MainWindow", u"Places", None))
        self.pb_verb.setText(QCoreApplication.translate("MainWindow", u"Verbs", None))
        self.pb_noun.setText(QCoreApplication.translate("MainWindow", u"Nouns", None))
        self.pb_person.setText(QCoreApplication.translate("MainWindow", u"Person", None))
        self.pb_vrb_3.setText(QCoreApplication.translate("MainWindow", u"Category III", None))
        self.label_55.setText("")
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"Sawan Note Pad", None))
#if QT_CONFIG(tooltip)
        self.pb_copy.setToolTip(QCoreApplication.translate("MainWindow", u"Copy Note", None))
#endif // QT_CONFIG(tooltip)
        self.pb_copy.setText("")
#if QT_CONFIG(tooltip)
        self.pb_save.setToolTip(QCoreApplication.translate("MainWindow", u"Save Note", None))
#endif // QT_CONFIG(tooltip)
        self.pb_save.setText("")
        self.pte_mynote.setPlaceholderText(QCoreApplication.translate("MainWindow", u"My Notes...", None))
        self.pb_cit_2.setText(QCoreApplication.translate("MainWindow", u"Sports", None))
        self.pb_rel.setText(QCoreApplication.translate("MainWindow", u"Religious", None))
        self.pb_vrb_7.setText(QCoreApplication.translate("MainWindow", u"Category I", None))
        self.pb_vrb_8.setText(QCoreApplication.translate("MainWindow", u"Category II", None))
        self.pb_vrb_9.setText(QCoreApplication.translate("MainWindow", u"Category III", None))
        self.upload_status_2.setText("")
#if QT_CONFIG(tooltip)
        self.pb_upload_4.setToolTip(QCoreApplication.translate("MainWindow", u"Convert the givem Hamnosys", None))
#endif // QT_CONFIG(tooltip)
        self.pb_upload_4.setText(QCoreApplication.translate("MainWindow", u"Upload Image", None))
        self.TabWidget_HandMode_2.setTabText(self.TabWidget_HandMode_2.indexOf(self.singlehand_2), QCoreApplication.translate("MainWindow", u"Single Handed Signs", None))
#if QT_CONFIG(tooltip)
        self.pb_upload_5.setToolTip(QCoreApplication.translate("MainWindow", u"Convert the givem Hamnosys", None))
#endif // QT_CONFIG(tooltip)
        self.pb_upload_5.setText(QCoreApplication.translate("MainWindow", u"Upload Image", None))
        self.TabWidget_HandMode_2.setTabText(self.TabWidget_HandMode_2.indexOf(self.bothhands_2), QCoreApplication.translate("MainWindow", u"Both Handed Signs", None))
        self.label_63.setText("")
        self.label_64.setText(QCoreApplication.translate("MainWindow", u"Recognition Info", None))
        self.label_20.setText(QCoreApplication.translate("MainWindow", u"Sign Name:", None))
        self.le_autohamno_name_2.setText(QCoreApplication.translate("MainWindow", u"<name>", None))
        self.label_59.setText("")
        self.label_60.setText(QCoreApplication.translate("MainWindow", u"Recognition Results", None))
#if QT_CONFIG(tooltip)
        self.image_fullView_2.setToolTip(QCoreApplication.translate("MainWindow", u"Preview fully", None))
#endif // QT_CONFIG(tooltip)
        self.image_fullView_2.setText("")
#if QT_CONFIG(tooltip)
        self.pb_copy_9.setToolTip(QCoreApplication.translate("MainWindow", u"Copy Text", None))
#endif // QT_CONFIG(tooltip)
        self.pb_copy_9.setText("")
#if QT_CONFIG(tooltip)
        self.pb_save_9.setToolTip(QCoreApplication.translate("MainWindow", u"Save Sigml", None))
#endif // QT_CONFIG(tooltip)
        self.pb_save_9.setText("")
        self.detected_image_2.setText("")
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"Hamnosys Form:", None))
#if QT_CONFIG(tooltip)
        self.hamnoLineEdit_3.setToolTip(QCoreApplication.translate("MainWindow", u"Hamnosys Notation", None))
#endif // QT_CONFIG(tooltip)
        self.hamnoLineEdit_3.setText("")
        self.pb_view_sigml_3.setText(QCoreApplication.translate("MainWindow", u" View SIGML", None))
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"Confidence : ", None))
#if QT_CONFIG(tooltip)
        self.pb_autodetct_2.setToolTip(QCoreApplication.translate("MainWindow", u"Convert the givem Hamnosys", None))
#endif // QT_CONFIG(tooltip)
        self.pb_autodetct_2.setText(QCoreApplication.translate("MainWindow", u"Detect Hamnosys", None))
        self.hs_s_7.setText("")
        self.hs_s_1.setText("")
        self.hs_s_9.setText("")
        self.hs_s_10.setText("")
        self.hs_s_3.setText("")
        self.hs_s_8.setText("")
        self.hs_s_12.setText("")
        self.hs_s_5.setText("")
        self.hs_s_4.setText("")
        self.hs_s_11.setText("")
        self.hs_s_2.setText("")
        self.hs_s_6.setText("")
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.tab_5), QCoreApplication.translate("MainWindow", u"Shape", None))
        self.hs_m_1.setText("")
        self.hs_m_18.setText("")
        self.hs_m_5.setText("")
        self.hs_m_6.setText("")
        self.hs_m_14.setText("")
        self.hs_m_3.setText("")
        self.hs_m_16.setText("")
        self.hs_m_4.setText("")
        self.hs_m_11.setText("")
        self.hs_m_2.setText("")
        self.hs_m_13.setText("")
        self.hs_m_12.setText("")
        self.hs_m_9.setText("")
        self.hs_m_7.setText("")
        self.hs_m_8.setText("")
        self.hs_m_10.setText("")
        self.hs_m_15.setText("")
        self.hs_m_17.setText("")
        self.hs_m_19.setText("")
        self.hs_m_20.setText("")
        self.hs_m_21.setText("")
        self.hs_m_22.setText("")
        self.hs_m_23.setText("")
        self.hs_m_24.setText("")
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.tab_6), QCoreApplication.translate("MainWindow", u"Modified", None))
        self.hs_o_22.setText("")
        self.hs_o_12.setText("")
        self.hs_o_14.setText("")
        self.hs_o_23.setText("")
        self.hs_o_5.setText("")
        self.hs_o_3.setText("")
        self.hs_o_1.setText("")
        self.hs_o_19.setText("")
        self.hs_o_15.setText("")
        self.hs_o_4.setText("")
        self.hs_o_7.setText("")
        self.hs_o_13.setText("")
        self.hs_o_6.setText("")
        self.hs_o_8.setText("")
        self.hs_o_10.setText("")
        self.hs_o_18.setText("")
        self.hs_o_11.setText("")
        self.hs_o_9.setText("")
        self.hs_o_24.setText("")
        self.hs_o_21.setText("")
        self.hs_o_20.setText("")
        self.hs_o_17.setText("")
        self.hs_o_16.setText("")
        self.hs_o_2.setText("")
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.tab_18), QCoreApplication.translate("MainWindow", u"Others", None))
        self.hs_f_8.setText("")
        self.hs_f_1.setText("")
        self.hs_f_9.setText("")
        self.hs_f_5.setText("")
        self.hs_f_13.setText("")
        self.hs_f_18.setText("")
        self.hs_f_10.setText("")
        self.hs_f_4.setText("")
        self.hs_f_7.setText("")
        self.hs_f_3.setText("")
        self.hs_f_6.setText("")
        self.hs_f_11.setText("")
        self.hs_f_17.setText("")
        self.hs_f_12.setText("")
        self.hs_f_16.setText("")
        self.hs_f_2.setText("")
        self.hs_f_15.setText("")
        self.hs_f_14.setText("")
        self.hs_f_19.setText("")
        self.tabWidget_2.setTabText(self.tabWidget_2.indexOf(self.tab_4), QCoreApplication.translate("MainWindow", u"Finger", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.widget), QCoreApplication.translate("MainWindow", u"Hand Shape", None))
        self.po_1.setText("")
        self.po_2.setText("")
        self.po_3.setText("")
        self.po_4.setText("")
        self.po_5.setText("")
        self.po_6.setText("")
        self.po_7.setText("")
        self.po_8.setText("")
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_21), QCoreApplication.translate("MainWindow", u"Hand Orienation", None))
        self.lctn_3.setText("")
        self.lctn_6.setText("")
        self.lctn_12.setText("")
        self.lctn_5.setText("")
        self.lctn_7.setText("")
        self.lctn_1.setText("")
        self.lctn_2.setText("")
        self.lctn_8.setText("")
        self.lctn_11.setText("")
        self.lctn_4.setText("")
        self.lctn_9.setText("")
        self.lctn_10.setText("")
        self.lctn_13.setText("")
        self.lctn_14.setText("")
        self.lctn_15.setText("")
        self.lctn_16.setText("")
        self.lctn_17.setText("")
        self.lctn_18.setText("")
        self.tabWidget_4.setTabText(self.tabWidget_4.indexOf(self.tab_9), QCoreApplication.translate("MainWindow", u"Page 1", None))
        self.lctn_21.setText("")
        self.lctn_24.setText("")
        self.lctn_30.setText("")
        self.lctn_23.setText("")
        self.lctn_25.setText("")
        self.lctn_19.setText("")
        self.lctn_20.setText("")
        self.lctn_26.setText("")
        self.lctn_29.setText("")
        self.lctn_22.setText("")
        self.lctn_27.setText("")
        self.lctn_28.setText("")
        self.lctn_31.setText("")
        self.lctn_32.setText("")
        self.lctn_33.setText("")
        self.lctn_34.setText("")
        self.lctn_35.setText("")
        self.lctn_36.setText("")
        self.tabWidget_4.setTabText(self.tabWidget_4.indexOf(self.tab_10), QCoreApplication.translate("MainWindow", u"Page 2", None))
        self.lctn_39.setText("")
        self.lctn_42.setText("")
        self.lctn_48.setText("")
        self.lctn_41.setText("")
        self.lctn_43.setText("")
        self.lctn_37.setText("")
        self.lctn_38.setText("")
        self.lctn_44.setText("")
        self.lctn_47.setText("")
        self.lctn_40.setText("")
        self.lctn_45.setText("")
        self.lctn_46.setText("")
        self.lctn_49.setText("")
        self.lctn_50.setText("")
        self.lctn_51.setText("")
        self.lctn_52.setText("")
        self.lctn_53.setText("")
        self.lctn_54.setText("")
        self.tabWidget_4.setTabText(self.tabWidget_4.indexOf(self.tab_11), QCoreApplication.translate("MainWindow", u"Page 3", None))
        self.tabWidget_3.setTabText(self.tabWidget_3.indexOf(self.tab_7), QCoreApplication.translate("MainWindow", u"Location", None))
        self.lct_m_3.setText("")
        self.lct_m_1.setText("")
        self.lct_m_4.setText("")
        self.lct_m_2.setText("")
        self.lct_m_5.setText("")
        self.lct_m_6.setText("")
        self.tabWidget_3.setTabText(self.tabWidget_3.indexOf(self.tab_8), QCoreApplication.translate("MainWindow", u"Modify", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab1), QCoreApplication.translate("MainWindow", u"Location", None))
        self.rb_mv_type_6.setText("")
        self.rb_mv_type_2.setText("")
        self.rb_mv_type_3.setText("")
        self.rb_mv_type_4.setText("")
        self.rb_mv_type_1.setText("")
        self.rb_mv_type_5.setText("")
        self.rb_mv_type_7.setText("")
        self.rb_mv_type_8.setText("")
        self.rb_mv_type_9.setText("")
        self.tabWidget_5.setTabText(self.tabWidget_5.indexOf(self.tab_19), QCoreApplication.translate("MainWindow", u"Movement Type", None))
        self.rb_move_3.setText("")
        self.rb_move_6.setText("")
        self.rb_move_12.setText("")
        self.rb_move_5.setText("")
        self.rb_move_7.setText("")
        self.rb_move_1.setText("")
        self.rb_move_2.setText("")
        self.rb_move_8.setText("")
        self.rb_move_11.setText("")
        self.rb_move_4.setText("")
        self.rb_move_9.setText("")
        self.rb_move_10.setText("")
        self.rb_move_13.setText("")
        self.rb_move_14.setText("")
        self.rb_move_15.setText("")
        self.rb_move_16.setText("")
        self.rb_move_17.setText("")
        self.rb_move_18.setText("")
        self.tabWidget_5.setTabText(self.tabWidget_5.indexOf(self.tab_12), QCoreApplication.translate("MainWindow", u"Possible Movements", None))
        self.rb_mod_2.setText("")
        self.rb_mod_1.setText("")
        self.rb_mod_3.setText("")
        self.tabWidget_5.setTabText(self.tabWidget_5.indexOf(self.tab_16), QCoreApplication.translate("MainWindow", u"Modifier", None))
        self.rb_double_direct_1.setText("")
        self.rb_double_direct_4.setText("")
        self.rb_double_direct_3.setText("")
        self.rb_double_direct_2.setText("")
        self.rb_double_direct_5.setText("")
        self.tabWidget_6.setTabText(self.tabWidget_6.indexOf(self.tab_14), QCoreApplication.translate("MainWindow", u"Double Directions", None))
        self.rb_angle_bounds_6.setText("")
        self.rb_angle_bounds_4.setText("")
        self.rb_angle_bounds_5.setText("")
        self.rb_angle_bounds_1.setText("")
        self.rb_angle_bounds_3.setText("")
        self.rb_angle_bounds_2.setText("")
        self.rb_angle_bounds_7.setText("")
        self.rb_angle_bounds_8.setText("")
        self.rb_angle_bounds_9.setText("")
        self.tabWidget_6.setTabText(self.tabWidget_6.indexOf(self.tab_15), QCoreApplication.translate("MainWindow", u"Angle Bound I", None))
        self.rb_angle_bounds_23.setText("")
        self.rb_angle_bounds_25.setText("")
        self.rb_angle_bounds_26.setText("")
        self.rb_angle_bounds_28.setText("")
        self.rb_angle_bounds_24.setText("")
        self.rb_angle_bounds_22.setText("")
        self.rb_angle_bounds_20.setText("")
        self.rb_angle_bounds_27.setText("")
        self.rb_angle_bounds_21.setText("")
        self.tabWidget_6.setTabText(self.tabWidget_6.indexOf(self.tab_17), QCoreApplication.translate("MainWindow", u"Angle Bounb II", None))
        self.rb_modality_1.setText("")
        self.rb_modality_2.setText("")
        self.rb_modality_3.setText("")
        self.rb_modality_4.setText("")
        self.rb_modality_5.setText("")
        self.rb_modality_6.setText("")
        self.tabWidget_6.setTabText(self.tabWidget_6.indexOf(self.tab_20), QCoreApplication.translate("MainWindow", u"Modality", None))
        self.rb_repeatition_3.setText("")
        self.rb_repeatition_5.setText("")
        self.rb_repeatition_2.setText("")
        self.rb_repeatition_6.setText("")
        self.rb_repeatition_1.setText("")
        self.rb_repeatition_4.setText("")
        self.rb_repeatition_7.setText("")
        self.rb_repeatition_8.setText("")
        self.tabWidget_6.setTabText(self.tabWidget_6.indexOf(self.tab_211), QCoreApplication.translate("MainWindow", u"Repetions", None))
        self.tabWidget_6.setTabText(self.tabWidget_6.indexOf(self.tab_22), QCoreApplication.translate("MainWindow", u"Others", None))
        self.tabWidget_5.setTabText(self.tabWidget_5.indexOf(self.tab_13), QCoreApplication.translate("MainWindow", u"Others", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("MainWindow", u"Movement", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Select the gesture and press 'Next'", None))
        self.progressBar.setFormat("")
        self.pb_prev.setText(QCoreApplication.translate("MainWindow", u"&Previous", None))
        self.pb_Next.setText(QCoreApplication.translate("MainWindow", u"&Next", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"&Finish", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Hamnosys Form:", None))
#if QT_CONFIG(tooltip)
        self.hamnoLineEdit.setToolTip(QCoreApplication.translate("MainWindow", u"Hamnosys Notation", None))
#endif // QT_CONFIG(tooltip)
        self.hamnoLineEdit.setText("")
        self.pb_view_sigml.setText(QCoreApplication.translate("MainWindow", u" View SIGML", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Sign Name :", None))
        self.labelBoxBlenderInstalation.setText(QCoreApplication.translate("MainWindow", u"FILE BOX", None))
        self.lineEdit.setText("")
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Type here", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Open", None))
        self.labelVersion_3.setText(QCoreApplication.translate("MainWindow", u"Label description", None))
        self.checkBox.setText(QCoreApplication.translate("MainWindow", u"CheckBox", None))
        self.radioButton.setText(QCoreApplication.translate("MainWindow", u"RadioButton", None))
        self.comboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"Test 1", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"Test 2", None))
        self.comboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"Test 3", None))

        self.commandLinkButton.setText(QCoreApplication.translate("MainWindow", u"Link Button", None))
        self.commandLinkButton.setDescription(QCoreApplication.translate("MainWindow", u"Link description", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"0", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"1", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"2", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"3", None));
        ___qtablewidgetitem4 = self.tableWidget.verticalHeaderItem(0)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem5 = self.tableWidget.verticalHeaderItem(1)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem6 = self.tableWidget.verticalHeaderItem(2)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem7 = self.tableWidget.verticalHeaderItem(3)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem8 = self.tableWidget.verticalHeaderItem(4)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem9 = self.tableWidget.verticalHeaderItem(5)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem10 = self.tableWidget.verticalHeaderItem(6)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem11 = self.tableWidget.verticalHeaderItem(7)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem12 = self.tableWidget.verticalHeaderItem(8)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem13 = self.tableWidget.verticalHeaderItem(9)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem14 = self.tableWidget.verticalHeaderItem(10)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem15 = self.tableWidget.verticalHeaderItem(11)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem16 = self.tableWidget.verticalHeaderItem(12)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem17 = self.tableWidget.verticalHeaderItem(13)
        ___qtablewidgetitem17.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem18 = self.tableWidget.verticalHeaderItem(14)
        ___qtablewidgetitem18.setText(QCoreApplication.translate("MainWindow", u"New Row", None));
        ___qtablewidgetitem19 = self.tableWidget.verticalHeaderItem(15)
        ___qtablewidgetitem19.setText(QCoreApplication.translate("MainWindow", u"New Row", None));

        __sortingEnabled = self.tableWidget.isSortingEnabled()
        self.tableWidget.setSortingEnabled(False)
        ___qtablewidgetitem20 = self.tableWidget.item(0, 0)
        ___qtablewidgetitem20.setText(QCoreApplication.translate("MainWindow", u"Test", None));
        ___qtablewidgetitem21 = self.tableWidget.item(0, 1)
        ___qtablewidgetitem21.setText(QCoreApplication.translate("MainWindow", u"Text", None));
        ___qtablewidgetitem22 = self.tableWidget.item(0, 2)
        ___qtablewidgetitem22.setText(QCoreApplication.translate("MainWindow", u"Cell", None));
        ___qtablewidgetitem23 = self.tableWidget.item(0, 3)
        ___qtablewidgetitem23.setText(QCoreApplication.translate("MainWindow", u"Line", None));
        self.tableWidget.setSortingEnabled(__sortingEnabled)

        self.label_46.setText("")
        self.label_47.setText(QCoreApplication.translate("MainWindow", u"Hamnosys", None))
#if QT_CONFIG(tooltip)
        self.paste_hamnosys.setToolTip(QCoreApplication.translate("MainWindow", u"Paste", None))
#endif // QT_CONFIG(tooltip)
        self.paste_hamnosys.setText("")
#if QT_CONFIG(tooltip)
        self.open_hamnosys.setToolTip(QCoreApplication.translate("MainWindow", u"Open File", None))
#endif // QT_CONFIG(tooltip)
        self.open_hamnosys.setText("")
#if QT_CONFIG(tooltip)
        self.pte_hamnosys.setToolTip(QCoreApplication.translate("MainWindow", u"Enter your Sinhala Text that need to be generated using avatar", None))
#endif // QT_CONFIG(tooltip)
        self.pte_hamnosys.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Enter the Hamnosys...", None))
        self.label_45.setText("")
        self.label_41.setText(QCoreApplication.translate("MainWindow", u"Sigml", None))
#if QT_CONFIG(tooltip)
        self.pb_copy_5.setToolTip(QCoreApplication.translate("MainWindow", u"Copy Text", None))
#endif // QT_CONFIG(tooltip)
        self.pb_copy_5.setText("")
#if QT_CONFIG(tooltip)
        self.pb_save_5.setToolTip(QCoreApplication.translate("MainWindow", u"Save Sigml", None))
#endif // QT_CONFIG(tooltip)
        self.pb_save_5.setText("")
#if QT_CONFIG(tooltip)
        self.pb_convert.setToolTip(QCoreApplication.translate("MainWindow", u"Convert the givem Hamnosys", None))
#endif // QT_CONFIG(tooltip)
        self.pb_convert.setText(QCoreApplication.translate("MainWindow", u"Convert to Sigml", None))
#if QT_CONFIG(tooltip)
        self.pb_play_with_avatar.setToolTip(QCoreApplication.translate("MainWindow", u"Convert the givem Hamnosys", None))
#endif // QT_CONFIG(tooltip)
        self.pb_play_with_avatar.setText(QCoreApplication.translate("MainWindow", u"Play with Avatar", None))
#if QT_CONFIG(tooltip)
        self.pb_add_SignDataset.setToolTip(QCoreApplication.translate("MainWindow", u"Convert the givem Hamnosys", None))
#endif // QT_CONFIG(tooltip)
        self.pb_add_SignDataset.setText(QCoreApplication.translate("MainWindow", u" Add to Database", None))
        self.upload_status.setText("")
#if QT_CONFIG(tooltip)
        self.pb_upload_2.setToolTip(QCoreApplication.translate("MainWindow", u"Convert the givem Hamnosys", None))
#endif // QT_CONFIG(tooltip)
        self.pb_upload_2.setText(QCoreApplication.translate("MainWindow", u"Upload Image", None))
        self.TabWidget_HandMode.setTabText(self.TabWidget_HandMode.indexOf(self.singlehand), QCoreApplication.translate("MainWindow", u"Single Handed Signs", None))
#if QT_CONFIG(tooltip)
        self.pb_upload_3.setToolTip(QCoreApplication.translate("MainWindow", u"Convert the givem Hamnosys", None))
#endif // QT_CONFIG(tooltip)
        self.pb_upload_3.setText(QCoreApplication.translate("MainWindow", u"Upload Image", None))
        self.TabWidget_HandMode.setTabText(self.TabWidget_HandMode.indexOf(self.bothhands), QCoreApplication.translate("MainWindow", u"Both Handed Signs", None))
        self.label_61.setText("")
        self.label_62.setText(QCoreApplication.translate("MainWindow", u"Recognition Info", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"Sign Name:", None))
        self.le_autohamno_name.setText(QCoreApplication.translate("MainWindow", u"<name>", None))
        self.label_57.setText("")
        self.label_58.setText(QCoreApplication.translate("MainWindow", u"Recognition Results", None))
#if QT_CONFIG(tooltip)
        self.image_fullView.setToolTip(QCoreApplication.translate("MainWindow", u"Preview fully", None))
#endif // QT_CONFIG(tooltip)
        self.image_fullView.setText("")
#if QT_CONFIG(tooltip)
        self.pb_copy_6.setToolTip(QCoreApplication.translate("MainWindow", u"Copy Text", None))
#endif // QT_CONFIG(tooltip)
        self.pb_copy_6.setText("")
#if QT_CONFIG(tooltip)
        self.pb_save_6.setToolTip(QCoreApplication.translate("MainWindow", u"Save Sigml", None))
#endif // QT_CONFIG(tooltip)
        self.pb_save_6.setText("")
        self.detected_image.setText("")
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"Hamnosys Form:", None))
#if QT_CONFIG(tooltip)
        self.hamnoLineEdit_2.setToolTip(QCoreApplication.translate("MainWindow", u"Hamnosys Notation", None))
#endif // QT_CONFIG(tooltip)
        self.hamnoLineEdit_2.setText("")
        self.pb_view_sigml_2.setText(QCoreApplication.translate("MainWindow", u" View SIGML", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"Confidence : ", None))
#if QT_CONFIG(tooltip)
        self.pb_autodetct.setToolTip(QCoreApplication.translate("MainWindow", u"Convert the givem Hamnosys", None))
#endif // QT_CONFIG(tooltip)
        self.pb_autodetct.setText(QCoreApplication.translate("MainWindow", u"Detect Hamnosys", None))
        self.label_43.setText("")
        self.label_44.setText(QCoreApplication.translate("MainWindow", u"Hamnosys", None))
#if QT_CONFIG(tooltip)
        self.pb_copy_8.setToolTip(QCoreApplication.translate("MainWindow", u"Copy Text", None))
#endif // QT_CONFIG(tooltip)
        self.pb_copy_8.setText("")
#if QT_CONFIG(tooltip)
        self.pb_save_8.setToolTip(QCoreApplication.translate("MainWindow", u"Save Sigml", None))
#endif // QT_CONFIG(tooltip)
        self.pb_save_8.setText("")
        self.tb_hamnosys.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Hamnosysunicode'; font-size:20pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>", None))
        self.label_42.setText("")
        self.label_40.setText(QCoreApplication.translate("MainWindow", u"Sigml", None))
#if QT_CONFIG(tooltip)
        self.pb_copy_7.setToolTip(QCoreApplication.translate("MainWindow", u"Copy Text", None))
#endif // QT_CONFIG(tooltip)
        self.pb_copy_7.setText("")
#if QT_CONFIG(tooltip)
        self.pb_save_7.setToolTip(QCoreApplication.translate("MainWindow", u"Save Sigml", None))
#endif // QT_CONFIG(tooltip)
        self.pb_save_7.setText("")
#if QT_CONFIG(tooltip)
        self.pb_add_to_database_2.setToolTip(QCoreApplication.translate("MainWindow", u"Test with Sawan Avatar", None))
#endif // QT_CONFIG(tooltip)
        self.pb_add_to_database_2.setText(QCoreApplication.translate("MainWindow", u" Test with Avatar", None))
#if QT_CONFIG(tooltip)
        self.pb_add_to_database.setToolTip(QCoreApplication.translate("MainWindow", u"Convert the givem Hamnosys", None))
#endif // QT_CONFIG(tooltip)
        self.pb_add_to_database.setText(QCoreApplication.translate("MainWindow", u" Add to Database", None))
        self.btn_message.setText(QCoreApplication.translate("MainWindow", u"Message", None))
        self.btn_print.setText(QCoreApplication.translate("MainWindow", u"Print", None))
        self.btn_logout.setText(QCoreApplication.translate("MainWindow", u"Logout", None))
#if QT_CONFIG(tooltip)
        self.creditsLabel.setToolTip(QCoreApplication.translate("MainWindow", u"Sawan Devolopment Team From University of Sri jayewardenepura", None))
#endif // QT_CONFIG(tooltip)
        self.creditsLabel.setText(QCoreApplication.translate("MainWindow", u"\u00a9Sawan Dev Team 2023", None))
#if QT_CONFIG(tooltip)
        self.version.setToolTip(QCoreApplication.translate("MainWindow", u"Initial Version", None))
#endif // QT_CONFIG(tooltip)
        self.version.setText(QCoreApplication.translate("MainWindow", u"Up : ", None))
#if QT_CONFIG(tooltip)
        self.label_14.setToolTip(QCoreApplication.translate("MainWindow", u"Initial Version", None))
#endif // QT_CONFIG(tooltip)
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"0.0000", None))
#if QT_CONFIG(tooltip)
        self.version_6.setToolTip(QCoreApplication.translate("MainWindow", u"Initial Version", None))
#endif // QT_CONFIG(tooltip)
        self.version_6.setText(QCoreApplication.translate("MainWindow", u"KB/s", None))
#if QT_CONFIG(tooltip)
        self.version_2.setToolTip(QCoreApplication.translate("MainWindow", u"Initial Version", None))
#endif // QT_CONFIG(tooltip)
        self.version_2.setText(QCoreApplication.translate("MainWindow", u"Down:", None))
#if QT_CONFIG(tooltip)
        self.label_13.setToolTip(QCoreApplication.translate("MainWindow", u"Initial Version", None))
#endif // QT_CONFIG(tooltip)
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"0.0000", None))
#if QT_CONFIG(tooltip)
        self.version_7.setToolTip(QCoreApplication.translate("MainWindow", u"Initial Version", None))
#endif // QT_CONFIG(tooltip)
        self.version_7.setText(QCoreApplication.translate("MainWindow", u"KB/s", None))
#if QT_CONFIG(tooltip)
        self.version_3.setToolTip(QCoreApplication.translate("MainWindow", u"Initial Version", None))
#endif // QT_CONFIG(tooltip)
        self.version_3.setText(QCoreApplication.translate("MainWindow", u"v0.0.1", None))
    # retranslateUi

