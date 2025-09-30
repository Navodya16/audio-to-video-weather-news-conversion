
from PyQt5 import QtCore, QtGui, QtWidgets
import sys
import numpy as np
import pyqtgraph
import AudioVizualizerSWHear

class AudioVizualizing_C(QtWidgets.QDialog):
    def __init__(self, widget):
        self.widget = widget
        pyqtgraph.setConfigOption('background', 'w') #before loading widget
        self.widget.grFFT_2.plotItem.showGrid(True, True, 0.7)
        self.widget.grPCM_2.plotItem.showGrid(True, True, 0.7)
        self.maxFFT=0
        self.maxPCM=0
        self.ear = AudioVizualizerSWHear.SWHear(rate=44100,updatesPerSecond=20)
        self.ear.stream_start()
        self.pasusebutton = True

    def update(self):
        print("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF")
        if not self.ear.data is None and not self.ear.fft is None and self.pasusebutton==True:
            pcmMax=np.max(np.abs(self.ear.data))
            if pcmMax>self.maxPCM:
                self.maxPCM=pcmMax
                self.widget.grPCM_2.plotItem.setRange(yRange=[-pcmMax,pcmMax])
            if np.max(self.ear.fft)>self.maxFFT:
                self.maxFFT=np.max(np.abs(self.ear.fft))
                #self.grFFT.plotItem.setRange(yRange=[0,self.maxFFT])
                self.widget.grFFT_2.plotItem.setRange(yRange=[0,1])
            self.widget.pbLevel_3.setValue(int(1000*pcmMax/self.maxPCM))
            self.widget.pbLevel_4.setValue(int(1000*pcmMax/self.maxPCM))
            pen=pyqtgraph.mkPen(color='b')
            self.widget.grPCM_2.plot(self.ear.datax,self.ear.data,pen=pen,clear=True)
            pen=pyqtgraph.mkPen(color='r')
            self.widget.grFFT_2.plot(self.ear.fftx,self.ear.fft/self.maxFFT,pen=pen,clear=True)
            
        QtCore.QTimer.singleShot(1, self.update) # QUICKLY repeat







 
