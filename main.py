from app import Start
from PyQt5.QtWidgets import QApplication, QMessageBox
from database import Database
import sys

if __name__ =='__main__':
    app = QApplication(sys.argv)
    window = Start()
    window.show()
    app.exec_()

