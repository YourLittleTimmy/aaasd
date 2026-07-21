from PySide6.QtWidgets import QMainWindow, QGridLayout, QWidget
from PySide6.QtCore import Qt
from pathlib import Path

class MainWindow(QMainWindow):
     def __init__(self):
          super().__init__()


          self.setObjectName("Main_Window")

          self.setWindowFlags(
               Qt.WindowType.WindowFullscreenButtonHint
          )

          self.resize(1200,800)
          self.setMinimumSize(1200,800)

          print("meow")
