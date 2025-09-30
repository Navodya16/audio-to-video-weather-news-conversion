from PySide6.QtCore import  QUrl
from PySide6.QtGui import QDesktopServices,QFont

globalUI = None

class HamnosysHome_c:
    def __init__(self,widgets):
        global globalUI
        globalUI = widgets
        globalUI.pb_pdf.clicked.connect(self.onPDFOpenClicked)
        

        font = QFont("Hamnosysunicode", 10)
        globalUI.HamnosysList.setFont(font)

        with open("Files/hamnosysList.txt", "r", encoding="utf8") as f:
            for line in f:
                globalUI.HamnosysList.addItem(line.strip())
        
    

       
    def onPDFOpenClicked(self):
        QDesktopServices.openUrl(QUrl.fromLocalFile("Files/The_hamnosys_package.pdf"))

