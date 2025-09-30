from __future__ import division
import os
import threading

from PyQt5.QtMultimedia import QMediaPlayer, QMediaPlaylist, QMediaContent
from PyQt5.QtMultimediaWidgets import QVideoWidget

import SpeechToText
#import main
from AudioVizualize import AudioVizualizing_C
from flask import Flask, render_template, jsonify
from threading import Thread
import time
import pyqtgraph
import numpy as np
from PySide6 import QtCore
from PySide6.QtWidgets import QApplication
import AudioVizualizerSWHear
import subprocess

# import image_generation.image_generation_api
from map_creation import map_generation
from map_creation.map_generation import districts, provinces
from PIL import Image, ImageTk
import io
from google.cloud import translate_v2 as translate
from PyQt5.QtGui import QPixmap
from PyQt5.QtGui import QImage
from PyQt5.QtCore import Qt, QUrl
import zip_extraction
from PIL import ImageQt
import map_creation
import json
# from loading import Ui_Loading
from loading import Window
from PyQt5 import QtWidgets

with open("signDB_meta/sign_list.txt", "r",encoding="utf-8") as f:
    sign_list = f.readlines()


# strip newline characters from each line
sign_list = [file_name.strip() for file_name in sign_list]
#print(sign_list)

from google.cloud import speech
recogList = []
two_word_case = []
previousState = False

app_ = Flask(__name__)
app_.app_context().push()

#   setting our root
@app_.route('/')
def index():
    return render_template('index.html')

@app_.route('/toAjax')
def ajaxTo():
    global recogList
    global previousState
    global sign_list
    global two_word_case

    #print(recogList)
    if previousState==True:
        #print("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
        if len(two_word_case)>0:
            del(two_word_case[0])
        del(recogList[0])
        time.sleep(1)
        previousState=False

    if (len(recogList)==0):
        #print("BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB")
        return {}
    
    elif (recogList[0] not in sign_list):
        if len(two_word_case)==0:
            #print("CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC")
            two_word_case.insert(0,recogList[0])
            return {}
        
        elif ((two_word_case[0] +" "+recogList[0]) not in sign_list):
            #print("DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD")
            del(two_word_case[0])
            two_word_case.insert(0,recogList[0])
            del(recogList[0])
            return {}
        else:
            #print("EEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE")
            previousState = True
            return {1:(two_word_case[0] +" "+recogList[0])}

        
    
    else:
        #print("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF")
        #print("AJAX WAS HERE", recogList)
        previousState = True
        return {1:recogList[0]}


weather_data_dictionary_list = [] # list to hold the dictionaries from weather news
# weather_transition_data_dictionary_list = []
app1 = Flask(__name__)
@app1.route('/')
def home1():
    return render_template('sri_lanka_map.html', weather_data=json.dumps(weather_data_dictionary_list))
    # return render_template('sri_lanka_map.html', weather_data=json.dumps(weather_data_dictionary_list), weather_transit_data = json.dumps(weather_transition_data_dictionary_list))
@app1.route('/get_weather_data')
def get_weather_data():
    global weather_data_dictionary_list
    return jsonify(weather_data_dictionary_list)

'''@app1.route('/get_weather_transition_data')
def get_weather_transition_data():
    global weather_transition_data_dictionary_list
    return jsonify(weather_transition_data_dictionary_list)'''

def run_app1():
    app1.run(port=5000)
   
globalUI = None
pauseSw =False
threadOne = None
flaskThread =None
mapThread = None
avatarui = None

os.environ["GOOGLE_APPLICATION_CREDENTIALS"]="APIs/API.json"

# Audio recording parameters
RATE = 44100
CHUNK = int(RATE / 10)  # 100ms

 

