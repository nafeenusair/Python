import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QHBoxLayout
from PyQt5.QtCore import QTimer, QTime, Qt

class PomodoroWatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time = QTime(0, 25, 0)
        self.watch_label = QLabel("00:00", self)
        self.start_button = QPushButton("Start", self)
        self.pause_button = QPushButton("Pause", self)
        self.reset_button = QPushButton("Reset", self)
        self.iniUI()

    def iniUI(self):
        self.setWindowTitle("Pomodoro Watch")
        self.setGeometry(600, 400, 800, 300)

        vbox = QVBoxLayout()
        self.setLayout(vbox)
        self.watch_label.setAlignment(Qt.AlignCenter)
        vbox.addWidget(self.watch_label)
        hbox = QHBoxLayout()
        hbox.addWidget(self.start_button)
        hbox.addWidget(self.pause_button)
        hbox.addWidget(self.reset_button)
        vbox.addLayout(hbox)


def main():
    app = QApplication(sys.argv)
    watch = PomodoroWatch()
    watch.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

