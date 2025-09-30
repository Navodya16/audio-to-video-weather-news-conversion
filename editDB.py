import os
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QPushButton, QVBoxLayout, QWidget
from PySide6.QtGui import QFont


globalUI = None
path = 'static/SignFiles'
filePath = ''
filename = ''

class EditDB_c:
    def __init__(self,widgets):
        global globalUI
        global path
        globalUI = widgets
        globalUI.lw_dataset.itemPressed.connect(self.onItemClicked)
        globalUI.pb_confirm_delete.clicked.connect(self.onDeleteConfirmClicked)
        globalUI.pb_edit.clicked.connect(self.onEditConfirmClicked)
        globalUI.lineEdit_2.textChanged.connect(self.search)

    
        globalUI.label_2.setText(str(len(os.listdir(path))))
        
        # Loop through all files in the directory
        for file in os.listdir(path):
            if os.path.isfile(os.path.join(path, file)):
                globalUI.lw_dataset.addItem(os.path.splitext(file)[0])
                #print()

    def onItemClicked(self):
        global filePath
        global filename
        currentItem = globalUI.lw_dataset.currentItem().text()
        filename =str(currentItem)
        globalUI.label_10.setText(str(currentItem))
        globalUI.le_name_edit.setText(str(currentItem))
        filePath = path+'/'+str(currentItem)+'.sigml'

        with open(filePath, 'r') as input_file:
            file_content = input_file.read()
            globalUI.tb_sigml.setText(file_content)
            globalUI.te_sigml_edit.setPlainText(file_content)

    def search(self, text):
        globalUI.lw_dataset.clear()
        for file in os.listdir(path):
            if os.path.isfile(os.path.join(path, file)):
                if text in os.path.splitext(file)[0]:
                    globalUI.lw_dataset.addItem(os.path.splitext(file)[0])


    def onDeleteConfirmClicked(self):
        global filePath
        msg_box = QMessageBox()
        msg_box.setWindowTitle("Sawan Alerts")
        msg_box.setIcon(QMessageBox.Warning)
        msg_box.setText("Are you sure you want to delete this entry?")
        msg_box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        response = msg_box.exec()
        success_box = QMessageBox()
        success_box.setWindowTitle("Sawan Alerts")
        success_box.setIcon(QMessageBox.Information)
        if response == QMessageBox.Yes:
            os.remove(filePath)
            globalUI.te_sigml_edit.clear()
            globalUI.tb_sigml.clear()
            globalUI.label_10.clear()
            globalUI.le_name_edit.clear()
            globalUI.lw_dataset.clear()
            globalUI.label_2.setText(str(len(os.listdir(path))))
            for file in os.listdir(path):
                if os.path.isfile(os.path.join(path, file)):
                    globalUI.lw_dataset.addItem(os.path.splitext(file)[0])
            success_box.setText("Entry deleted successfully.")
            success_box.exec()
        else:
            success_box.setText("Entry delete Failed.")
            success_box.exec()


    def onEditConfirmClicked(self):
        global filePath
        global path
        msg_box = QMessageBox()
        msg_box.setWindowTitle("Sawan Alerts")
        msg_box.setIcon(QMessageBox.Warning)
        msg_box.setText("Are you sure you want to Edit this entry?")
        msg_box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        response = msg_box.exec()
        success_box = QMessageBox()
        success_box.setWindowTitle("Sawan Alerts")
        success_box.setIcon(QMessageBox.Information)
        try:
            if response == QMessageBox.Yes:
                newSigml = globalUI.te_sigml_edit.toPlainText()
                with open(filePath, 'w') as file:
                    file.writelines(newSigml)

                newName = globalUI.le_name_edit.text()
                os.rename(filePath, (path + '/' +newName+'.sigml' ))

                globalUI.lw_dataset.clear()
                for file in os.listdir(path):
                    if os.path.isfile(os.path.join(path, file)):
                        globalUI.lw_dataset.addItem(os.path.splitext(file)[0])

                globalUI.label_10.setText(newName)
                globalUI.tb_sigml.setText(newSigml)
                success_box.setText("Entry Edit successfully.")
                success_box.exec()
        except:
            success_box.setText("Entry Edit Failed.")
            success_box.exec()
            




        
       


    
        

        
        
