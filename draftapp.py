
import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *

class ArtApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ArtSpace - Learn Art")
        self.setGeometry(100, 100, 1100, 700)

        self.completed = 0
        self.setup_ui()

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Sidebar
        sidebar = QWidget()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("background-color: #292638;")

        side_layout = QVBoxLayout(sidebar)

        logo = QLabel("🎨 ArtSpace")
        logo.setStyleSheet(
            "color: white; font-size: 25px; font-weight: bold;"
        )
        side_layout.addWidget(logo)

        side_layout.addSpacing(30)

        self.pages = QStackedWidget()

        buttons = [
            ("Dashboard", 0),
            ("Lessons", 1),
            ("Practice", 2),
            ("Progress", 3)
        ]

        for name, index in buttons:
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
            btn.clicked.connect(
                lambda checked, i=index: self.pages.setCurrentIndex(i)
            )
            side_layout.addWidget(btn)

        side_layout.addStretch()

        footer = QLabel("Keep creating!")
        footer.setStyleSheet("color: #aaa; padding: 15px;")
        side_layout.addWidget(footer)

        # Main pages
        self.pages.addWidget(self.dashboard_page())
        self.pages.addWidget(self.lessons_page())
        self.pages.addWidget(self.practice_page())
        self.pages.addWidget(self.progress_page())

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.pages)

        self.setStyleSheet("""
            QMainWindow { background-color: #f5f3f7; }
            QLabel { color: #292638; }
        """)

    def dashboard_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(40, 35, 40, 35)

        title = QLabel("Welcome to ArtSpace!")
        title.setStyleSheet("font-size: 30px; font-weight: bold;")

        subtitle = QLabel(
            "Explore your creativity and develop your artistic skills."
        )
        subtitle.setStyleSheet("font-size: 15px; color: #777;")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(35)

        heading = QLabel("Continue Learning")
        heading.setStyleSheet("font-size: 22px; font-weight: bold;")
        layout.addWidget(heading)

        lessons = [
            ("✏️", "Fundamentals of Drawing",
             "Learn basic shapes, lines, and proportions."),
            ("🌈", "Color Theory",
             "Understand colors, contrast, and harmony."),
            ("🖌️", "Painting Techniques",
             "Explore different painting methods.")
        ]

        for icon, name, description in lessons:
            card = QFrame()
            card.setStyleSheet("""
                QFrame {
                    background: white;
                    border-radius: 12px;
                }
            """)

            card_layout = QHBoxLayout(card)

            icon_label = QLabel(icon)
            icon_label.setStyleSheet("font-size: 35px;")

            info = QVBoxLayout()

            name_label = QLabel(name)
            name_label.setStyleSheet(
                "font-size: 17px; font-weight: bold;"
            )

            desc_label = QLabel(description)
            desc_label.setStyleSheet("color: #777;")

            info.addWidget(name_label)
            info.addWidget(desc_label)

            card_layout.addWidget(icon_label)
            card_layout.addLayout(info)

            layout.addWidget(card)

        layout.addStretch()
        return page

    def lessons_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(40, 35, 40, 35)

        title = QLabel("Art Lessons")
        title.setStyleSheet("font-size: 30px; font-weight: bold;")
        layout.addWidget(title)

        topics = [
            "Fundamentals of Drawing",
            "Perspective and Depth",
            "Color Theory",
            "Shading and Lighting",
            "Painting Techniques"
        ]

        for topic in topics:
            row = QHBoxLayout()

            label = QLabel("📚  " + topic)
            label.setStyleSheet(
                "background: white; padding: 18px;"
                "font-size: 16px; border-radius: 8px;"
            )

            button = QPushButton("Complete")
            button.clicked.connect(
                lambda checked, b=button: self.complete_lesson(b)
            )
            button.setStyleSheet("""
                QPushButton {
                    background: #7964a8;
                    color: white;
                    padding: 10px;
                    border-radius: 7px;
                }
            """)

            row.addWidget(label, 1)
            row.addWidget(button)
            layout.addLayout(row)

        layout.addStretch()
        return page

    def complete_lesson(self, button):
        if button.text() == "Complete":
            self.completed += 1
            button.setText("Completed ✓")
            button.setEnabled(False)

    def practice_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(40, 35, 40, 35)

        title = QLabel("Drawing Practice")
        title.setStyleSheet("font-size: 30px; font-weight: bold;")

        instructions = QLabel("Use your mouse to draw on the canvas.")
        layout.addWidget(title)
        layout.addWidget(instructions)

        self.canvas = DrawingCanvas()
        layout.addWidget(self.canvas)

        clear_button = QPushButton("Clear Canvas")
        clear_button.clicked.connect(self.canvas.clear_canvas)
        layout.addWidget(clear_button)

        return page

    def progress_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(40, 35, 40, 35)

        title = QLabel("Your Progress")
        title.setStyleSheet("font-size: 30px; font-weight: bold;")

        self.progress_label = QLabel("Completed lessons: 0")
        self.progress_label.setStyleSheet("font-size: 20px;")

        refresh = QPushButton("Refresh Progress")
        refresh.clicked.connect(self.update_progress)

        layout.addWidget(title)
        layout.addSpacing(20)
        layout.addWidget(self.progress_label)
        layout.addWidget(refresh)
        layout.addStretch()

        return page

    def update_progress(self):
        self.progress_label.setText(
            f"Completed lessons: {self.completed}"
        )


class DrawingCanvas(QWidget):
    def __init__(self):
        super().__init__()

        self.setMinimumSize(400, 350)
        self.setStyleSheet(
            "background-color: white; border: 2px solid #ddd;"
        )

        self.image = QImage(
            800, 600, QImage.Format_RGB32
        )
        self.image.fill(Qt.white)

        self.last_point = QPoint()
        self.drawing = False

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.last_point = event.pos()
            self.drawing = True

    def mouseMoveEvent(self, event):
        if self.drawing and event.buttons() & Qt.LeftButton:
            painter = QPainter(self.image)
            painter.setPen(
                QPen(Qt.black, 4, Qt.SolidLine,
                     Qt.RoundCap, Qt.RoundJoin)
            )

            painter.drawLine(
                self.last_point, event.pos()
            )
            painter.end()

            self.last_point = event.pos()
            self.update()

    def mouseReleaseEvent(self, event):
        self.drawing = False

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.drawImage(
            self.rect(),
            self.image
        )

    def clear_canvas(self):
        self.image.fill(Qt.white)
        self.update()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = ArtApp()
    window.show()

    sys.exit(app.exec_())
