from PyQt5.QtWidgets import *

class lesson_page(QWidget):
    def __init__(self, layout):
        super().__init__()
        self.completed = 0
        self.init_ui(layout)

    def init_ui(self, layout):

        topics = {
            "Linear Perspective": [
                "Introduction to Linear Perspective",
                "Vanishing Points and Horizon Lines",
                "One-Point Perspective",
                "Two-Point Perspective",
                "Three-Point Perspective",
            ],

            "Shading and Lighting": [
                "Understanding Light Sources",
                "Shading Techniques",
                "Creating Depth with Shadows",
            ],

            "Perspective Contruction": [
                "Duplicating and Mirroring Objects",
                "Scaling Objects in Perspective",
                "Rotating Objects in Perspective",
            ],


            "Curves and Complex Shapes": [
                "Drawing Curved Surfaces in Perspective",
                "Constructing Complex Shapes",
                "Combining Multiple Perspectives",
            ],
        }

        self.stack = QStackedWidget()
        topic_page = QWidget()
        topic_layout = QVBoxLayout(topic_page)

        for index, (topic, lessons) in enumerate(topics.items()):
            topic_btn = QPushButton(f"📚  {topic}")
            topic_btn.setStyleSheet(
                "background: white; padding: 18px;"
                "font-size: 16px; border-radius: 8px;"
            )
            topic_btn.clicked.connect(lambda checked, i=index: self.stack.setCurrentIndex(i+1))
            topic_layout.addWidget(topic_btn)
            topic_layout.addSpacing(10)

            page = QWidget()
            page_layout = QVBoxLayout(page)

            for lesson in lessons:
                lesson_btn = QPushButton(f"   {lesson}")
                lesson_btn.setStyleSheet(
                    "background: white; padding: 18px;"
                    "font-size: 16px; border-radius: 8px;"
                )

                # complete_button = QPushButton("Complete")
                # complete_button.clicked.connect(
                #     lambda checked, b=complete_button: self.complete_lesson(b)
                # )
                # complete_button.setStyleSheet("""
                #     QPushButton {
                #         background: #7964a8;
                #         color: white;
                #         padding: 10px;
                #         border-radius: 7px;
                #     }
                # """)
                page_layout.addWidget(lesson_btn)
                page_layout.addSpacing(5)
            page_layout.addStretch()
            back_btn = QPushButton("Back to Topics")
            back_btn.setStyleSheet(
                "background: #7964a8; color: white; padding: 10px; border-radius: 7px;"
            )
            back_btn.clicked.connect(lambda checked, i=0: self.stack.setCurrentIndex(i))
            page_layout.addWidget(back_btn)
            self.stack.addWidget(page)
        self.stack.insertWidget(0, topic_page)
        layout.addWidget(self.stack)
        self.stack.setCurrentIndex(0)