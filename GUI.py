import sys

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("DKA calculator")
        self.setMinimumSize(QSize(200, 200))
        self.setMaximumSize(QSize(300, 400))
        
        button = QPushButton("Arvuta")
        button.setCheckable(True)
        button.clicked.connect(self.the_button_was_clicked)
        
        self.setCentralWidget(button)
        
    def the_button_was_clicked(self):
        print("Clicked")



app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()