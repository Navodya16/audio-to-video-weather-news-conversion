from threading import Thread
from PySide6.QtWidgets import QApplication,QFileDialog
#from PyQt6.QtWidgets import QFileDialog
from flask import Flask, render_template
import requests
import time
wordList = []
app_ = Flask(__name__)
app_.app_context().push()

alphabet = ['අ', 'ආ', 'ඇ', 'ඈ', 'ඉ', 'උ', 'එ', 'ඔ', 'ඕ', 'ක්', 'ග්', 'ට්', 'ඩ්', 'ත්', 'ද්', 'න්', 'ප්', 'බ්', 'ම්', 'ල්', 'ව්']
numbers = ["1","2","3","4","5","6","7","8","9","10"]
weather = ["අකුණු", "අහස", "උදෑසන", "උෂ්ණත්වය", "තද වැසි", "දහවල්", "දිනයේදී", "නායයාම", "මද වැසි", "මද සුළං","වළාකුළු", "වැස්ස", "සුළං", "හවස්"]
English = ['B', 'C', 'F', 'G']
cities = ["කළුතර", "කොළඔ", "දකුණු", "බදුල්ල", "රත්නපුර"]
verbs = ["දන්වා සිටියි", "නායයාම", "නිකුත්කර ඇත", "යාම"]

globalUI = None
previousState = None
with open("signDB_meta/sign_list.txt", "r",encoding="utf-8") as f:
    sign_list = f.readlines()

# strip newline characters from each line
sign_list = [file_name.strip() for file_name in sign_list]

#   setting our root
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

class LearnTool_c:
    def __init__(self,widgets):
        global globalUI
        globalUI = widgets

        globalUI.listWidget.itemClicked.connect(self.on_item_clicked)
        globalUI.pb_alp.clicked.connect(self.on_alphabet_click)
        globalUI.pb_num.clicked.connect(self.on_num_click)
        globalUI.pb_copy.clicked.connect(self.on_copy_click)
        globalUI.pb_wea.clicked.connect(self.on_weather_clicked)
        globalUI.pb_eng.clicked.connect(self.on_eng_clciked)
        globalUI.pb_cit.clicked.connect(self.on_cit_clciked)
        globalUI.pb_verb.clicked.connect(self.on_verb_clciked)
        
        
        global app_
        
    #   Preparing parameters for flask to be given in the thread
    #   so that it doesn't collide with main thread
        kwargs = {'host': '127.0.0.1', 'port': 3000, 'threaded': True, 'use_reloader': False, 'debug': False}

    #   running flask thread
        self.flaskThread = Thread(target=app_.run, daemon=True, kwargs=kwargs).start()
        ##sign gen##
        
    
    def on_item_clicked(self):
        global sign_list
        #print(it.text(col))
        selected_item = globalUI.listWidget.currentItem()
        wordList.append(selected_item.text())
        
        


    def on_num_click(self):
        global numbers
        globalUI.listWidget.clear()
        for item in numbers:
            globalUI.listWidget.addItem(item)

    def on_alphabet_click(self):  
        global alphabet
        globalUI.listWidget.clear()
        for item in alphabet:
            globalUI.listWidget.addItem(item)

    def on_weather_clicked(self):  
        global weather
        globalUI.listWidget.clear()
        for item in weather:
            globalUI.listWidget.addItem(item)

    def on_eng_clciked(self):  
        global English
        globalUI.listWidget.clear()
        for item in English:
            globalUI.listWidget.addItem(item)

    def on_cit_clciked(self):
        global cities
        globalUI.listWidget.clear()
        for item in cities:
            globalUI.listWidget.addItem(item)
    
    def on_verb_clciked(self):
        global verbs
        globalUI.listWidget.clear()
        for item in verbs:
            globalUI.listWidget.addItem(item)


    def on_copy_click(self):
        text = globalUI.pte_mynote.toPlainText()
        clipboard = QApplication.clipboard()
        clipboard.setText(text)

    
    



    
        

        
        
