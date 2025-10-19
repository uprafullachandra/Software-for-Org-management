# drug.py
import os
from datetime import datetime
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QTextEdit, QTableWidget, QTableWidgetItem,
    QGroupBox, QFormLayout, QScrollArea, QFileDialog, QFrame, QSizePolicy
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt, QSize


class DrugWindow(QMainWindow):
    """
    DrugWindow - a modern PyQt6 floating window with drug/product details.
    UI-only (no persistence). Clean, card-like layout similar to the screenshot.
    """

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Drug - Details")
        self.setGeometry(280, 120, 1100, 760)
        self.setStyleSheet(self._base_style())

        # central scrollable area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self.setCentralWidget(scroll)

        main_widget = QWidget()
        scroll.setWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)
        main_layout.setSpacing(12)
        main_layout.setContentsMargins(12, 12, 12, 12)

        # ===== top action row (OK, Save, Scan) =====
        actions = QHBoxLayout()
        btn_ok = QPushButton("OK")
        btn_save = QPushButton("Save")
        btn_scan = QPushButton("Scan")
        for b in (btn_ok, btn_save, btn_scan):
            b.setFixedHeight(36)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
        actions.addWidget(btn_ok)
        actions.addWidget(btn_save)
        actions.addWidget(btn_scan)
        actions.addStretch()
        main_layout.addLayout(actions)

        # ===== top content: left form + right details panel =====
        top_area = QHBoxLayout()
        top_area.setSpacing(12)

        # ---- Left: main drug form (grid / form) ----
        left_card = QGroupBox()
        left_card.setTitle("")
        left_card.setStyleSheet(self._card_style())
        left_layout = QVBoxLayout()
        left_layout.setSpacing(8)

        # Name fields (drug name, generic, DBN)
        name_form = QFormLayout()
        self.drug_name = QLineEdit()
        self.generic_name = QLineEdit()
        self.dbn = QLineEdit()
        self.strength = QLineEdit()
        self.form = QComboBox()
        self.form.addItems(["", "TAB (Tablet)", "CAP (Capsule)", "LIQ (Liquid)", "INJ (Injection)"])
        self.manufacturer = QLineEdit()
        self.drug_type = QComboBox()
        self.drug_type.addItems(["", "Generic", "Brand", "OTC"])

        name_form.addRow("Drug Name:", self.drug_name)
        name_form.addRow("Generic:", self.generic_name)
        name_form.addRow("DBN:", self.dbn)
        name_form.addRow("Strength:", self.strength)
        name_form.addRow("Form:", self.form)
        name_form.addRow("Manufacturer:", self.manufacturer)
        name_form.addRow("Drug Type:", self.drug_type)
        left_layout.addLayout(name_form)

        # Description / equivalents / comments
        desc_group = QGroupBox("Description & Equivalents")
        desc_layout = QVBoxLayout()
        self.description = QTextEdit()
        self.description.setFixedHeight(70)
        desc_layout.addWidget(QLabel("Description:"))
        desc_layout.addWidget(self.description)
        self.equivalents = QTextEdit()
        self.equivalents.setFixedHeight(60)
        desc_layout.addWidget(QLabel("Generic Equivalents:"))
        desc_layout.addWidget(self.equivalents)
        desc_group.setLayout(desc_layout)
        left_layout.addWidget(desc_group)

        # Labels / Packaging options (simple placeholders)
        label_group = QGroupBox("Labels / Packaging")
        label_layout = QFormLayout()
        self.label_default = QComboBox()
        self.label_default.addItems(["Default (Brand)", "Default (Generic)"])
        self.track_lot = QComboBox()
        self.track_lot.addItems(["No", "Yes"])
        label_layout.addRow("Default Label:", self.label_default)
        label_layout.addRow("Track Lot/Batch:", self.track_lot)
        label_group.setLayout(label_layout)
        left_layout.addWidget(label_group)

        left_card.setLayout(left_layout)
        top_area.addWidget(left_card, stretch=3)

        # ---- Right: pricing, small image, actions ----
        right_card = QGroupBox()
        right_card.setTitle("")
        right_card.setStyleSheet(self._card_style())
        right_layout = QVBoxLayout()
        right_layout.setSpacing(10)

        # Price & classification fields
        price_form = QFormLayout()
        self.price_group = QLineEdit()
        self.classification = QLineEdit()
        self.route = QLineEdit()
        price_form.addRow("Price Group:", self.price_group)
        price_form.addRow("Clinical Form:", self.classification)
        price_form.addRow("Route:", self.route)
        right_layout.addLayout(price_form)

        # Drug image area
        img_box = QGroupBox("Product Image")
        img_layout = QVBoxLayout()
        self.img_label = QLabel("No image")
        self.img_label.setFixedSize(180, 120)
        self.img_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.img_label.setStyleSheet("background: #fafafa; border: 1px solid #ddd;")
        img_buttons = QHBoxLayout()
        btn_load = QPushButton("Load")
        btn_del = QPushButton("Delete")
        btn_load.clicked.connect(self._load_image)
        btn_del.clicked.connect(self._delete_image)
        img_buttons.addWidget(btn_load)
        img_buttons.addWidget(btn_del)
        img_buttons.addStretch()
        img_layout.addWidget(self.img_label, alignment=Qt.AlignmentFlag.AlignCenter)
        img_layout.addLayout(img_buttons)
        img_box.setLayout(img_layout)
        right_layout.addWidget(img_box)

        # Right-side quick action list (like the vertical buttons in screenshot)
        actions_box = QGroupBox("Actions")
        actions_layout = QVBoxLayout()
        for t in ["View", "Documents", "Modify Equivalents", "Med/History", "Order History", "Reason Codes"]:
            b = QPushButton(t)
            b.setFixedHeight(34)
            actions_layout.addWidget(b)
        actions_layout.addStretch()
        actions_box.setLayout(actions_layout)
        right_layout.addWidget(actions_box)

        right_card.setLayout(right_layout)
        top_area.addWidget(right_card, stretch=1)
        main_layout.addLayout(top_area)

        # ===== middle area: comments and groups =====
        middle_area = QHBoxLayout()
        # comments
        comments_card = QGroupBox("Comments")
        comments_card.setStyleSheet(self._card_style())
        c_layout = QVBoxLayout()
        self.comments = QTextEdit()
        self.comments.setFixedHeight(80)
        c_layout.addWidget(self.comments)
        comments_card.setLayout(c_layout)
        middle_area.addWidget(comments_card, stretch=2)

        # groups / tags
        groups_card = QGroupBox("Groups")
        g_layout = QVBoxLayout()
        self.groups = QTextEdit()
        self.groups.setFixedHeight(80)
        g_layout.addWidget(self.groups)
        groups_card.setLayout(g_layout)
        middle_area.addWidget(groups_card, stretch=1)

        main_layout.addLayout(middle_area)

        # ===== bottom area: pricing / pack sizes table and tabs =====
        bottom_area = QHBoxLayout()
        # Left: tabs for General/Ordering/UPCs/etc.
        tabs_card = QGroupBox()
        tabs_layout = QVBoxLayout()
        tabs = self._create_tabs()
        tabs_layout.addWidget(tabs)
        tabs_card.setLayout(tabs_layout)
        bottom_area.addWidget(tabs_card, stretch=3)

        # Right: pack/pricing summary
        pricing_card = QGroupBox("Pack Sizes & Pricing")
        pr_layout = QVBoxLayout()
        self.pricing_table = QTableWidget(4, 3)
        self.pricing_table.setHorizontalHeaderLabels(["Pack", "Price", "Wholesale"])
        # populate example rows
        for r, pack in enumerate(["30", "100", "500", "1000"]):
            self.pricing_table.setItem(r, 0, QTableWidgetItem(pack))
            self.pricing_table.setItem(r, 1, QTableWidgetItem("$0.00"))
            self.pricing_table.setItem(r, 2, QTableWidgetItem("$0.00"))
        self.pricing_table.horizontalHeader().setStretchLastSection(True)
        pr_layout.addWidget(self.pricing_table)
        pricing_card.setLayout(pr_layout)
        bottom_area.addWidget(pricing_card, stretch=1)

        main_layout.addLayout(bottom_area)

        # footer status
        footer = QLabel("Drug module (UI-only) — modernized layout")
        footer.setStyleSheet("color: #666; font-size: 12px;")
        main_layout.addWidget(footer)

        # internal state
        self.current_image_path = None

        # expose convenience methods for external usage if required

    # ----------------- Tabs builder -----------------
    def _create_tabs(self):
        from PyQt6.QtWidgets import QTabWidget, QWidget, QFormLayout, QTextEdit, QTableWidget
        tabs = QTabWidget()
        # General
        gen = QWidget()
        gf = QFormLayout()
        gf.addRow("Default Sig:", QLineEdit())
        gf.addRow("Warnings:", QTextEdit())
        gen.setLayout(gf)
        tabs.addTab(gen, "General")

        # Ordering
        ordw = QWidget()
        of = QFormLayout()
        of.addRow("Vendor:", QLineEdit())
        of.addRow("Vendor Code:", QLineEdit())
        ordw.setLayout(of)
        tabs.addTab(ordw, "Ordering")

        # UPCs
        upcw = QWidget()
        upcf = QFormLayout()
        upcf.addRow("UPC:", QLineEdit())
        upcw.setLayout(upcf)
        tabs.addTab(upcw, "UPCs")

        # Pricing / Stock
        stockw = QWidget()
        sf = QFormLayout()
        sf.addRow("On Hand:", QLineEdit())
        sf.addRow("Days Supply:", QLineEdit())
        stockw.setLayout(sf)
        tabs.addTab(stockw, "Stock")

        # Other tabs as placeholders
        tabs.addTab(QWidget(), "Kroll Care")
        tabs.addTab(QWidget(), "Other")
        return tabs

    # ----------------- Image helpers -----------------
    def _load_image(self):
        fn, _ = QFileDialog.getOpenFileName(self, "Load Drug Image", os.getcwd(), "Images (*.png *.jpg *.jpeg *.bmp *.gif)")
        if not fn:
            return
        pix = QPixmap(fn)
        if pix.isNull():
            return
        self.current_image_path = fn
        scaled = pix.scaled(self.img_label.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.img_label.setPixmap(scaled)

    def _delete_image(self):
        self.current_image_path = None
        self.img_label.clear()
        self.img_label.setText("No image")

    # ----------------- Styling -----------------
    def _card_style(self):
        return """
            QGroupBox {
                background-color: #ffffff;
                border: 1px solid #e6e6e6;
                border-radius: 10px;
                padding: 8px;
            }
        """

    def _base_style(self):
        return """
            QWidget {
                background-color: transparent;
                font-family: Segoe UI, Arial, sans-serif;
                font-size: 13px;
            }
            QLineEdit, QComboBox, QTextEdit, QTableWidget {
                padding: 6px;
                border: 1px solid #dcdcdc;
                border-radius: 6px;
                background-color: #ffffff;
            }
            QPushButton {
                background-color: #0078d7;
                color: white;
                border: none;
                padding: 6px 12px;
                border-radius: 8px;
            }
            QPushButton:hover { background-color: #005fa3; }
            QGroupBox { background-color: #fff; }
            QTabWidget::pane { border: 1px solid #e6e6e6; background: #fff; border-radius: 8px; padding: 8px; }
        """
