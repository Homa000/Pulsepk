import sys, random
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont, QColor, QPainter
from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QLineEdit, QMessageBox, QSlider)

EXIT_CODE = "7391"

class PulseMassage(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pulse massage")
        self.setMinimumSize(900, 600)
        self.setStyleSheet("""
            QWidget { background:#080808; color:#f2eeee; }
            QLabel#title { color:#ff3038; font-size:42px; font-weight:900; letter-spacing:4px; }
            QLabel#muted { color:#a99b9b; font-size:13px; }
            QLabel#alert { color:#ff4148; font-size:18px; font-weight:bold; }
            QLineEdit { background:#160d0e; border:1px solid #9e2028; border-radius:9px;
                        padding:13px; color:white; font-size:18px; }
            QPushButton { background:#9f1721; border:1px solid #ff4650; border-radius:9px;
                          padding:12px 20px; color:white; font-weight:bold; }
            QPushButton:hover { background:#c32230; }
            QPushButton#secondary { background:#171313; border:1px solid #663036; }
            QSlider::groove:horizontal { height:6px; background:#442025; border-radius:3px; }
            QSlider::handle:horizontal { background:#ff3945; width:15px; margin:-5px 0; border-radius:7px; }
        """)
        self.fullscreen = False
        self.glitch_on = True
        self.messages = [
            "UNKNOWN SIGNAL DETECTED",
            "CONNECTION UNSTABLE",
            "DO NOT TRUST THE STATIC",
            "SYSTEM INTEGRITY: UNKNOWN",
            "SOMETHING IS WATCHING"
        ]
        self.build_ui()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.flicker)
        self.timer.start(1800)

    def build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(42, 30, 42, 30)
        root.setSpacing(18)

        top = QHBoxLayout()
        brand = QLabel("PULSE MASSAGE")
        brand.setStyleSheet("color:#ff343d;font-size:17px;font-weight:900;letter-spacing:2px;")
        status = QLabel("● HORROR DEMO")
        status.setStyleSheet("color:#ff555b;font-size:12px;font-weight:bold;")
        top.addWidget(brand); top.addStretch(); top.addWidget(status)
        root.addLayout(top)

        root.addStretch(1)
        title = QLabel("SYSTEM LOCKED")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignCenter)
        root.addWidget(title)

        self.alert = QLabel("UNKNOWN SIGNAL DETECTED")
        self.alert.setObjectName("alert")
        self.alert.setAlignment(Qt.AlignCenter)
        root.addWidget(self.alert)

        subtitle = QLabel("YOU ARE NOT ALONE.")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color:#ddd;font-size:20px;letter-spacing:3px;")
        root.addWidget(subtitle)

        code_label = QLabel("DEMO ACCESS CODE")
        code_label.setAlignment(Qt.AlignCenter)
        code_label.setObjectName("muted")
        root.addWidget(code_label)

        self.code = QLineEdit()
        self.code.setPlaceholderText("Enter code to exit demo")
        self.code.setMaxLength(12)
        self.code.setEchoMode(QLineEdit.Password)
        self.code.setMaximumWidth(360)
        self.code.setAlignment(Qt.AlignCenter)
        root.addWidget(self.code, alignment=Qt.AlignCenter)

        buttons = QHBoxLayout()
        exit_btn = QPushButton("EXIT DEMO")
        exit_btn.clicked.connect(self.check_code)
        self.code.returnPressed.connect(self.check_code)
        buttons.addStretch()
        buttons.addWidget(exit_btn)
        buttons.addStretch()
        root.addLayout(buttons)

        self.hint = QLabel("Demo code: 7391   •   ESC always exits this demonstration")
        self.hint.setObjectName("muted")
        self.hint.setAlignment(Qt.AlignCenter)
        root.addWidget(self.hint)

        root.addStretch(1)
        settings = QHBoxLayout()
        self.full_btn = QPushButton("Toggle fullscreen")
        self.full_btn.setObjectName("secondary")
        self.full_btn.clicked.connect(self.toggle_fullscreen)
        self.glitch_btn = QPushButton("Glitch: ON")
        self.glitch_btn.setObjectName("secondary")
        self.glitch_btn.clicked.connect(self.toggle_glitch)
        settings.addWidget(self.full_btn)
        settings.addWidget(self.glitch_btn)
        settings.addStretch()
        settings.addWidget(QLabel("Effect speed"))
        self.speed = QSlider(Qt.Horizontal)
        self.speed.setRange(700, 5000)
        self.speed.setValue(1800)
        self.speed.setMaximumWidth(150)
        self.speed.valueChanged.connect(self.timer_interval)
        settings.addWidget(self.speed)
        root.addLayout(settings)

        footer = QLabel("PULSE MASSAGE // FICTIONAL HORROR INTERFACE // WINDOWS")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("color:#60494b;font-size:10px;letter-spacing:2px;")
        root.addWidget(footer)

    def check_code(self):
        if self.code.text() == EXIT_CODE:
            self.close()
        else:
            self.alert.setText("ACCESS DENIED — TRY AGAIN")
            self.code.clear()

    def toggle_fullscreen(self):
        if self.isFullScreen():
            self.showNormal()
        else:
            self.showFullScreen()

    def toggle_glitch(self):
        self.glitch_on = not self.glitch_on
        self.glitch_btn.setText("Glitch: " + ("ON" if self.glitch_on else "OFF"))

    def timer_interval(self, value):
        self.timer.setInterval(value)

    def flicker(self):
        if self.glitch_on:
            self.alert.setText(random.choice(self.messages))
            self.setStyleSheet(self.styleSheet() + "")
            QTimer.singleShot(170, lambda: self.alert.setText("UNKNOWN SIGNAL DETECTED"))

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()
        else:
            super().keyPressEvent(event)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setApplicationName("Pulse massage")
    window = PulseMassage()
    window.show()
    sys.exit(app.exec())
