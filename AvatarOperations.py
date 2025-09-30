from avatar_ui import *
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
import webbrowser

class AvatarOperations_C:
    def __init__(self,MainWindow,ui):
        self.MainWindow = MainWindow
        MainWindow.setWindowFlags(MainWindow.windowFlags() & ~Qt.WindowMinimizeButtonHint)
        MainWindow.setWindowFlags(MainWindow.windowFlags() & ~Qt.WindowMaximizeButtonHint)
        ui.closeAppBtn.clicked.connect(MainWindow.close)
        ui.closeAppBtn.move(10, 10)
        ui.maximizeRestoreAppBtn.clicked.connect(lambda: self.toggle_maximize(MainWindow, ui.maximizeRestoreAppBtn))
        ui.maximizeRestoreAppBtn.move(10, 10)
        ui.minimizeAppBtn.clicked.connect(MainWindow.showMinimized)
        ui.minimizeAppBtn.move(190, 10)
        ui.SecondaryBtn_2.clicked.connect(self.maximize_on_secondary_display)
        ui.openBrowser.clicked.connect(self.openBrowser)
        
    def maximize_on_secondary_display(self):
        desktop = QApplication.desktop()
        screen_count = desktop.screenCount()
        if self.MainWindow.isMaximized():
            self.MainWindow.showNormal()
        else:
            if screen_count < 2:
                return
            secondary_screen = desktop.screen(1)
            screen_geometry = secondary_screen.geometry()
            self.MainWindow.setGeometry(screen_geometry)
        
    def toggle_maximize(self,window, button):
        icon1 = QtGui.QIcon()
        
        if window.isMaximized():
            window.showNormal()
            icon1.addPixmap(QtGui.QPixmap("images/icons/icon_maximize.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
            button.setIcon(icon1)
            button.setIconSize(QtCore.QSize(20, 20))
        
        else:
            window.showMaximized()
            icon1.addPixmap(QtGui.QPixmap("images/icons/icon_restore.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
            button.setIcon(icon1)
            button.setIconSize(QtCore.QSize(20, 20))

    def openBrowser(self):
        webbrowser.open("http://127.0.0.1:3000")
        webbrowser.open("http://127.0.0.1:5000")

