
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QFileDialog
import subprocess
from PyQt5.QtGui import QPixmap
import po,location,efd,shape_compare
from PySide6 import QtGui
import os


import re

def extract_tags_from_file(file_path):
    with open(file_path, 'r', encoding='utf8') as file:
        content = file.read()
        tags = re.findall(r'<hamnosys_manual>(.*?)</hamnosys_manual>', content, re.DOTALL)
        tag_list = [re.findall(r'<(.*?)>', tag) for tag in tags]
        return tag_list

globalUI = None


class Translator_C:
    def __init__(self,widgets):
        global globalUI
        globalUI = widgets
        globalUI.pb_autodetct_2.clicked.connect(self.onDetectClicked)
        globalUI.pb_upload_5.clicked.connect(self.onUploadClicked_both)
        globalUI.image_fullView_2.clicked.connect(self.onFullyView)

  
    def onFullyView(self):
        os.startfile('C:/Users/DELL-PMR/Desktop/Sawan 0.0.1v Deaf assistant Solutions/AutoHamnosys/finalOutput/output.jpg')


          

    def onUploadClicked_both(self):
        pass

    def onDetectClicked(self):
        Double_spin_value = globalUI.doubleSpinBox_2.value()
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

        globalUI.hamnoLineEdit_3.setText(hamnosysSequence)
        pixmap = QtGui.QPixmap("AutoHamnosys/finalOutput/output.jpg")  # Replace with the path to your image file
        globalUI.detected_image_2.setPixmap(pixmap)

        result = subprocess.run(['python', 'Ham2Sig/HamNoSys2SiGML.py',hamnosysSequence], stdout=subprocess.PIPE)
        sig = result.stdout.decode('utf-8')
        with open('trans_sig_compare.sigml', 'w') as file:
            file.write(sig)

        RefList = extract_tags_from_file('trans_sig_compare.sigml')

        file_list = os.listdir('static/SignFiles')
        for file_name in file_list:
            if file_name.endswith('.sigml'):
                
                if extract_tags_from_file('static/SignFiles/'+file_name) == RefList:
                    recogNizedName = os.path.splitext(os.path.basename(file_name))[0]
                    globalUI.recog_info_2.setPlainText("Recognized Word : "+recogNizedName +"\n-Confidence Value : "+str(Double_spin_value))
                else:
                    recogNizedName = "None"
                    globalUI.recog_info_2.setPlainText("Recognized Word : "+recogNizedName +"\n-Confidence Value : "+str(Double_spin_value))

                    
        
        



    
        
       
    
   
    