import sys
import os
from PySide6.QtCore import (Qt,QCoreApplication)
from PySide6.QtGui import ( QIcon,QPixmap)
from PySide6.QtWidgets import (QApplication,QHeaderView,QMainWindow,QFileDialog)
from learnTool import LearnTool_c
from signGenerate import SignGenerateHandle_C
from editDB import EditDB_c
from AvatarOperations import AvatarOperations_C
from Translator import Translator_C
from avatar_ui import Ui_Avatar_MainWindow
from HamnosysHome import HamnosysHome_c
from Ham2Sig import Ham2Sig_c
from AutoHamnosys import AutoHmano_C
from manualHamno import ManualHamno_C
from PyQt5 import QtWidgets
from PyQt5.QtMultimedia import QAudioDeviceInfo, QAudio, QAudioFormat
from os import environ
from PySide6.QtCore import QTimer
import psutil
import subprocess

# IMPORT / GUI AND MODULES AND WIDGETS
# ///////////////////////////////////////////////////////////////
from modules import *
from widgets import *
os.environ["QT_FONT_DPI"] = "96" # FIX Problem for High DPI and Scale above 100%

# SET AS GLOBAL WIDGETS
# ///////////////////////////////////////////////////////////////
widgets = None
#Avatar_MainWindow =None

tips = ["The Hamburg Sign Language Notation System, or HamNoSys, is a transcription system for all sign languages","Hamnosys was developed in 1985 at the University of Hamburg, Germany","HamNoSys is an alphabet, written using 210 largely iconic characters"]
tips_No = 0

def suppress_qt_warnings():
    environ["QT_DEVICE_PIXEL_RATIO"] = "0"
    environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "1"
    environ["QT_SCREEN_SCALE_FACTORS"] = "1"
    environ["QT_SCALE_FACTOR"] = "1"

