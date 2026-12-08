from PyQt5.QtWidgets import *
from PyQt5.QtGui import QPainter, QPen
from PyQt5.QtCore import Qt, QPoint
from lesson_page import lesson_page

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("BluePrint - Learn Perspective Drawing!")
        self.setGeometry(0,0,1100,700)
        self.LessonsCompleted = 0
        self.setup_ui()

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        


        # Sidebar
        sidebar = QWidget()
        sidebar.setFixedWidth(400)
        sidebar.setStyleSheet("background-color: #292638")
        side_layout = QVBoxLayout(sidebar)
        logo = QLabel("📐 BluePrint")
        logo.setStyleSheet(
            "color: white; font-size: 25px; font-weight: bold;"
        )
        side_layout.addWidget(logo)
        side_layout.addSpacing(30)
        buttons = [
                  "Dashboard",
                  "Lessons",
                  "Practice",
                ]
        for name in buttons:
            btn = QPushButton(name)
            btn.setFixedHeight(45)
            btn.setStyleSheet("""
                QPushButton {
                    color: white;
                    background: transparent;
                    text-align: left;
                    padding-left: 20px;
                    font-size: 15px;
                    border: none;
                }
                QPushButton:hover {
                    background-color: #49435c;
                    border-radius: 8px;
                }
            """)
            side_layout.addWidget(btn)
            btn.clicked.connect(lambda checked, i=buttons.index(name): self.pages.setCurrentIndex(i))
        side_layout.addStretch()

        # Sidebar Directory
        self.pages = QStackedWidget()
        self.pages.addWidget(self.DashboardPage())
        self.pages.addWidget(self.LearnPage())
        self.pages.addWidget(self.WorkspacePage())
        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.pages)

    def DashboardPage(self):
        page = QWidget()
        layout = QGridLayout(page)
        label = QLabel("Welcome to BluePrint!")
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label, 0, 0)
        return page
    def LearnPage(self):
        page = QWidget()
        LearnPagelayout = QVBoxLayout(page)
        label = QLabel("Learn Perspective Drawing")
        label.setAlignment(Qt.AlignCenter)
        LearnPagelayout.addWidget(label)
        setup_LessonPage = lesson_page(LearnPagelayout)
        return page
    def WorkspacePage(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        label = QLabel("Practice Your Skills")
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)
        return page
