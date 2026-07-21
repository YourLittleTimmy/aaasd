from PySide6.QtWidgets import QPushButton
from pathlib import Path

class Sidebar_button(QPushButton):
     qss = Path("ui/components/Sidebar/SidebarButtons-style.qss")
     def __init__(self, text, menu_path):
          super().__init__()

          self.text = text
          self.setObjectName("Sidebar-button")
          
          self.menu_path = Path(menu_path)

          self.setBaseSize(20,14)

          self.clicked.connect(
               print("clicked "+ self.text)
          )