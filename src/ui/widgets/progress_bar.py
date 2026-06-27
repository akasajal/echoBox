from PySide6.QtCore import (
    Qt,
    Property,
    QPropertyAnimation,
    QEasingCurve
)
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QWidget


class ProgressBar(QWidget):

    def __init__(self):
        super().__init__()

        self._minimum = 0
        self._maximum = 100
        self._value = 0                 #target
        self._display_value = 0         #what's painted

        self.setFixedHeight(16)

        self.animation = QPropertyAnimation(
            self,
            b"progress",
        )

        self.animation.setDuration(180)
        self.animation.setEasingCurve(
            QEasingCurve.OutCubic
        )

    def getProgress(self):
        return self._display_value

    def setProgress(self, value):
        self._display_value = value
        self.update()

    progress = Property(
        float,
        getProgress,
        setProgress,
    )

    def setRange(self, minimum, maximum):
        self._minimum = minimum
        self._maximum = maximum
        self.update()

    def setMinimum(self, minimum):
        self._minimum = minimum
        self.update()

    def setMaximum(self, maximum):
        self._maximum = maximum
        self.update()

    def setValue(self, value):
        value = max(
            self._minimum,
            min(value, self._maximum),
        )
        self._value = value
        self.animation.stop()
        self.animation.setStartValue(
            self._display_value
        )
        self.animation.setEndValue(
            value
        )
        self.animation.start()

    def value(self):
        return self._value

    def minimum(self):
        return self._minimum

    def maximum(self):
        return self._maximum

    def reset(self):
        self._value = self._minimum
        self.update()

    def setTextVisible(self, visible):
        """
        Compatibility with QProgressBar.

        Custom ProgressBar doesn't display text,
        so this intentionally does nothing.
        """
        pass

    def textVisible(self):
        return False



    def paintEvent(self, event):

        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        radius = self.height() / 2

        # ---------- Background ----------

        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor("#313857"))

        painter.drawRoundedRect(
            self.rect(),
            radius,
            radius,
        )

        # ---------- Progress ----------

        if self._maximum <= self._minimum:
            return

        percent = (
            (self._display_value - self._minimum)
            /
            (self._maximum - self._minimum)
        )

        width = int(self.width() * percent)

        if width <= 0:
            return

        # Always keep rounded ends visible
        width = max(width, int(radius * 2))

        painter.setBrush(QColor("#7AA2F7"))

        painter.drawRoundedRect(
            0,
            0,
            min(width, self.width()),
            self.height(),
            radius,
            radius,
        )