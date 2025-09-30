
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QFileDialog
import subprocess
from PyQt5.QtGui import QPixmap
import po,location,efd,shape_compare
from PySide6 import QtGui
import os




globalUI = None


class AutoHmano_C:
    def __init__(self,widgets):
        global globalUI
        globalUI = widgets
        #globalUI.pb_capture.clicked.connect(self.oncaptureclicked)
        #globalUI.pb_copy_6.clicked.connect(self.onCopy1Clicked)
        #globalUI.pb_copy_10.clicked.connect(self.onCopy2Clicked)
        globalUI.pb_autodetct.clicked.connect(self.onDetectClicked)
        globalUI.pb_upload_3.clicked.connect(self.onUploadClicked_both)
        globalUI.image_fullView.clicked.connect(self.onFullyView)

  
    def onFullyView(self):
        os.startfile('C:/Users/DELL-PMR/Desktop/Sawan 0.0.1v Deaf assistant Solutions/AutoHamnosys/finalOutput/output.jpg')

    def onCopy1Clicked(self):
        text = globalUI.tb_sigml_3.toPlainText()
        clipboard = QApplication.clipboard()
        clipboard.setText(text)

    def onCopy2Clicked(self):
        text = globalUI.tb_sigml_5.toPlainText()
        clipboard = QApplication.clipboard()
        clipboard.setText(text)

          

    def onUploadClicked_both(self):
        pass

    def onDetectClicked(self):
        Double_spin_value = globalUI.doubleSpinBox.value()
        #User Inputs#########################
        image_path='AutoHamnosys/InputImage/input.png'
        min_detection_confidence_input=Double_spin_value
        hamnosysSequence=''
        handShape=shape_compare.handShapeCompare(image_path,min_detection_confidence_input)
        extendedFingerDirection=efd.efd(image_path,min_detection_confidence_input)
        palmOrientation=po.palmOri(image_path,min_detection_confidence_input)
        handLocation=location.handLocation(image_path,min_detection_confidence_input)
        hamnosysSequence=hamnosysSequence+handShape+extendedFingerDirection+palmOrientation+handLocation

        # print("hand shape: ",handShape)
        # print("extended finger direction: ",extendedFingerDirection)
        # print("palm orientation: ",palmOrientation)
        # print("hand location: ",handLocation)

        globalUI.hamnoLineEdit_2.setText(hamnosysSequence)
        pixmap = QtGui.QPixmap("AutoHamnosys/finalOutput/output.jpg")  # Replace with the path to your image file
        globalUI.detected_image.setPixmap(pixmap)
        globalUI.recog_info.setPlainText("!!! Recocgnized Sucessfully \nConfidenceValue : "+str(Double_spin_value))
        



    
        
       
    
   
    