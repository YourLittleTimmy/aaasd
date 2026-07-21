from PySide6.QtWidgets import QVBoxLayout

class Sidebar(QVBoxLayout):
     def __init__(self, parent):
          super().__init__()
          
          self.elements = []
          self.setObjectName("Sidebar")


          self.addSpacing(5)


     def __add__(self, *elements):
          for element in elements:
               self.addItem(element)

