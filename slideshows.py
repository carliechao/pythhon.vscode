from PyQt5.QtWidgets import *

LESSON_CONTENT = {
    "Introduction to Linear Perspective": {
        "title": "What is Linear Perspective?",
        "content": "Linear perspective is a technique used in art to create the illusion of depth and space on a flat surface. It is based on the principle that parallel lines appear to converge as they recede into the distance, eventually meeting at a single point called the vanishing point."
    },
    "Vanishing Points and Horizon Lines": {
        "title": "Vanishing Points and Horizon Lines",
        "content": "In linear perspective, the vanishing point is the point on the horizon line where parallel lines appear to converge. The horizon line represents the viewer's eye level and is crucial for establishing the perspective in a drawing."
    }
}
class slideshows(QWidget):
    def __init__(self, title, content):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 35, 40, 35)

        title_label = QLabel(title)
        title_label.setStyleSheet("font-size: 30px; font-weight: bold;")
        layout.addWidget(title_label)

        content_label = QLabel(content)
        content_label.setWordWrap(True)
        content_label.setStyleSheet("font-size: 16px;")
        layout.addWidget(content_label)

        layout.addStretch()