def listen_print_loop(responses):
    global globalUI
    global RecogNizedWords
    global recogList
    num_chars_printed = 0
    for response in responses:
        global pauseSw
        if pauseSw==True:
            break
        if not response.results:
            continue

        # The `results` list is consecutive. For streaming, we only care about
        # the first result being considered, since once it's `is_final`, it
        # moves on to considering the next utterance.
        result = response.results[0]
        if not result.alternatives:
            continue

        # Display the transcription of the top alternative.
        transcript = result.alternatives[0].transcript

        # Display interim results, but with a carriage return at the end of the
        # line, so subsequent lines will overwrite them.
        #
        # If the previous result was longer than this one, we need to print
        # some extra spaces to overwrite the previous result
        overwrite_chars = " " * (num_chars_printed - len(transcript))

        if not result.is_final:
            #sys.stdout.write(transcript + overwrite_chars + "\r")
            #generator_ui.tb_spech_in_text.setText(str(transcript + overwrite_chars + "\r"))
            globalUI.recognizetext.clear()
            globalUI.recognizetext.setText(transcript + overwrite_chars + "\r")
            
            #sys.stdout.flush()
            

            num_chars_printed = len(transcript)

        else:
            #print(transcript + overwrite_chars)
            globalUI.recognizetext.clear()
            globalUI.recognizetext.setText(transcript + overwrite_chars)
            
            recogList = recogList + transcript.split()
            #f.write(transcript + overwrite_chars)
            # Exit recognition if any of the transcribed phrases could be
            # one of our keywords.
            """
            if re.search(r"\b(මම)\b", transcript, re.I):
                RecogNizedWords[len(RecogNizedWords)+1]= 'i'"""


            if pauseSw==True:
                #print("Exiting..")
                return

            num_chars_printed = 0


def s2tfromthred():
    language_code = "si-LK"  # Sinhala tag
    
    client = speech.SpeechClient()
    config = speech.RecognitionConfig(
        encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
        sample_rate_hertz=RATE,
        language_code=language_code,
    )

    streaming_config = speech.StreamingRecognitionConfig(
        config=config, interim_results=True
    )

    with SpeechToText.MicrophoneStream(RATE, CHUNK) as stream:
    
        audio_generator = stream.generator()
        requests = (
            speech.StreamingRecognizeRequest(audio_content=content)
            for content in audio_generator
        )

        responses = client.streaming_recognize(streaming_config, requests)
        listen_print_loop(responses)
        




