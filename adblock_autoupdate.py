"""Automatically refresh qutebrowser's adblock lists when they become stale."""

import threading
import time
from pathlib import Path

from qutebrowser.qt.core import QObject, QTimer, pyqtSignal, pyqtSlot

UPDATE_AFTER_HOURS = 24
CHECK_EVERY_MS = 60 * 60 * 1000  # Re-check every hour while running
CACHE_FILES = ("adblock-cache.dat", "blocked-hosts")


class _AutoUpdater(QObject):
    _ready = pyqtSignal()

    def __init__(self) -> None:
        super().__init__()
        self._ready.connect(self._on_ready)
        self._timer = None

    @pyqtSlot()
    def _on_ready(self) -> None:
        from qutebrowser.components import hostblock

        # Components are initialized after config.py runs.
        if hostblock.host_blocker is None:
            QTimer.singleShot(2000, self._on_ready)
            return

        self._update_if_stale()
        self._timer = QTimer(self)
        self._timer.setInterval(CHECK_EVERY_MS)
        self._timer.timeout.connect(self._update_if_stale)
        self._timer.start()

    @pyqtSlot()
    def _update_if_stale(self) -> None:
        from qutebrowser.components import adblockcommands
        from qutebrowser.utils import standarddir

        data_dir = Path(standarddir.data())
        max_age = UPDATE_AFTER_HOURS * 3600
        now = time.time()

        for name in CACHE_FILES:
            try:
                if now - (data_dir / name).stat().st_mtime > max_age:
                    break
            except OSError:
                break
        else:
            return

        adblockcommands.adblock_update()


def start() -> None:
    """Start the background adblock updater (once per qutebrowser session)."""
    from qutebrowser.misc import objects

    if getattr(objects, "_adblock_autoupdater", None) is not None:
        return

    updater = _AutoUpdater()
    objects._adblock_autoupdater = updater

    def trigger() -> None:
        # Wait until the application exists and is fully initialized.
        while objects.qapp is None:
            time.sleep(0.1)
        time.sleep(2)
        updater._ready.emit()

    threading.Thread(
        target=trigger,
        name="adblock-autoupdate",
        daemon=True,
    ).start()
