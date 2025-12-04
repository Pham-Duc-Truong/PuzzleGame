from PyQt6.QtWidgets import QLabel
from PyQt6.QtCore import pyqtSignal, QPoint

class ClickableLabel(QLabel):
    clicked = pyqtSignal(QPoint)

    def mousePressEvent(self, event):
        self.clicked.emit(event.pos())
        super().mousePressEvent(event)
