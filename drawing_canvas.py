from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QPainter, QPen
from PyQt5.QtCore import Qt, QPoint
import problem_generator

class drawing_canvas(QWidget):
    def __init__(self, problem):
        super().__init__()
        self.problem = problem
        self.initUI()
        self.setMinimumSize(1690, 1000)

    def initUI(self):
        self.setWindowTitle('Drawing Canvas')
        self.setGeometry(100, 100, 500, 500)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing) #smooth edges
        painter.fillRect(self.rect(), Qt.white) #makes background white

        pen = QPen(Qt.blue, 2, Qt.DashLine)
        painter.setPen(pen)

        vp = self.problem["vp"]