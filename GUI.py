import sys

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("DKA kalkulaator")
        
        self.button = QPushButton("Arvuta")
        self.button.clicked.connect(self.the_button_was_clicked)
        
        self.setCentralWidget(self.button)
        
    def the_button_was_clicked(self):
        self.button.setText("Juba arvutatud")
        self.button.setEnabled(False)
        
        self.setWindowTitle("katki")



app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()