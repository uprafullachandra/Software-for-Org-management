import os
from datetime import datetime
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QListWidget,
    QListWidgetItem, QScrollArea, QToolBar, QFileDialog
)
from PyQt6.QtGui import QPixmap, QAction
from PyQt6.QtCore import Qt, QSize


class InboundDocsWindow(QMainWindow):
    SUPPORTED_EXT = (".jpg", ".jpeg", ".png", ".bmp", ".gif")

    def __init__(self, docs_folder="./inbound_docs/"):
        super().__init__()
        self.setWindowTitle("Inbound Docs")
        self.setGeometry(300, 150, 1000, 650)
        self.docs_folder = os.path.abspath(docs_folder)
        os.makedirs(self.docs_folder, exist_ok=True)
        self.zoom_factor = 1.0

        # ---------- UI Setup ----------
        central = QWidget()
        main_layout = QVBoxLayout(central)
        self.setCentralWidget(central)

        # Toolbar
        toolbar = QToolBar()
        toolbar.setIconSize(QSize(20, 20))

        refresh_action = QAction("Refresh", self)
        refresh_action.triggered.connect(self.refresh_list)
        toolbar.addAction(refresh_action)

        zoom_in_action = QAction("Zoom In", self)
        zoom_in_action.triggered.connect(self.zoom_in)
        toolbar.addAction(zoom_in_action)

        zoom_out_action = QAction("Zoom Out", self)
        zoom_out_action.triggered.connect(self.zoom_out)
        toolbar.addAction(zoom_out_action)

        fit_action = QAction("Fit Width", self)
        fit_action.triggered.connect(self.fit_to_width)
        toolbar.addAction(fit_action)

        main_layout.addWidget(toolbar)

        # Content Split
        content_layout = QHBoxLayout()

        # Left list
        self.list_widget = QListWidget()
        self.list_widget.setMinimumWidth(320)
        self.list_widget.itemSelectionChanged.connect(self.on_item_selected)
        content_layout.addWidget(self.list_widget)

        # Right preview
        self.preview_scroll = QScrollArea()
        self.preview_scroll.setWidgetResizable(True)
        self.preview_label = QLabel("No document selected")
        self.preview_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview_label.setStyleSheet("background-color: #fff; border: 1px solid #ddd;")
        self.preview_scroll.setWidget(self.preview_label)
        content_layout.addWidget(self.preview_scroll, stretch=1)
        main_layout.addLayout(content_layout)

        # Bottom status
        self.status_label = QLabel("")
        main_layout.addWidget(self.status_label)

        # Initial load
        self.files = []
        self.refresh_list()

    # ---------- Logic ----------
    def refresh_list(self):
        try:
            names = os.listdir(self.docs_folder)
        except Exception as e:
            self.list_widget.clear()
            self.status_label.setText(f"Error reading folder: {e}")
            return

        images = [n for n in names if n.lower().endswith(self.SUPPORTED_EXT)]
        images.sort(key=lambda n: os.path.getmtime(os.path.join(self.docs_folder, n)), reverse=True)
        self.files = [os.path.join(self.docs_folder, n) for n in images]
        self.list_widget.clear()

        if not self.files:
            placeholder = QListWidgetItem("No images found in ./inbound_docs/")
            placeholder.setFlags(Qt.ItemFlag.NoItemFlags)
            self.list_widget.addItem(placeholder)
            self.preview_label.setText("No document selected")
            self.status_label.setText("0 documents")
            return

        for path in self.files:
            stat = os.stat(path)
            mtime = datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
            filename = os.path.basename(path)
            item = QListWidgetItem(f"{mtime}  —  {filename}")
            item.setData(Qt.ItemDataRole.UserRole, path)
            self.list_widget.addItem(item)

        self.status_label.setText(f"{len(self.files)} document(s) found")
        self.list_widget.setCurrentRow(0)

    def on_item_selected(self):
        items = self.list_widget.selectedItems()
        if not items:
            return
        path = items[0].data(Qt.ItemDataRole.UserRole)
        if not path or not os.path.exists(path):
            self.preview_label.setText("File not found")
            return
        self.show_image(path)

    def show_image(self, path):
        pix = QPixmap(path)
        if pix.isNull():
            self.preview_label.setText("Unable to load image")
            return
        self.current_pixmap = pix
        self.apply_zoom()

    def apply_zoom(self):
        if not hasattr(self, "current_pixmap"):
            return
        pix = self.current_pixmap
        scroll_width = max(200, self.preview_scroll.viewport().width() - 20)
        new_width = int(scroll_width * self.zoom_factor)
        scaled = pix.scaledToWidth(new_width, Qt.TransformationMode.SmoothTransformation)
        self.preview_label.setPixmap(scaled)
        self.preview_label.adjustSize()
        self.status_label.setText(f"Zoom: {self.zoom_factor:.2f}x")

    def zoom_in(self):
        self.zoom_factor = min(self.zoom_factor + 0.2, 5.0)
        self.apply_zoom()

    def zoom_out(self):
        self.zoom_factor = max(self.zoom_factor - 0.2, 0.2)
        self.apply_zoom()

    def fit_to_width(self):
        if not hasattr(self, "current_pixmap"):
            return
        pix = self.current_pixmap
        scroll_width = max(200, self.preview_scroll.viewport().width() - 20)
        if pix.width() == 0:
            return
        self.zoom_factor = max(0.1, min(scroll_width / pix.width(), 5.0))
        self.apply_zoom()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if hasattr(self, "current_pixmap"):
            self.apply_zoom()
