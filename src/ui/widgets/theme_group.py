from PySide6.QtCore import (
    Qt,
    Property,
    QPropertyAnimation,
    QEasingCurve,
    QParallelAnimationGroup,
)
from PySide6.QtGui import QTransform
from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
)

from src.utils.icons import pixmap


class ThemeGroup(QWidget):
    """
    A collapsible section used to group theme buttons
    (e.g. "Dark" / "Light") with a smooth expand/collapse
    animation, similar to a dropdown.
    """

    def __init__(self, title: str, expanded: bool = False):
        super().__init__()

        self._expanded = expanded

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(8)

        # ---------- Header ----------

        self.header = QPushButton()
        self.header.setObjectName("themeGroupHeader")
        self.header.setCursor(Qt.CursorShape.PointingHandCursor)
        self.header.setMinimumHeight(44)
        self.header.clicked.connect(self.toggle)

        header_layout = QHBoxLayout(self.header)
        header_layout.setContentsMargins(14, 0, 14, 0)
        header_layout.setSpacing(10)

        self.title_label = QLabel(title)
        self.title_label.setObjectName("themeGroupTitle")

        self.arrow = QLabel()
        self.arrow.setObjectName("themeGroupArrow")
        self.arrow.setFixedSize(16, 16)
        self._arrow_pixmap = pixmap("right_arrow", size=14, colored=True)
        self.arrow.setPixmap(self._arrow_pixmap)

        header_layout.addWidget(self.title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.arrow)

        outer.addWidget(self.header)

        # ---------- Body ----------

        self.body = QWidget()
        self.body.setObjectName("themeGroupBody")

        self.body_layout = QVBoxLayout(self.body)
        self.body_layout.setContentsMargins(0, 0, 0, 0)
        self.body_layout.setSpacing(10)

        outer.addWidget(self.body)

        # ---------- Animation ----------

        self._arrow_rotation = 0.0
        self._cap_connected = False

        self.animation = QPropertyAnimation(
            self.body,
            b"maximumHeight",
        )
        self.animation.setDuration(220)
        self.animation.setEasingCurve(QEasingCurve.Type.InOutCubic)

        self.arrow_animation = QPropertyAnimation(
            self,
            b"arrowRotation",
        )
        self.arrow_animation.setDuration(220)
        self.arrow_animation.setEasingCurve(QEasingCurve.Type.InOutCubic)

        self.group = QParallelAnimationGroup()
        self.group.addAnimation(self.animation)
        self.group.addAnimation(self.arrow_animation)

        self.body.setMaximumHeight(0 if not expanded else 16777215)
        self._set_arrow_rotation(90.0 if expanded else 0.0)

        self._update_header_state()

    # ---------- Public API ----------

    def add_widget(self, widget: QWidget):
        self.body_layout.addWidget(widget)

    def toggle(self):
        self.set_expanded(not self._expanded)

    def set_expanded(self, expanded: bool, animate: bool = True):

        if expanded == self._expanded:
            return

        self._expanded = expanded
        self._update_header_state()

        target_height = self.body.sizeHint().height() if expanded else 0

        if not animate:
            self.body.setMaximumHeight(
                16777215 if expanded else 0
            )
            self._set_arrow_rotation(90.0 if expanded else 0.0)
            return

        self.group.stop()

        self.animation.setStartValue(self.body.maximumHeight())
        self.animation.setEndValue(target_height)

        self.arrow_animation.setStartValue(self._arrow_rotation)
        self.arrow_animation.setEndValue(90.0 if expanded else 0.0)

        if expanded:
            if not self._cap_connected:
                self.animation.finished.connect(self._lift_height_cap)
                self._cap_connected = True
        else:
            if self._cap_connected:
                self.animation.finished.disconnect(self._lift_height_cap)
                self._cap_connected = False

        self.group.start()

    def is_expanded(self) -> bool:
        return self._expanded

    # ---------- Internals ----------

    def _lift_height_cap(self):
        if self._expanded:
            self.body.setMaximumHeight(16777215)

    def _update_header_state(self):
        self.header.setProperty("expanded", self._expanded)
        self.header.style().unpolish(self.header)
        self.header.style().polish(self.header)

    def _get_arrow_rotation(self):
        return self._arrow_rotation

    def _set_arrow_rotation(self, angle: float):
        self._arrow_rotation = angle

        rotated = self._arrow_pixmap.transformed(
            _rotation_transform(angle),
            Qt.TransformationMode.SmoothTransformation,
        )
        self.arrow.setPixmap(rotated)

    arrowRotation = Property(
        float, _get_arrow_rotation, _set_arrow_rotation
    )


def _rotation_transform(angle: float):
    return QTransform().rotate(angle)