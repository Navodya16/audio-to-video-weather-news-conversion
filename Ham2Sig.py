from PySide6.QtCore import  QUrl
from PySide6.QtGui import QDesktopServices,QFont
from PySide6.QtWidgets import QApplication,QFileDialog
import os
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QMessageBox, QInputDialog
from threading import Thread
from flask import Flask, render_template
import time
import subprocess
app_ = Flask(__name__)
app_.app_context().push()
wordList = []
globalUI = None
globalAvatrStatus = False
previousState = None
#   setting our root

print('working directory',os.getcwd())

with open("signDB_meta/sign_list.txt", "r",encoding="utf-8") as f:
    sign_list = f.readlines()

# strip newline characters from each line
sign_list = [file_name.strip() for file_name in sign_list]


@app_.route('/')
def index():
    return render_template('index.html')

@app_.route('/toAjax')
def ajaxTo():
    global wordList
    global previousState
    global sign_list
    if previousState==True:
        del(wordList[0])
        time.sleep(1)
        previousState=False

    if (len(wordList)==0):
        return {}
    
    else:
        #print("AJAX WAS HERE", recogList)
        previousState = True
        return {1:wordList[0]}

class Ham2Sig_c:
    def __init__(self,widgets,HamnoText):
        global globalUI
        global globalAvatrStatus
        globalAvatrStatus =False
        globalUI = widgets
        if HamnoText!="":
            globalUI.pte_hamnosys.setPlainText(HamnoText)
            self.onConverClicked()
        globalUI.pb_convert.clicked.connect(self.onConverClicked)
        globalUI.pb_copy_5.clicked.connect(self.onCopyClicked)
        globalUI.paste_hamnosys.clicked.connect(self.onPasteClicked)
        globalUI.pb_play_with_avatar.clicked.connect(self.onPlayWithAvatarClicked)
        globalUI.pb_add_SignDataset.clicked.connect(self.onAddtodatabaseClicked)
        

        
    

    def onCopyClicked(self):
        text = globalUI.tb_sigml_2.toPlainText()
        clipboard = QApplication.clipboard()
        clipboard.setText(text)

    def onPasteClicked(self):
        clipboard = QApplication.clipboard()
        text = clipboard.text()
        globalUI.pte_hamnosys.setPlainText(text)

       
    def onConverClicked(self):
        hamText = globalUI.pte_hamnosys.toPlainText()
        result = subprocess.run(['python', 'Ham2Sig/HamNoSys2SiGML.py',hamText], stdout=subprocess.PIPE)
        globalUI.tb_sigml_2.setText(result.stdout.decode('utf-8'))


    def onPlayWithAvatarClicked(self):
        global globalAvatrStatus
        global app_
        global wordList
        if globalAvatrStatus==False:
            kwargs = {'host': '127.0.0.1', 'port': 3000, 'threaded': True, 'use_reloader': False, 'debug': False}
            self.flaskThread = Thread(target=app_.run, daemon=True, kwargs=kwargs).start()
            globalAvatrStatus =True

        writeTotext = globalUI.tb_sigml_2.toPlainText()
        with open("static/SignFiles/sawan_HAM_SIG_AUTH.sigml", "w") as file:
            file.write(writeTotext)
        wordList.append('sawan_HAM_SIG_AUTH')
        
    def onAddtodatabaseClicked(self):
        text, ok = QInputDialog.getText(None, "Sawan Database info", "Enter the gloss of sign in Sinhala:")
        if ok and text:
            with open("static/SignFiles/"+text+".sigml", "w") as file:
                file.write(globalUI.tb_sigml_2.toPlainText())
            subprocess.call(["python", "datasetListUpdate.py"])
            QMessageBox.information(None, "Sawan Alerts", "Sign Added to the database successfully")

        
       
    
   
    