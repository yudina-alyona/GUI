import sys
import os
import PyQt5
from pathlib import Path
from PyQt5.QtCore import QObject, QTimer, QUrl, pyqtSignal, pyqtSlot
from PyQt5.QtWidgets import QApplication
from PyQt5.QtQml import QQmlApplicationEngine

pyqt_dir = os.path.dirname(PyQt5.__file__)
qml_import_path = os.path.join(pyqt_dir, "Qt5", "qml")
if not os.path.exists(qml_import_path):
    qml_import_path = os.path.join(pyqt_dir, "Qt", "qml")
os.environ["QML2_IMPORT_PATH"] = qml_import_path

BASE_DIR = Path(__file__).resolve().parent
SAVE_DIR = BASE_DIR / "autosaves"
SAVE_FILE = SAVE_DIR / "canvas_autosave.png"
SAVE_INTERVAL_MS = 10_000  # 10 секунд

class Interface(QObject):
    # Сигнал, который отправляется в QML для сохранения
    saveRequested = pyqtSignal(str, arguments=["filePath"])

    def __init__(self):
        super().__init__()
        # Создаем папку для сохранений, если её нет
        SAVE_DIR.mkdir(parents=True, exist_ok=True)

        self.timer = QTimer(self)
        self.timer.setInterval(SAVE_INTERVAL_MS)
        self.timer.timeout.connect(self.trigger_save)

    def start_autosave(self):
        self.timer.start()
        print(f"[Backend] Автосохранение включено: каждые {SAVE_INTERVAL_MS // 1000} сек.")
        print(f"[Backend] Папка сохранения: {SAVE_DIR}")

    @pyqtSlot()
    def trigger_save(self):
        # Отправляем сигнал в QML с путем к файлу
        self.saveRequested.emit(str(SAVE_FILE))

    @pyqtSlot(bool, str)
    def save_result(self, success, file_path):
        # QML вызывает этот метод, чтобы сообщить, сохранилось ли всё успешно
        if success:
            print(f"[Backend] Автосохранение обновлено: {file_path}")
        else:
            print("[Backend] Ошибка автосохранения!")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    interface = Interface()
    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("_backend", interface)

    # Загружаем QML
    engine.load(QUrl.fromLocalFile(str(BASE_DIR / "mainWindow.qml")))

    if not engine.rootObjects():
        print("Ошибка: не удалось загрузить mainWindow.qml")
        sys.exit(1)

    interface.start_autosave()
    sys.exit(app.exec_())