class MainWindow(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)

        # SET AS GLOBAL WIDGETS
        # ///////////////////////////////////////////////////////////////
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        global widgets
        widgets = self.ui

        self.Avatar_MainWindow = QtWidgets.QMainWindow()
        self.ui2 = Ui_Avatar_MainWindow()
        self.ui2.setupUi(self.Avatar_MainWindow)
        AvatarOperations_C(self.Avatar_MainWindow, self.ui2)


        subprocess.call(["python", "datasetListUpdate.py"])
        # USE CUSTOM TITLE BAR | USE AS "False" FOR MAC OR LINUX
        # ///////////////////////////////////////////////////////////////
        Settings.ENABLE_CUSTOM_TITLE_BAR = True


        # APP NAME
        # ///////////////////////////////////////////////////////////////
        title = "SAWAN Deaf Assistant Solutions"
        # APPLY TEXTS
        self.setWindowTitle(title)
        
        widgets.titleLeftApp.setText(QCoreApplication.translate("MainWindow", u"Sawan", None))
        widgets.titleLeftDescription.setText(QCoreApplication.translate("MainWindow", u"Ears To Everyone", None))
        # TOGGLE MENU
        # ///////////////////////////////////////////////////////////////
        widgets.toggleButton.clicked.connect(lambda: UIFunctions.toggleMenu(self, True))

        # SET UI DEFINITIONS
        # ///////////////////////////////////////////////////////////////
        UIFunctions.uiDefinitions(self)

        # QTableWidget PARAMETERS
        # ///////////////////////////////////////////////////////////////
        widgets.tableWidget.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        # BUTTONS CLICK
        # ///////////////////////////////////////////////////////////////

        # LEFT MENUS
        widgets.btn_ssl_generate.clicked.connect(self.buttonClick)
        widgets.btn_hamnosys.clicked.connect(self.buttonClick)
        widgets.btn_editDB.clicked.connect(self.buttonClick)
        widgets.btn_learn.clicked.connect(self.buttonClick)
        widgets.btn_translate.clicked.connect(self.buttonClick)
        #widgets.btn_image_generator.clicked.connect(self.buttonClick)

        

        # EXTRA LEFT BOX
        def openCloseLeftBox():
            UIFunctions.toggleLeftBox(self, True)
        widgets.toggleLeftBox.clicked.connect(openCloseLeftBox)
        widgets.extraCloseColumnBtn.clicked.connect(openCloseLeftBox)

        # EXTRA RIGHT BOX
        def openCloseRightBox():
            UIFunctions.toggleRightBox(self, True)
        widgets.settingsTopBtn.clicked.connect(openCloseRightBox)
        widgets.pb_save.clicked.connect(self.on_save_click)
        widgets.pb_save_2.clicked.connect(self.on_save_click_2)
        widgets.pb_save_5.clicked.connect(self.on_save_click_3)
        widgets.pb_converteropen.clicked.connect(self.openHam2Sig)
        widgets.pb_auto_open.clicked.connect(self.openAutoHmano)
        widgets.pb_manual_open.clicked.connect(self.openManualHmano)
        widgets.open_hamnosys.clicked.connect(self.onOpenClicked)
        widgets.pb_play_with_avatar.clicked.connect(self.onPlayWithAvatarClicked_1)
        widgets.pb_view_sigml.clicked.connect(self.onViewSigmlClicked)
        widgets.pb_view_sigml_2.clicked.connect(self.onViewSigmlClicked_2)
        widgets.pb_view_sigml_3.clicked.connect(self.onViewSigmlClicked_3)
        widgets.pb_upload_2.clicked.connect(self.onUploadClicked_Single)
        widgets.pb_upload_4.clicked.connect(self.onUploadClicked_Single_L)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_speeds)
        self.timer.start(1000)

        self.get_available_mics()

        self.timer2 = QTimer(self)
        self.timer2.setInterval(5000)
        self.timer2.timeout.connect(self.updateLabel)
        self.timer2.start()

        # SHOW APP
        # ///////////////////////////////////////////////////////////////
        self.show()

        # SET CUSTOM THEME
        # ///////////////////////////////////////////////////////////////
        useCustomTheme = False
        themeFile = "themes\py_dracula_light.qss"

        

        # SET THEME AND HACKS
        if useCustomTheme:
            # LOAD AND APPLY STYLE
            UIFunctions.theme(self, themeFile, True)

            # SET HACKS
            AppFunctions.setThemeHack(self)

        # SET HOME PAGE AND SELECT MENU
        # ///////////////////////////////////////////////////////////////
        widgets.stackedWidget.setCurrentWidget(widgets.home)
        #widgets.btn_home.setStyleSheet(UIFunctions.selectMenu(widgets.btn_home.styleSheet()))


    # BUTTONS CLICK
    # Post here your functions for clicked buttons
    # ///////////////////////////////////////////////////////////////
    def on_save_click(self):
        file_name, _ = QFileDialog.getSaveFileName(self, "Save File", "", "Text Files (*.txt);;Microsoft Word (*.docx);;Rich Text Format (*.rtf);;CSV Files (*.csv);;JSON Files (*.json)")
        if file_name:
            with open(file_name, "w") as file:
                file.write(widgets.pte_mynote.toPlainText())

    def on_save_click_2(self):
        file_name, _ = QFileDialog.getSaveFileName(self, "Save File", "", "Text Files (*.txt);;Microsoft Word (*.docx);;Rich Text Format (*.rtf);;CSV Files (*.csv);;JSON Files (*.json)")
        if file_name:
            with open(file_name, "w") as file:
                file.write(widgets.recognizetext.toPlainText())

    def on_save_click_3(self):
        file_name, _ = QFileDialog.getSaveFileName(self, "Save File", "", "Sigml File (*.sigml);;Text Files (*.txt);;Microsoft Word (*.docx);;Rich Text Format (*.rtf);;CSV Files (*.csv);;JSON Files (*.json)")
        if file_name:
            with open(file_name, "w") as file:
                file.write(widgets.tb_sigml_2.toPlainText())

    def onOpenClicked(self):
        file_name, _ = QFileDialog.getOpenFileName(self, 'Open File', '', 'Text Files (*.txt)')

        if file_name:
            with open(file_name, 'r',encoding="utf8") as f:
                text = f.read()
                widgets.pte_hamnosys.setPlainText(text)
                

    def onUploadClicked_Single(self):
        # Open a file dialog to select an image file
        file_dialog = QFileDialog()
        image_path, _ = file_dialog.getOpenFileName(self, "Open Image", "", "Image Files (*.png *.jpg *.jpeg *.bmp)")
        if image_path:
            widgets.upload_status.setText("!!! Image Uploaded successfully")
            pixmap = QPixmap(image_path)
            pixmap.save('AutoHamnosys/InputImage/input.png')
            widgets.pb_autodetct.setEnabled(True)

    def onUploadClicked_Single_L(self):
        # Open a file dialog to select an image file
        file_dialog = QFileDialog()
        image_path, _ = file_dialog.getOpenFileName(self, "Open Image", "", "Image Files (*.png *.jpg *.jpeg *.bmp)")
        if image_path:
            widgets.upload_status_2.setText("!!! Image Uploaded successfully")
            pixmap = QPixmap(image_path)
            pixmap.save('AutoHamnosys/InputImage/input.png')
            widgets.pb_autodetct_2.setEnabled(True)
            

    def update_speeds(self):
        net_io_counters = psutil.net_io_counters()
        upload_speed = net_io_counters.bytes_sent / 1000
        download_speed = net_io_counters.bytes_recv / 1000
        widgets.label_14.setText(str(upload_speed))
        widgets.label_13.setText(str(download_speed))

    def get_available_mics(self):
        audio_devices = QAudioDeviceInfo.availableDevices(QAudio.AudioInput)
        for device in audio_devices:
            widgets.avail_mics.addItem(device.deviceName())

    def updateLabel(self):
        global tips
        global tips_No
        tips_No = tips_No+1
        widgets.tips.setText(tips[(tips_No)%len(tips)])

    def openHam2Sig(self):
        widgets.stackedWidget.setCurrentWidget(widgets.Ham2Sig)
        self.sawanHam2Sig = Ham2Sig_c(widgets,"")

    def onPlayWithAvatarClicked_1(self):
        self.Avatar_MainWindow.show()

    def onViewSigmlClicked(self):
        HmanoText = widgets.hamnoLineEdit.text()
        widgets.stackedWidget.setCurrentWidget(widgets.Ham2Sig)
        self.sawanHam2Sig = Ham2Sig_c(widgets,HmanoText)
    def onViewSigmlClicked_2(self):
        HmanoText_2 = widgets.hamnoLineEdit_2.text()
        widgets.stackedWidget.setCurrentWidget(widgets.Ham2Sig)
        self.sawanHam2Sig = Ham2Sig_c(widgets,HmanoText_2)
    def onViewSigmlClicked_3(self):
        HmanoText_2 = widgets.hamnoLineEdit_3.text()
        widgets.stackedWidget.setCurrentWidget(widgets.Ham2Sig)
        self.sawanHam2Sig = Ham2Sig_c(widgets,HmanoText_2)


    def openAutoHmano(self):
        QMessageBox.information(None, "Sawan Alerts", "This Module gives better results when you are uploading images taken from Depth Camera(i.e. Intel Realsense D455) in good lighting condtions.")
        text, ok = QInputDialog.getText(None, "Sawan Database info", "Enter the gloss of sign in Sinhala:")
        if ok and text:
            widgets.le_autohamno_name.setText(text)
        widgets.stackedWidget.setCurrentWidget(widgets.AutoHamnosys)
        self.sawanAutoHamno = AutoHmano_C(widgets)

    def openManualHmano(self):
        widgets.stackedWidget.setCurrentWidget(widgets.ManualHamno)
        self.sawanManualHamno = ManualHamno_C(widgets)

    def buttonClick(self):
        # GET BUTTON CLICKED
        btn = self.sender()
        btnName = btn.objectName()

        #global Avatar_MainWindow

        # SHOW HOME PAGE
        if btnName == "btn_ssl_generate":
            self.Avatar_MainWindow.show()
            subprocess.call(["python", "datasetListUpdate.py"])
            widgets.titleRightInfo.setPixmap(QPixmap(u"images/images/genrator.png"))
            widgets.stackedWidget.setCurrentWidget(widgets.SSL_Generator)
            UIFunctions.resetStyle(self, btnName)
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))
            #self.signgen = SignGenerateHandle_C(widgets)
            self.signgen = SignGenerateHandle_C(widgets, self.ui2)

        # SHOW WIDGETS PAGE
        if btnName == "btn_hamnosys":
            self.Avatar_MainWindow.hide()
            widgets.titleRightInfo.setPixmap(QPixmap(u"images/images/Hamno.png"))
            widgets.stackedWidget.setCurrentWidget(widgets.Hamnosys_home)
            UIFunctions.resetStyle(self, btnName)
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))
            self.sawanHamnosysHome = HamnosysHome_c(widgets)
            

        # SHOW NEW PAGE
        if btnName == "btn_editDB":
            self.Avatar_MainWindow.hide()
            widgets.titleRightInfo.setPixmap(QPixmap(u"images/images/edit.png"))
            widgets.stackedWidget.setCurrentWidget(widgets.Edit_database) 
            UIFunctions.resetStyle(self, btnName) 
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet())) 
            self.sawanEditDb = EditDB_c(widgets)

        if btnName == "btn_learn":
            self.Avatar_MainWindow.show()
            widgets.titleRightInfo.setPixmap(QPixmap(u"images/images/learn.png"))
            widgets.stackedWidget.setCurrentWidget(widgets.SSL_learn_page) 
            UIFunctions.resetStyle(self, btnName) 
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet()))
            self.sawanLearn = LearnTool_c(widgets)
           
            
           
        
        if btnName == "btn_translate":
            widgets.titleRightInfo.setPixmap(QPixmap(u"images/images/trans.png"))
            widgets.stackedWidget.setCurrentWidget(widgets.SSL_translate_page) # SET PAGE
            UIFunctions.resetStyle(self, btnName) # RESET ANOTHERS BUTTONS SELECTED
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet())) # SELECT MENU
            self.sawanTranslate = Translator_C(widgets)

        '''if btnName == "btn_image_generator":
            widgets.titleRightInfo.setPixmap(QPixmap(u"images/images/trans.png"))
            widgets.stackedWidget.setCurrentWidget(widgets.SSL_translate_page) # SET PAGE
            UIFunctions.resetStyle(self, btnName) # RESET ANOTHERS BUTTONS SELECTED
            btn.setStyleSheet(UIFunctions.selectMenu(btn.styleSheet())) # SELECT MENU
            self.sawanTranslate = Translator_C(widgets)'''

        

        # PRINT BTN NAME
        print(f'Button "{btnName}" pressed!')


    # RESIZE EVENTS
    # ///////////////////////////////////////////////////////////////
    def resizeEvent(self, event):
        # Update Size Grips
        UIFunctions.resize_grips(self)

    # MOUSE CLICK EVENTS
    # ///////////////////////////////////////////////////////////////
    def mousePressEvent(self, event):
        # SET DRAG POS WINDOW
        p = event.globalPosition()
        globalPos = p.toPoint()
        self.dragPos = globalPos

        # PRINT MOUSE EVENTS
        if event.buttons() == Qt.LeftButton:
            print('Mouse click: LEFT CLICK')
        if event.buttons() == Qt.RightButton:
            print('Mouse click: RIGHT CLICK')

if __name__ == "__main__":

    suppress_qt_warnings()
    app2 = QtWidgets.QApplication(sys.argv)

    '''Avatar_MainWindow = QtWidgets.QMainWindow()
    ui2 = Ui_Avatar_MainWindow()
    ui2.setupUi(Avatar_MainWindow)
    AvatarOperations_C(Avatar_MainWindow,ui2)'''

    
    app1 = QApplication(sys.argv)
    app1.setWindowIcon(QIcon("icon.ico"))
    window = MainWindow()

    sys.exit(app1.exec())
