from PySide6.QtCore import (QSize)
from PySide6.QtGui import ( QIcon)
from PySide6.QtWidgets import (QWidget)
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QMessageBox, QInputDialog
import os

globalUI = None
prev = 0
HamnosysStringPreviousState = []
HamnosysString = []
c0cs0 = None
c0cs1 = None
other_shape_state = False
base_locat = None
Movement_type =None
Movement_part =None


class ManualHamno_C:
    def __init__(self,widgets):
        global globalUI
        globalUI = widgets
        self.HamnosysStringPreviousState = []
        text, ok = QInputDialog.getText(None, "Sawan Hamnosys info", "Enter name of the sign in Sinhala:")
        if ok and text:
            globalUI.HamnoName.setText(text)

       
        self.rbs_hs = [globalUI.hs_s_1,globalUI.hs_s_2,globalUI.hs_s_3,globalUI.hs_s_4,globalUI.hs_s_5,globalUI.hs_s_6,globalUI.hs_s_7,globalUI.hs_s_8,globalUI.hs_s_9,globalUI.hs_s_10,globalUI.hs_s_11,globalUI.hs_s_12]
        self.rbs_hs_m = [globalUI.hs_m_1,globalUI.hs_m_2,globalUI.hs_m_3,globalUI.hs_m_4,globalUI.hs_m_5,globalUI.hs_m_6,globalUI.hs_m_7,globalUI.hs_m_8,globalUI.hs_m_9,globalUI.hs_m_10,globalUI.hs_m_11,globalUI.hs_m_12,globalUI.hs_m_13,globalUI.hs_m_14,globalUI.hs_m_15,globalUI.hs_m_16,globalUI.hs_m_17,globalUI.hs_m_18,globalUI.hs_m_19,globalUI.hs_m_20,globalUI.hs_m_21,globalUI.hs_m_22,globalUI.hs_m_23,globalUI.hs_m_24]
        self.rbs_hs_o = [globalUI.hs_o_1,globalUI.hs_o_2,globalUI.hs_o_3,globalUI.hs_o_4,globalUI.hs_o_5,globalUI.hs_o_6,globalUI.hs_o_7,globalUI.hs_o_8,globalUI.hs_o_9,globalUI.hs_o_10,globalUI.hs_o_11,globalUI.hs_o_12,globalUI.hs_o_13,globalUI.hs_o_14,globalUI.hs_o_15,globalUI.hs_o_16,globalUI.hs_o_17,globalUI.hs_o_18,globalUI.hs_o_19,globalUI.hs_o_20,globalUI.hs_o_21,globalUI.hs_o_22,globalUI.hs_o_23,globalUI.hs_o_24]
        self.rbs_hs_f = [globalUI.hs_f_1,globalUI.hs_f_2,globalUI.hs_f_3,globalUI.hs_f_4,globalUI.hs_f_5,globalUI.hs_f_6,globalUI.hs_f_7,globalUI.hs_f_8,globalUI.hs_f_9,globalUI.hs_f_10,globalUI.hs_f_11,globalUI.hs_f_12,globalUI.hs_f_13,globalUI.hs_f_14,globalUI.hs_f_15,globalUI.hs_f_16,globalUI.hs_f_17,globalUI.hs_f_18,globalUI.hs_f_19]
        self.rbs_po = [globalUI.po_1,globalUI.po_2,globalUI.po_3,globalUI.po_4,globalUI.po_5,globalUI.po_6,globalUI.po_7,globalUI.po_8]
        self.rbs_locat = [globalUI.lctn_1,globalUI.lctn_2,globalUI.lctn_3,globalUI.lctn_4,globalUI.lctn_5,globalUI.lctn_6,globalUI.lctn_7,globalUI.lctn_8,globalUI.lctn_9,globalUI.lctn_10,globalUI.lctn_11,globalUI.lctn_12,globalUI.lctn_13,globalUI.lctn_14,globalUI.lctn_15,globalUI.lctn_16,globalUI.lctn_17,globalUI.lctn_18,globalUI.lctn_19,globalUI.lctn_20,globalUI.lctn_21,globalUI.lctn_22,globalUI.lctn_23,globalUI.lctn_24,globalUI.lctn_25,globalUI.lctn_26,globalUI.lctn_27,globalUI.lctn_28,globalUI.lctn_29,globalUI.lctn_30,globalUI.lctn_31,globalUI.lctn_32,globalUI.lctn_33,globalUI.lctn_34,globalUI.lctn_35,globalUI.lctn_36,globalUI.lctn_37,globalUI.lctn_38,globalUI.lctn_39,globalUI.lctn_40,globalUI.lctn_41,globalUI.lctn_42,globalUI.lctn_43,globalUI.lctn_44,globalUI.lctn_45,globalUI.lctn_46,globalUI.lctn_47,globalUI.lctn_48,globalUI.lctn_49,globalUI.lctn_50,globalUI.lctn_51,globalUI.lctn_52,globalUI.lctn_53,globalUI.lctn_54]
        self.rbs_locat_m = [globalUI.lct_m_1,globalUI.lct_m_2,globalUI.lct_m_3,globalUI.lct_m_4,globalUI.lct_m_5,globalUI.lct_m_6]
        self.rbs_movement_type = [globalUI.rb_mv_type_1,globalUI.rb_mv_type_2,globalUI.rb_mv_type_3,globalUI.rb_mv_type_4,globalUI.rb_mv_type_5,globalUI.rb_mv_type_6,globalUI.rb_mv_type_7,globalUI.rb_mv_type_8,globalUI.rb_mv_type_9]
        self.rbs_movements = [globalUI.rb_move_1,globalUI.rb_move_2,globalUI.rb_move_3,globalUI.rb_move_4,globalUI.rb_move_5,globalUI.rb_move_6,globalUI.rb_move_7,globalUI.rb_move_8,globalUI.rb_move_9,globalUI.rb_move_10,globalUI.rb_move_11,globalUI.rb_move_12,globalUI.rb_move_13,globalUI.rb_move_14,globalUI.rb_move_15,globalUI.rb_move_16,globalUI.rb_move_17,globalUI.rb_move_18]
        self.rbs_movement_mod = [globalUI.rb_mod_1,globalUI.rb_mod_2,globalUI.rb_mod_3]
        self.rbs_doubleDirect = [globalUI.rb_double_direct_1,globalUI.rb_double_direct_2,globalUI.rb_double_direct_3,globalUI.rb_double_direct_4,globalUI.rb_double_direct_5]
        self.rbs_angleBound_one = [globalUI.rb_angle_bounds_1,globalUI.rb_angle_bounds_2,globalUI.rb_angle_bounds_3,globalUI.rb_angle_bounds_4,globalUI.rb_angle_bounds_5,globalUI.rb_angle_bounds_6,globalUI.rb_angle_bounds_7,globalUI.rb_angle_bounds_8,globalUI.rb_angle_bounds_9]
        self.rbs_angleBound_two = [globalUI.rb_angle_bounds_20,globalUI.rb_angle_bounds_21,globalUI.rb_angle_bounds_22,globalUI.rb_angle_bounds_23,globalUI.rb_angle_bounds_24,globalUI.rb_angle_bounds_25,globalUI.rb_angle_bounds_26,globalUI.rb_angle_bounds_27,globalUI.rb_angle_bounds_28]
        self.rbs_modality = [globalUI.rb_modality_1,globalUI.rb_modality_2,globalUI.rb_modality_3,globalUI.rb_modality_4,globalUI.rb_modality_5,globalUI.rb_modality_6]
        self.rbs_repetitions = [globalUI.rb_repeatition_1,globalUI.rb_repeatition_2,globalUI.rb_repeatition_3,globalUI.rb_repeatition_4,globalUI.rb_repeatition_5,globalUI.rb_repeatition_6,globalUI.rb_repeatition_7,globalUI.rb_repeatition_8]
        self.bh = ["","","","","","","","","","","",""]
        self.h1 =["","","","","","","",""]
        self.h2= ["","","","","","","","","","","","",""]
        self.h3=["","","","","","","","","","","","",""]
        self.h4=["","","","","","","","","","","","",""]
        self.h5=["","","","","","","","","","","","","",""]
        self.h6=["","","","","","","","","","","","","","",""]
        self.h7=["","","","",""]
        self.h8=["","","","",""]
        self.h9=["","","","",""]
        self.h10=["","","","","",""]
        self.h11=["","","","","",""]
        self.h12 = ["","","","","",""]

        self.hx = [self.h1,self.h2,self.h3,self.h4,self.h5,self.h6,self.h7,self.h8,self.h9,self.h10,self.h11,self.h12]
        self.ho = [[[],[],[],[],[],[],[],["","","","",""]],[[],["",""],[],[],[],[],[],["",""],["",""],[],[],["","",""],[]],[["","",""],["","",""],[],[],[],[],[],["",""],["",""],[],[],[],["",""]],[[],["","",""],[],[],[],[],[],["",""],["",""],[],[],[],[]],[["",""],["",""],[],[],[],[],[],["",""],["",""],[],[],[],[],[],[]],[["","","","","",""],[],[],[],[],[],[],["",""],["",""],[],[],[],[],[],[]],[[],["",""],["",""],["",""],["","SYS","",""]],[],[["",""],[],["",""],[],["","","",""]],[["",""],["",""],["","",""],["",""],["",""],["",""]],[],[[],[],[],[],[],["",""]]]
        self.efd = ["","","","","","","","","","","","","","","","","","",""]
        self.palmOri = ["","","","","","","",""]
        self.locatHam = [ "","","","","","","","","","","","","","","","","","","","","","","","","","","","","","","","","","","","","","" ]
        self.locatMod = ["","","","","","","",""]
        self.locatMod2 = ["","","",""]
        self.locatMod3 =["","","","","",""]
        self.straightMov = ["","","","","","","","","","","","","","","","","",""]
        self.MoveMod = ["","",""]
        self.CurvedMov = ["","","",""]
        self.Zigzags =["",""]
        self.CircularMov = ["","","","","","","","","","","","","","","","","",""]
        self.DoubleDirection = ["","","","",""]
        self.AngleBound = ["","","","","","","","",""]
        self.Modality = ["","","","","",""]
        self.Repetition = ["","","","","","","",""]
        self.wristForarm = ["","","","","",""]
       
        
        globalUI.pb_Next.clicked.connect(self.buttonNextClicked)
        globalUI.pb_prev.clicked.connect(self.buttonPrevClicked)
        globalUI.tabWidget.setTabEnabled(1, False)
        globalUI.tabWidget.setTabEnabled(2, False)
        globalUI.tabWidget.setTabEnabled(3, False)
        globalUI.tabWidget_2.setTabEnabled(0,True)
        globalUI.tabWidget_2.setTabEnabled(1,False)
        globalUI.tabWidget_2.setTabEnabled(2,False)
        globalUI.tabWidget_2.setTabEnabled(3,False)
        globalUI.tabWidget_3.setTabEnabled(0,False)
        globalUI.tabWidget_3.setTabEnabled(1,False)
        globalUI.tabWidget_5.setTabEnabled(0,False)
        globalUI.tabWidget_5.setTabEnabled(1,False)
        globalUI.tabWidget_5.setTabEnabled(2,False)
        globalUI.tabWidget_5.setTabEnabled(3,False)
        globalUI.tabWidget_5.setTabEnabled(4,False)
        globalUI.tabWidget_6.setTabEnabled(0,False)
        globalUI.tabWidget_6.setTabEnabled(1,False)
        globalUI.tabWidget_6.setTabEnabled(2,False)
        globalUI.tabWidget_6.setTabEnabled(3,False)
        globalUI.tabWidget_6.setTabEnabled(4,False)
        globalUI.pb_prev.setDisabled(True)
        globalUI.progressBar.setValue(1)


        
    """def setCustomIco(self,nameImage,commonPath):
        iconCustomized = QtGui.QIcon()
        iconCustomized.addPixmap(QtGui.QPixmap(commonPath+nameImage), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        return iconCustomized"""

    def buttonPrevClicked(self):
        currentTab = globalUI.tabWidget.currentIndex()
        currentSubTab = None

        if currentTab==0:
            currentSubTab = globalUI.tabWidget_2.currentIndex()
            if currentSubTab == 0:
                pass 

            elif currentSubTab ==1:
                globalUI.progressBar.setValue(1)
                globalUI.tabWidget_2.setTabEnabled(1,False)
                globalUI.tabWidget_2.setTabEnabled(0,True)
                #HamnosysStringPreviousState.pop()
                #globalUI.lineEdit.setText("".join(HamnosysStringPreviousState))
                if  len(HamnosysString)>0:
                    HamnosysString.pop()
                if len(HamnosysStringPreviousState)>0:
                    globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))
                globalUI.tabWidget_2.setCurrentWidget(globalUI.tabWidget_2.findChild(QWidget, "tab_5"))
                globalUI.pb_prev.setDisabled(True)

            elif currentSubTab ==2:
                globalUI.progressBar.setValue(2)
                globalUI.tabWidget_2.setTabEnabled(2,False)
                globalUI.tabWidget_2.setTabEnabled(1,True)
                #HamnosysStringPreviousState.pop()
                #globalUI.lineEdit.setText("".join(HamnosysStringPreviousState))
                if  len(HamnosysString)>0:
                    HamnosysString.pop()
                if len(HamnosysStringPreviousState)>0:
                    globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))
                globalUI.tabWidget_2.setCurrentWidget(globalUI.tabWidget_2.findChild(QWidget, "tab_6"))

            elif currentSubTab ==3:
                global other_shape_state
                if other_shape_state == True:
                    globalUI.progressBar.setValue(2)
                    globalUI.tabWidget_2.setTabEnabled(3,False)
                    globalUI.tabWidget_2.setTabEnabled(2,True)
                    if  len(HamnosysString)>0:
                        HamnosysString.pop()
                    if len(HamnosysStringPreviousState)>0:
                        globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))
                    globalUI.tabWidget_2.setCurrentWidget(globalUI.tabWidget_2.findChild(QWidget, "tab_18"))
                else:
                    globalUI.tabWidget_2.setTabEnabled(3,False)
                    globalUI.progressBar.setValue(2)
                    globalUI.tabWidget_2.setTabEnabled(2,False)
                    globalUI.tabWidget_2.setTabEnabled(1,True)
                
                    if  len(HamnosysString)>0:
                        HamnosysString.pop()
                    if len(HamnosysStringPreviousState)>0:
                        globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))
                    globalUI.tabWidget_2.setCurrentWidget(globalUI.tabWidget_2.findChild(QWidget, "tab_6"))

 
        elif currentTab == 1:
            globalUI.progressBar.setValue(3)
            globalUI.tabWidget.setTabEnabled(1,False)
            globalUI.tabWidget.setTabEnabled(0,True)
            globalUI.tabWidget_2.setTabEnabled(3,True)
            if  len(HamnosysString)>0:
                HamnosysString.pop()
            if len(HamnosysStringPreviousState)>0:
                globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))
            globalUI.tabWidget.setCurrentWidget(globalUI.tabWidget.findChild(QWidget, "widget"))
            globalUI.tabWidget_2.setCurrentWidget(globalUI.tabWidget_2.findChild(QWidget, "tab_4"))
            

        elif currentTab == 2:
            currentSubTab = globalUI.tabWidget_3.currentIndex()
            if currentSubTab==0:
                globalUI.progressBar.setValue(4)
                globalUI.tabWidget_3.setTabEnabled(0,False)
                globalUI.tabWidget.setTabEnabled(2,False)
                globalUI.tabWidget.setTabEnabled(1,True)
                if  len(HamnosysString)>0:
                    HamnosysString.pop()
                if len(HamnosysStringPreviousState)>0:
                    globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))
                globalUI.tabWidget.setCurrentWidget(globalUI.tabWidget.findChild(QWidget, "tab_2"))

            elif currentSubTab ==1:
                globalUI.progressBar.setValue(5)
                globalUI.tabWidget_3.setTabEnabled(1,False)
                globalUI.tabWidget_3.setTabEnabled(0,True)
                if  len(HamnosysString)>0:
                    HamnosysString.pop()
                if len(HamnosysStringPreviousState)>0:
                    globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))
                globalUI.tabWidget_3.setCurrentWidget(globalUI.tabWidget_3.findChild(QWidget, "tab_7"))
                 

        elif currentTab == 3:
            currentSubTab = globalUI.tabWidget_5.currentIndex()
            if currentSubTab ==0:
                globalUI.progressBar.setValue(6)
                globalUI.tabWidget_5.setTabEnabled(0,False)
                globalUI.tabWidget.setTabEnabled(3,False)
                globalUI.tabWidget.setTabEnabled(2,True)
                globalUI.tabWidget_3.setTabEnabled(1,True)
                if  len(HamnosysString)>0:
                    if HamnosysString[len(HamnosysString)-2] in ["",""]:
                        HamnosysString.pop(len(HamnosysString)-2)
                    else:
                        HamnosysString.pop()
                if len(HamnosysStringPreviousState)>0:
                    globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))

                globalUI.tabWidget.setCurrentWidget(globalUI.tabWidget.findChild(QWidget, "tab"))
                globalUI.tabWidget_3.setCurrentWidget(globalUI.tabWidget_3.findChild(QWidget, "tab_8"))

            elif currentSubTab ==1:
                global Movement_part
                global Movement_type
                globalUI.progressBar.setValue(7)
               
                if Movement_part ==1 or Movement_type==4:
                    globalUI.tabWidget_5.setTabEnabled(1,False)
                    globalUI.tabWidget_5.setTabEnabled(0,True)
                    globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_19"))

                if Movement_part in [2,3]:
                    if  len(HamnosysString)>0:
                        HamnosysString.pop()
                    if len(HamnosysStringPreviousState)>0:
                        globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))
                    Movement_part = 1
                    self.setRadioIconsInGui('static/HmnosysIMGs/Movements/Straigt_movement_types',self.rbs_movements)
                    globalUI.tabWidget_5.setTabEnabled(1,False)
                    globalUI.tabWidget_5.setTabEnabled(2,True)
                    globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_16"))
                
                

                

            elif currentSubTab ==2:
                globalUI.progressBar.setValue(7)
                globalUI.tabWidget_5.setTabEnabled(2,False)
                globalUI.tabWidget_5.setTabEnabled(1,True)
                if  len(HamnosysString)>0:
                    HamnosysString.pop()
                if len(HamnosysStringPreviousState)>0:
                    globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))

                globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_12"))        

            elif currentSubTab ==3:
                currentMiniTab = globalUI.tabWidget_6.currentIndex()
                if currentMiniTab==0:
                    if Movement_type==6:
                        globalUI.tabWidget_6.setTabEnabled(0,False)
                        globalUI.tabWidget_5.setTabEnabled(3,False)
                        globalUI.tabWidget_5.setTabEnabled(0,True)
                        if  len(HamnosysString)>0:
                            HamnosysString.pop()
                        if len(HamnosysStringPreviousState)>0:
                            globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))

                        globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_19"))

                    else:
                        globalUI.tabWidget_6.setTabEnabled(0,False)
                        globalUI.tabWidget_5.setTabEnabled(3,False)
                        globalUI.tabWidget_5.setTabEnabled(2,True)
                        if  len(HamnosysString)>0:
                            HamnosysString.pop()
                        if len(HamnosysStringPreviousState)>0:
                            globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))

                        globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_16"))

                elif currentMiniTab==1:
                    globalUI.tabWidget_6.setTabEnabled(1,False)
                    globalUI.tabWidget_6.setTabEnabled(0,True)
                    if  len(HamnosysString)>0:
                        HamnosysString.pop()
                    if len(HamnosysStringPreviousState)>0:
                        globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))

                    globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_14"))

                elif currentMiniTab==2:
                    globalUI.tabWidget_6.setTabEnabled(2,False)
                    globalUI.tabWidget_6.setTabEnabled(1,True)
                    if  len(HamnosysString)>0:
                        HamnosysString.pop()
                    if len(HamnosysStringPreviousState)>0:
                        globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))

                    globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_15"))

                elif currentMiniTab==3:
                    globalUI.tabWidget_6.setTabEnabled(3,False)
                    globalUI.tabWidget_6.setTabEnabled(2,True)
                    if  len(HamnosysString)>0:
                        HamnosysString.pop()
                    if len(HamnosysStringPreviousState)>0:
                        globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))

                    globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_17"))

                elif currentMiniTab==4:
                    globalUI.tabWidget_6.setTabEnabled(4,False)
                    globalUI.tabWidget_6.setTabEnabled(3,True)
                    if  len(HamnosysString)>0:
                        HamnosysString.pop()
                    if len(HamnosysStringPreviousState)>0:
                        globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))

                    globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_20"))

                elif currentMiniTab==5:
                    globalUI.tabWidget_6.setTabEnabled(5,False)
                    globalUI.tabWidget_6.setTabEnabled(4,True)
                    if  len(HamnosysString)>0:
                        HamnosysString.pop()
                    if len(HamnosysStringPreviousState)>0:
                        globalUI.hamnoLineEdit.setText("".join(HamnosysStringPreviousState.pop()))

                    globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_21"))




    def setRadioIconsInGui(self,location,wigetList):
        file_names = [os.path.splitext(f)[0] for f in os.listdir(location) if os.path.isfile(os.path.join(location, f))]
        file_names.sort()
        i=0
        for img in file_names:
            wigetList[i].setVisible(True)
            ico = QIcon(location+"/"+img)
            wigetList[i].setIcon(ico)
            wigetList[i].setIconSize(QSize(100, 100))
            i=i+1
                        
        for k in range (i,len(wigetList)):
            wigetList[k].setVisible(False)



    def buttonNextClicked(self):
        global HamnosysStringPreviousState
        global HamnosysString
        global prev
        currentTab = globalUI.tabWidget.currentIndex()
        currentSubTab = None
        global c0cs0
        global c0cs1
        global base_locat
        

        if currentTab==0:
            currentSubTab = globalUI.tabWidget_2.currentIndex()
            if currentSubTab == 0:
                globalUI.progressBar.setValue(2)
                globalUI.pb_prev.setDisabled(False)
                j=1
                globalUI.tabWidget_2.setTabEnabled(1,True)
                globalUI.tabWidget_2.setTabEnabled(0,False)
                for wgt in self.rbs_hs:
                    if wgt.isChecked()==True:
                        prev = j
                        c0cs0 = j
                        HamnosysStringPreviousState.append(HamnosysString.copy())
                        HamnosysString.append(self.bh[j-1])
                        globalUI.hamnoLineEdit.setText("".join(HamnosysString))
                        self.setRadioIconsInGui(('static/HmnosysIMGs/Handshape'+str(j)),self.rbs_hs_m)
                    j=j+1
                globalUI.tabWidget_2.setCurrentWidget(globalUI.tabWidget_2.findChild(QWidget, "tab_6"))  


            elif currentSubTab ==1:
                j=1
                globalUI.progressBar.setValue(3)
                globalUI.tabWidget_2.setTabEnabled(2,True)
                globalUI.tabWidget_2.setTabEnabled(1,False)
                #global prev
                
                for wgt2 in self.rbs_hs_m:
                    if wgt2.isChecked()==True:
                        HamnosysStringPreviousState.append(HamnosysString.copy())
                        if  len(HamnosysString)>0:
                            HamnosysString.pop()
                        HamnosysString.append(self.hx[prev-1][j-1])
                        globalUI.hamnoLineEdit.setText("".join(HamnosysString))
                        c0cs1 = j 
                    j=j+1
                
                path_new= 'static/HmnosysIMGs/other_hand_shapes/H'+str(c0cs0)+'/H'+str(c0cs0)+'M'+str(c0cs1)
                #print(path_new)
                global other_shape_state
                try:
                    self.setRadioIconsInGui(path_new,self.rbs_hs_o)
                    globalUI.tabWidget_2.setCurrentWidget(globalUI.tabWidget_2.findChild(QWidget, "tab_18"))
                    other_shape_state = True
                except:
                    other_shape_state = False
                    globalUI.progressBar.setValue(4)
                    globalUI.tabWidget_2.setTabEnabled(2,False)
                    globalUI.tabWidget_2.setTabEnabled(3,True)
                    globalUI.tabWidget_2.setCurrentWidget(globalUI.tabWidget_2.findChild(QWidget, "tab_4"))

                
                
            elif currentSubTab ==2:
                globalUI.progressBar.setValue(4)
                globalUI.tabWidget_2.setTabEnabled(2,False)
                globalUI.tabWidget_2.setTabEnabled(3,True)
                j=1   
                for wgt in self.rbs_hs_o:
                    if wgt.isChecked()==True:
                        HamnosysStringPreviousState.append(HamnosysString.copy())
                        if  len(HamnosysString)>0:
                            HamnosysString.pop()
                        HamnosysString.append(self.ho[c0cs0-1][c0cs1-1][j-1])
                        globalUI.hamnoLineEdit.setText("".join(HamnosysString))
                        
                    j=j+1
                globalUI.tabWidget_2.setCurrentWidget(globalUI.tabWidget_2.findChild(QWidget, "tab_4"))

                
            elif currentSubTab ==3:
                globalUI.progressBar.setValue(4)
                globalUI.tabWidget.setTabEnabled(1,True)
                globalUI.tabWidget.setTabEnabled(0,False)
                globalUI.tabWidget_2.setTabEnabled(3,False)
                j=1   
                for wgt in self.rbs_hs_f:
                    if wgt.isChecked()==True:
                        HamnosysStringPreviousState.append(HamnosysString.copy())
                        HamnosysString.append(self.efd[j-1])
                        globalUI.hamnoLineEdit.setText("".join(HamnosysString))
                        
                    j=j+1
                globalUI.tabWidget.setCurrentWidget(globalUI.tabWidget.findChild(QWidget, "tab_2"))
 
        elif currentTab == 1:
            globalUI.progressBar.setValue(5)
            globalUI.tabWidget.setTabEnabled(2,True)
            globalUI.tabWidget.setTabEnabled(1,False)
            globalUI.tabWidget_3.setTabEnabled(0,True)
            j=1   
            for wgt in self.rbs_po:
                if wgt.isChecked()==True:
                    HamnosysStringPreviousState.append(HamnosysString.copy())
                    HamnosysString.append(self.palmOri[j-1])
                    globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                j=j+1
            globalUI.tabWidget_3.setCurrentWidget(globalUI.tabWidget_3.findChild(QWidget, "tab_7"))

        elif currentTab == 2:
            currentSubTab = globalUI.tabWidget_3.currentIndex()
            if currentSubTab == 0:
                globalUI.progressBar.setValue(6)
                globalUI.tabWidget_3.setTabEnabled(0,False)
                globalUI.tabWidget_3.setTabEnabled(1,True)

                j=(globalUI.tabWidget_4.currentIndex()*18)+1
                for i in range(j-1,len(self.rbs_locat)):
                    if self.rbs_locat[i].isChecked()==True:
                        HamnosysStringPreviousState.append(HamnosysString.copy())
                        HamnosysString.append(self.locatHam[j-1])
                        globalUI.hamnoLineEdit.setText("".join(HamnosysString)) 
                        break
                    j=j+1
                
                
                base_locat=j
                path_s1='static/HmnosysIMGs/Location_mod/S'
                if base_locat in [1,2,3,8,9,13,22,23,24]:
                    path_s1=path_s1+'1'
                elif base_locat in [13,19,15,21,18,16,17,20,14]:
                    path_s1=path_s1+'2'
                elif base_locat in [4,7,5,6,10,11,12,25]:
                    path_s1=path_s1+'3'
                elif base_locat in [26,27,28,29]:
                    path_s1=path_s1+'4'
                elif base_locat in [30,31]:
                    path_s1=path_s1+'5'
                elif base_locat in [36,37,38,34,33,32]:
                    path_s1=path_s1+'6'

                
                self.setRadioIconsInGui(path_s1,self.rbs_locat_m)
                globalUI.tabWidget_3.setCurrentWidget(globalUI.tabWidget_3.findChild(QWidget, "tab_8"))

            elif currentSubTab ==1:
                globalUI.progressBar.setValue(7)
                globalUI.tabWidget_3.setTabEnabled(1,False)
                globalUI.tabWidget.setTabEnabled(2,False)
                globalUI.tabWidget.setTabEnabled(3,True)
                globalUI.tabWidget_5.setTabEnabled(0,True)
                j=1   
                for wgt in self.rbs_locat_m:
                    if wgt.isChecked()==True:
                        HamnosysStringPreviousState.append(HamnosysString.copy())
                        if base_locat in [1,2,3,8,9,13,22,23,24,19,15,21,18,16,17,20,14,4,7,5,6,10,11,12,25,26,27,28,29]:
                            temp = ""
                            if (j==1 or j==2) and len(HamnosysString)>0:
                                temp = HamnosysString.pop()
                                HamnosysString.append(self.locatMod[j-1])
                                HamnosysString.append(temp)
                            
                            elif j in [3,4,5]:
                                HamnosysString.append(self.locatMod[j-1])

                        elif base_locat in [30,31]:
                            temp = ""
                            if (j==4) and len(HamnosysString)>0:
                                temp = HamnosysString.pop()
                                HamnosysString.append(self.locatMod2[j-1])
                                HamnosysString.append(temp)
                            
                            elif j in [1,2,3]:
                                HamnosysString.append(self.locatMod2[j-1])

                        elif base_locat in [36,37,38,34,33,32]:
                            temp = ""
                            if (j in [4,5]) and len(HamnosysString)>0:
                                temp = HamnosysString.pop()
                                HamnosysString.append(self.locatMod3[j-1])
                                HamnosysString.append(temp)
                            
                            elif j in [1,2,3,6]:
                                HamnosysString.append(self.locatMod3[j-1])


                        elif base_locat in [35,36,37,38,34,33,32]:
                            pass
                                
                        globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                    j=j+1

                globalUI.tabWidget.setCurrentWidget(globalUI.tabWidget.findChild(QWidget, "tab_3"))
                globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_19"))


        elif currentTab == 3:
            global Movement_type
            global Movement_part
            currentSubTab = globalUI.tabWidget_5.currentIndex()
            if currentSubTab == 0:
                globalUI.progressBar.setValue(8)
                #globalUI.pb_Next.setDisabled(True)
                #globalUI.pushButton.setDisabled(False)
                j=1   
                for wgt in self.rbs_movement_type:
                    if wgt.isChecked()==True:
                        Movement_type = j
                        Movement_part = 1
                        if Movement_type in [1,2,3]:
                            self.setRadioIconsInGui('static/HmnosysIMGs/Movements/Straigt_movement_types',self.rbs_movements)
                            globalUI.tabWidget_5.setTabEnabled(0,False)
                            globalUI.tabWidget_5.setTabEnabled(1,True)
                            globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_12"))
                        elif Movement_type==4:
                            self.setRadioIconsInGui('static/HmnosysIMGs/Movements/Circular_movement_types',self.rbs_movements)
                            globalUI.tabWidget_5.setTabEnabled(0,False)
                            globalUI.tabWidget_5.setTabEnabled(1,True)
                            globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_12"))
                        elif Movement_type==7:
                            self.setRadioIconsInGui('static/HmnosysIMGs/Movements/writs_forearm',self.rbs_movements)
                            globalUI.tabWidget_5.setTabEnabled(0,False)
                            globalUI.tabWidget_5.setTabEnabled(1,True)
                            globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_12"))
                        
                        elif Movement_type == 6:
                            globalUI.tabWidget_5.setTabEnabled(0,False)
                            globalUI.tabWidget_5.setTabEnabled(3,True)
                            globalUI.tabWidget_6.setTabEnabled(0,True)
                            HamnosysStringPreviousState.append(HamnosysString.copy())
                            HamnosysString.append("")
                            globalUI.hamnoLineEdit.setText("".join(HamnosysString))
                            globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_13"))
                            globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_14"))

                        elif Movement_type == 9:
                            globalUI.tabWidget_5.setTabEnabled(0,False)
                            globalUI.tabWidget_5.setTabEnabled(3,True)
                            globalUI.tabWidget_6.setTabEnabled(0,True)
                            globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_13"))
                            globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_14"))

                        elif Movement_type == 5:
                            globalUI.tabWidget_5.setTabEnabled(0,False)
                            globalUI.tabWidget.setTabEnabled(0,True)
                            globalUI.tabWidget_2.setTabEnabled(0,True)
                            HamnosysStringPreviousState.append(HamnosysString.copy())
                            HamnosysString.append("")
                            globalUI.hamnoLineEdit.setText("".join(HamnosysString))
                            globalUI.tabWidget.setCurrentWidget(globalUI.tabWidget.findChild(QWidget, "widget"))
                            globalUI.tabWidget_2.setCurrentWidget(globalUI.tabWidget_2.findChild(QWidget, "tab_5"))
                    j=j+1

                

            elif currentSubTab == 1:
                globalUI.progressBar.setValue(8)
                if Movement_type in [1,2,3]:
                    j=1
                    if Movement_part == 1:   
                        for wgt in self.rbs_movements:
                            if wgt.isChecked()==True:
                                HamnosysStringPreviousState.append(HamnosysString.copy())
                                HamnosysString.append(self.straightMov[j-1])
                                globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                            j=j+1
                    elif Movement_part ==2:
                        for wgt in self.rbs_movements:
                            if wgt.isChecked()==True:
                                HamnosysStringPreviousState.append(HamnosysString.copy())
                                HamnosysString.append(self.CurvedMov[j-1])
                                globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                            j=j+1
                    elif Movement_part ==3:
                        for wgt in self.rbs_movements:
                            if wgt.isChecked()==True:
                                HamnosysStringPreviousState.append(HamnosysString.copy())
                                HamnosysString.append(self.Zigzags[j-1])
                                globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                            j=j+1

                elif Movement_type ==4:
                    j=1
                    for wgt in self.rbs_movements:
                        if wgt.isChecked()==True:
                            HamnosysStringPreviousState.append(HamnosysString.copy())
                            HamnosysString.append(self.CircularMov[j-1])
                            globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                        j=j+1

                elif Movement_type ==7:
                    j=1
                    for wgt in self.rbs_movements:
                        if wgt.isChecked()==True:
                            HamnosysStringPreviousState.append(HamnosysString.copy())
                            HamnosysString.append(self.wristForarm[j-1])
                            globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                        j=j+1



                globalUI.tabWidget_5.setTabEnabled(1,False)
                globalUI.tabWidget_5.setTabEnabled(2,True)
                globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_16"))

            elif currentSubTab ==2:
                globalUI.progressBar.setValue(8)
                if Movement_type in [1,2,3]:
                    j=1   
                    for wgt in self.rbs_movement_mod:
                        if wgt.isChecked()==True:
                            HamnosysStringPreviousState.append(HamnosysString.copy())
                            HamnosysString.append(self.MoveMod[j-1])
                            globalUI.hamnoLineEdit.setText("".join(HamnosysString))
                            break   
                        j=j+1
                    if Movement_part==1:
                        if Movement_type ==1:
                            globalUI.tabWidget_5.setTabEnabled(2,False)
                            globalUI.tabWidget_5.setTabEnabled(3,True)
                            globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_13"))
                            globalUI.tabWidget_6.setTabEnabled(0,True)
                            globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_14"))
                        elif Movement_type ==2:
                            Movement_part= 2
                            self.setRadioIconsInGui('static/HmnosysIMGs/Movements/Curved_movement_types',self.rbs_movements)
                            globalUI.tabWidget_5.setTabEnabled(2,False)
                            globalUI.tabWidget_5.setTabEnabled(1,True)
                            globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_12"))

                        elif Movement_type ==3:
                            Movement_part= 3
                            self.setRadioIconsInGui('static/HmnosysIMGs/Movements/Zigzag_movement_types',self.rbs_movements)
                            globalUI.tabWidget_5.setTabEnabled(2,False)
                            globalUI.tabWidget_5.setTabEnabled(1,True)
                            globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_12"))
                        
                        
                    elif Movement_part ==2 or Movement_part ==3:
                        globalUI.tabWidget_5.setTabEnabled(2,False)
                        globalUI.tabWidget_5.setTabEnabled(3,True)
                        globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_13"))
                        globalUI.tabWidget_6.setTabEnabled(0,True)
                        globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_14"))
                        
                elif  Movement_type in [4,7]:
                    j=1   
                    for wgt in self.rbs_movement_mod:
                        if wgt.isChecked()==True:
                            HamnosysStringPreviousState.append(HamnosysString.copy())
                            HamnosysString.append(self.MoveMod[j-1])
                            globalUI.hamnoLineEdit.setText("".join(HamnosysString))
                            break   
                        j=j+1
                    globalUI.tabWidget_5.setTabEnabled(2,False)
                    globalUI.tabWidget_5.setTabEnabled(3,True)
                    globalUI.tabWidget_5.setCurrentWidget(globalUI.tabWidget_5.findChild(QWidget, "tab_13"))
                    globalUI.tabWidget_6.setTabEnabled(0,True)
                    globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_14"))

            elif currentSubTab ==3:
                currentMiniTab = globalUI.tabWidget_6.currentIndex()
                if currentMiniTab==0:
                    globalUI.tabWidget_6.setTabEnabled(1,True)
                    globalUI.tabWidget_6.setTabEnabled(0,False)
                    j=1   
                    for wgt in self.rbs_doubleDirect:
                        if wgt.isChecked()==True:
                            HamnosysStringPreviousState.append(HamnosysString.copy())
                            HamnosysString.append(self.DoubleDirection[j-1])
                            globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                        j=j+1
                    globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_15"))

                elif currentMiniTab==1:
                    globalUI.tabWidget_6.setTabEnabled(2,True)
                    globalUI.tabWidget_6.setTabEnabled(1,False)
                    j=1   
                    for wgt in self.rbs_angleBound_one:
                        if wgt.isChecked()==True:
                            HamnosysStringPreviousState.append(HamnosysString.copy())
                            HamnosysString.append(self.AngleBound[j-1])
                            globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                        j=j+1
                    globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_17"))

                elif currentMiniTab==2:
                    globalUI.tabWidget_6.setTabEnabled(3,True)
                    globalUI.tabWidget_6.setTabEnabled(2,False)
                    j=1   
                    for wgt in self.rbs_angleBound_two:
                        if wgt.isChecked()==True:
                            HamnosysStringPreviousState.append(HamnosysString.copy())
                            HamnosysString.append(self.AngleBound[j-1])
                            globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                        j=j+1
                    globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_20"))

                elif currentMiniTab==3:
                    globalUI.tabWidget_6.setTabEnabled(4,True)
                    globalUI.tabWidget_6.setTabEnabled(3,False)
                    j=1   
                    for wgt in self.rbs_modality:
                        if wgt.isChecked()==True:
                            HamnosysStringPreviousState.append(HamnosysString.copy())
                            HamnosysString.append(self.Modality[j-1])
                            globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                        j=j+1
                    globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_21"))

                elif currentMiniTab==4:
                    globalUI.tabWidget_6.setTabEnabled(5,True)
                    globalUI.tabWidget_6.setTabEnabled(4,False)
                    j=1   
                    for wgt in self.rbs_repetitions:
                        if wgt.isChecked()==True:
                            HamnosysStringPreviousState.append(HamnosysString.copy())
                            HamnosysString.append(self.Repetition[j-1])
                            globalUI.hamnoLineEdit.setText("".join(HamnosysString))   
                        j=j+1
                    globalUI.tabWidget_6.setCurrentWidget(globalUI.tabWidget_6.findChild(QWidget, "tab_22"))

