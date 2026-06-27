from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QSlider,
    QLabel,
)
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtCore import Qt, QUrl, QSize

from src.utils.icons import (
    icon,
    PRIMARY,
    DARK,
)

class PlayerBar(QWidget):

    def __init__(self):
        super().__init__()
        self.setObjectName("playerBar")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(90)

        # ── Media backend ──────────────────────────────────────────
        self.player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.player.setAudioOutput(self.audio_output)
        self.audio_output.setVolume(0.8)

        self._duration_ms = 0
        self._seeking = False

        # ── Buttons  (text labels, not emoji) ──────────────────────
        self.rewind_btn = QPushButton()
        self.rewind_btn.setObjectName("playerBtn")
        self.rewind_btn.setIcon(
            icon(
                "rewind",
                color=PRIMARY,
            )
        )
        self.rewind_btn.setIconSize(QSize(16, 16))
        self.rewind_btn.setToolTip("Rewind 10 seconds")

        self.play_btn = QPushButton(" Play")
        self.play_btn.setObjectName("playerPlayBtn")
        self.play_btn.setIcon(
            icon(
                "play",
                color=DARK,
            )
        )
        self.play_btn.setIconSize(QSize(16, 16))
        self.play_btn.setToolTip("Play / Pause")

        self.skip_btn = QPushButton()
        self.skip_btn.setObjectName("playerBtn")
        self.skip_btn.setIcon(
            icon(
                "forward",
                color=PRIMARY,
            )
        )
        self.skip_btn.setIconSize(QSize(16, 16))
        self.skip_btn.setToolTip("Skip 10 seconds")

        btn_row = QHBoxLayout()
        btn_row.setSpacing(8)
        btn_row.setContentsMargins(0, 0, 0, 0)
        btn_row.addStretch()
        btn_row.addWidget(self.rewind_btn)
        btn_row.addWidget(self.play_btn)
        btn_row.addWidget(self.skip_btn)
        btn_row.addStretch()

        # ── Seek slider + time labels ───────────────────────────────
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setObjectName("playerSlider")
        self.slider.setRange(0, 0)
        self.slider.setTracking(True)

        self.elapsed_label = QLabel("0:00")
        self.elapsed_label.setObjectName("playerTime")
        self.elapsed_label.setFixedWidth(36)
        self.elapsed_label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        self.remaining_label = QLabel("0:00")
        self.remaining_label.setObjectName("playerTime")
        self.remaining_label.setFixedWidth(36)
        self.remaining_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        progress_row = QHBoxLayout()
        progress_row.setSpacing(8)
        progress_row.setContentsMargins(0, 0, 0, 0)
        progress_row.addWidget(self.elapsed_label)
        progress_row.addWidget(self.slider, 1)
        progress_row.addWidget(self.remaining_label)

        # ── Main layout ────────────────────────────────────────────
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(8)
        layout.addLayout(btn_row)
        layout.addLayout(progress_row)

        # ── Connections ────────────────────────────────────────────
        self.play_btn.clicked.connect(self._toggle_play)
        self.rewind_btn.clicked.connect(self._rewind)
        self.skip_btn.clicked.connect(self._skip)

        self.slider.sliderPressed.connect(self._on_slider_pressed)
        self.slider.sliderReleased.connect(self._on_slider_released)
        self.slider.sliderMoved.connect(self._on_slider_moved)

        self.player.positionChanged.connect(self._on_position_changed)
        self.player.durationChanged.connect(self._on_duration_changed)
        self.player.playbackStateChanged.connect(self._on_state_changed)

    # ── Public API ─────────────────────────────────────────────────

    def load(self, file_path: str):
        self.player.stop()
        self.player.setSource(QUrl.fromLocalFile(file_path))
        self.play_btn.setText(" Play")
        self.slider.setValue(0)
        self.elapsed_label.setText("0:00")
        self.remaining_label.setText("0:00")

    def stop(self):
        self.player.stop()
        self.play_btn.setText(" Play")

    # ── Slots ──────────────────────────────────────────────────────

    def _toggle_play(self):
        if self.player.playbackState() == QMediaPlayer.PlaybackState.PlayingState:
            self.player.pause()
        else:
            self.player.play()

    def _rewind(self):
        self.player.setPosition(max(0, self.player.position() - 10_000))

    def _skip(self):
        self.player.setPosition(min(self.player.duration(), self.player.position() + 10_000))

    def _on_slider_pressed(self):
        self._seeking = True

    def _on_slider_released(self):
        self._seeking = False
        self.player.setPosition(self.slider.value())

    def _on_slider_moved(self, value):
        self.elapsed_label.setText(self._fmt(value))
        if self._duration_ms:
            self.remaining_label.setText(self._fmt(self._duration_ms - value))

    def _on_position_changed(self, position_ms: int):
        if self._seeking:
            return
        self.slider.setValue(position_ms)
        self.elapsed_label.setText(self._fmt(position_ms))
        if self._duration_ms:
            self.remaining_label.setText(self._fmt(self._duration_ms - position_ms))

    def _on_duration_changed(self, duration_ms: int):
        self._duration_ms = duration_ms
        self.slider.setRange(0, duration_ms)

    def _on_state_changed(self, state):
        if state == QMediaPlayer.PlaybackState.PlayingState:
            self.play_btn.setIcon(
                icon(
                    "pause",
                    color=DARK,
                )
            )
            self.play_btn.setText(" Pause")
        else:
            self.play_btn.setIcon(
                icon(
                    "play",
                    color=DARK,
                )
            )
            self.play_btn.setText(" Play")

    @staticmethod
    def _fmt(ms: int) -> str:
        s = ms // 1000
        return f"{s // 60}:{s % 60:02}"