class SignGenerateHandle_C:
    
    def __init__(self,widgets, ui2):

        ##sign gen##
        self.ui2 = ui2
        #print(self.ui2.label_3)



        global globalUI
        globalUI = widgets
        globalUI.pb_play.clicked.connect(self.startGenerate)
        globalUI.pb_pause.clicked.connect(self.pausegen)
        globalUI.pb_copy_2.clicked.connect(self.on_copy_click)
        globalUI.pb_play_2.clicked.connect(self.play_manual)
        globalUI.pb_pause.setDisabled(True)


        pyqtgraph.setConfigOption('background', 'w') #before loading widget
        globalUI.grFFT.plotItem.showGrid(True, True, 0.7)
        globalUI.grPCM.plotItem.showGrid(True, True, 0.7)
        self.maxFFT=0
        self.maxPCM=0
        self.ear = AudioVizualizerSWHear.SWHear(rate=44100,updatesPerSecond=20)
        self.ear.stream_start()
        self.pasusebutton = True
        progress_style = """
QProgressBar {
    border: None;
    border-radius: 5px;
    text-align: center;
}

QProgressBar::chunk {
    background-color: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,
                                      stop: 0 red, stop: 0.15 orange,
                                      stop: 0.15 orange, stop: 0.35 yellow,
                                      stop: 0.35 yellow, stop: 0.5 green,
                                      stop: 0.5 green, stop: 1.0 green);
}
"""

        globalUI.pbLevel_3.setStyleSheet(progress_style)
        globalUI.pbLevel_4.setStyleSheet(progress_style)


        
        global app_
        global flaskThread
    #   Preparing parameters for flask to be given in the thread
    #   so that it doesn't collide with main thread
        kwargs = {'host': '127.0.0.1', 'port': 3000, 'threaded': True, 'use_reloader': False, 'debug': False}

    #   running flask thread
        flaskThread = Thread(target=app_.run, daemon=True, kwargs=kwargs).start()
        ##sign gen##

        global app1
        global mapThread
        mapThread = threading.Thread(target=run_app1, daemon=True, args=())
        mapThread.start()


    def startGenerate(self):
        global globalUI
        globalUI.pb_pause.setStyleSheet("border: None;")
        globalUI.pb_play.setStyleSheet("border: 1px solid green;")
        globalUI.pb_play.setText("  Started")
        globalUI.pb_pause.setText("  S&top")
        globalUI.pb_pause.setEnabled(True)
        globalUI.pb_play.setDisabled(True)
        global pauseSw
        globalUI.pasusebutton=True
        self.update()
        pauseSw = False
        

        global threadOne
        threadOne = threading.Thread(target=s2tfromthred, args=())
        threadOne.daemon =True
        threadOne.start() # starting thread

    def pausegen(self):
        global globalUI
        global recogList
        print(recogList)
        recogList.append("FYPSAWAN32338996")
        print(recogList)
        globalUI.pb_play.setEnabled(True)
        globalUI.pb_pause.setDisabled(True)
        globalUI.pb_play.setStyleSheet("border: None;")
        globalUI.pb_pause.setText("  Paused")
        globalUI.pb_play.setText("  &Start")
        globalUI.pb_pause.setStyleSheet("border: 1px solid red;")
        global pauseSw
        pauseSw = True
        globalUI.pasusebutton=False
        global threadOne
        
    def closefunc(self):
        global threadOne
        global flaskThread
        if threadOne != None:
            threadOne.join()
        if flaskThread != None:
            flaskThread.join()
        globalUI.hide()

    def on_copy_click(self):
        text = globalUI.recognizetext.text()
        clipboard = QApplication.clipboard()
        clipboard.setText(text)

    def play_manual(self):
        global recogList
        global sign_list
        global weather_data_dictionary_list
        with open("signDB_meta/sign_list.txt", "r",encoding="utf-8") as f:
            sign_list = f.readlines()

        # strip newline characters from each line
        sign_list = [file_name.strip() for file_name in sign_list]
        text = globalUI.pte_mynote_2.toPlainText()
        translated_sen = self.translate_sinhala_to_english(text)
        zip_extraction.request_images_and_save(translated_sen)
        testList = text.split()
        recogList = recogList+ testList

        self.show_loading_dialog()  # start showing loading dialog

        dictionaries = self.getWeatherDictionary(text)
        weather_data_dictionary_list = dictionaries

        self.setupMediaPlayer(dictionaries)
        # self.loading_dialog.close()  # close loading dialog
        self.ui2.label_5.setText(text)
        self.ui2.mapwidget.setUrl(QUrl('http://localhost:5000'))
        self.ui2.mapwidget.reload()


    def show_loading_dialog(self):
        self.loading_dialog = Window()
        self.loading_dialog.show()
        '''self.loading_dialog = QtWidgets.QDialog()
        self.ui_loading = Ui_Loading()
        self.ui_loading.setupUi(self.loading_dialog)
        self.loading_dialog.show()'''

    def setupMediaPlayer(self,dictionaries:list):
        print(f"Dictionary inside setup media player: {dictionaries}")
        video_file_names = self.generateFilenames(dictionaries)
        self.ui2.playlist = QMediaPlaylist()

        # Add all video files in the folder to the playlist
        video_folder = "map_creation/generated_video"

        for file_name in video_file_names:
            if file_name in os.listdir(video_folder):
                # Add other extensions if needed
                file_path = os.path.join(video_folder, file_name)

            else:
                file_path = os.path.join(video_folder, "rain_common.mp4")

            self.ui2.playlist.addMedia(QMediaContent(QUrl.fromLocalFile(file_path)))
        # for file_name in os.listdir(video_folder):
        #     if file_name.endswith(('.mp4', '.avi', '.mkv')):  # Add other extensions if needed
        #         file_path = os.path.join(video_folder, file_name)
        #         self.ui2.playlist.addMedia(QMediaContent(QUrl.fromLocalFile(file_path)))

        self.ui2.mediaPlayer.setPlaylist(self.ui2.playlist)
        self.ui2.mediaPlayer.setVideoOutput(self.ui2.generatedVideo)
        self.ui2.playlist.setCurrentIndex(0)
        self.ui2.mediaPlayer.play()

    def generateFilenames(self,weather_data:list):
        filenames = []

        for data in weather_data:
            for event, details in data.items():
                cities = details.get('cities', [])
                for city in cities:
                    # Normalize the city name to lowercase and replace spaces with hyphens
                    city_normalized = city.lower().replace(' ', '-')
                    # Construct the filename
                    filename = f"{event}_{city_normalized}.mp4"
                    filenames.append(filename)

        return filenames

    def update(self):
        if not self.ear.data is None and not self.ear.fft is None and self.pasusebutton==True:
            pcmMax=np.max(np.abs(self.ear.data))
            if pcmMax>self.maxPCM:
                self.maxPCM=pcmMax
                globalUI.grPCM.plotItem.setRange(yRange=[-pcmMax,pcmMax])
            if np.max(self.ear.fft)>self.maxFFT:
                self.maxFFT=np.max(np.abs(self.ear.fft))
                #self.grFFT.plotItem.setRange(yRange=[0,self.maxFFT])
                globalUI.grFFT.plotItem.setRange(yRange=[0,1])
            globalUI.pbLevel_3.setValue(int(1000*pcmMax/self.maxPCM))
            globalUI.pbLevel_4.setValue(int(1000*pcmMax/self.maxPCM))
            pen=pyqtgraph.mkPen(color='b')
            globalUI.grPCM.plot(self.ear.datax,self.ear.data,pen=pen,clear=True)
            pen=pyqtgraph.mkPen(color='r')
            globalUI.grFFT.plot(self.ear.fftx,self.ear.fft/self.maxFFT,pen=pen,clear=True)
            
        QtCore.QTimer.singleShot(1, self.update) # QUICKLY repeat

    '''def create_image_display(self, paragraph):
        translated_sen = self.translate_sinhala_to_english(paragraph)
        print(translated_sen)
        sentences = map_generation.sentence_split_from_paragraph(translated_sen)
        for sentence in sentences:
            try:
                entities = map_generation.extract_all_entities(sentence, districts, provinces)
                dictionary = map_generation.create_dictionary(entities)
                map_generation.print_weather_mapping_dictionary(dictionary)
                fig = map_generation.display_map(dictionary)
                buffer = io.BytesIO()
                fig.savefig(buffer, format='png')
                buffer.seek(0)
                img = Image.open(buffer)
                return img
            except Exception as e:
                print(f"Error processing sentence: {sentence}. Error: {e}")'''

    def getWeatherDictionary(self,paragraph):
        translated_sen = self.translate_sinhala_to_english(paragraph)
        print(translated_sen)
        sentences = map_generation.sentence_split_from_paragraph(translated_sen)

        dictionaries = []  # Initialize an empty list to hold the dictionaries

        for sentence in sentences:
            try:
                entities = map_generation.extract_all_entities(sentence, districts, provinces)
                dictionary = map_generation.create_dictionary(entities)
                dictionaries.append(dictionary)  # Append each dictionary to the list
            except Exception as e:
                print(f"An error occurred: {e}")

        return dictionaries

    def translate_sinhala_to_english(self, sinhala_text):
        custom_mappings = {
            "වයඹ": "North-Western",  # "wayamba" to "North-Western"
            "උතුරුමැද": "North-Central",
            "නුවරඑළිය": "Nuwara-Eliya",
        }
        def replace_sinhala_words(text):
            words = text.split()
            translated_words = []
            for word in words:
                # If the word is in the mapping, use the custom English word
                translated_word = custom_mappings.get(word.lower(), word)
                translated_words.append(translated_word)
            return ' '.join(translated_words)

        # Path to your service account JSON key file
        credentials_path = 'APIs/API.json'
        translate_client = translate.Client.from_service_account_json(credentials_path)

        # Language codes for Sinhala and English
        source_language = 'si'
        target_language = 'en'
        replace_provinces = replace_sinhala_words(sinhala_text)
        result = translate_client.translate(replace_provinces, source_language=source_language, target_language=target_language)
        # result = translate_client.translate(sinhala_text, source_language=source_language, target_language=target_language)

        # Extract and return the translated text
        translated_text = result['translatedText']
        return translated_text
