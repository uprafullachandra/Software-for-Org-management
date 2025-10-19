from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
    QComboBox, QDateEdit, QTextEdit, QPushButton, QTabWidget, QFormLayout, 
    QGroupBox, QScrollArea, QFrame
)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QPixmap


class PatientWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Patient Information")
        self.setGeometry(300, 150, 1000, 700)
        self.setStyleSheet("""
            QWidget {
                background-color: #f7f9fb;
                font-family: Segoe UI;
                font-size: 13px;
            }
            QLineEdit, QComboBox, QTextEdit, QDateEdit {
                background-color: white;
                border: 1px solid #ccc;
                border-radius: 6px;
                padding: 4px;
            }
            QLabel {
                font-weight: 500;
            }
            QPushButton {
                background-color: #0078d7;
                color: white;
                border-radius: 8px;
                padding: 6px 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #005fa3;
            }
            QGroupBox {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 10px;
                margin-top: 10px;
                padding: 10px;
            }
            QTabWidget::pane {
                border: 1px solid #d0d0d0;
                border-radius: 8px;
                background: white;
            }
            QTabBar::tab {
                background: #e9ecef;
                border: 1px solid #ccc;
                padding: 6px 15px;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
            }
            QTabBar::tab:selected {
                background: white;
                border-bottom: none;
            }
        """)

        # Central widget with scroll
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self.setCentralWidget(scroll)

        main_widget = QWidget()
        scroll.setWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)
        main_layout.setSpacing(15)

        # === Patient Header ===
        header = QHBoxLayout()
        self.photo_label = QLabel()
        self.photo_label.setFixedSize(100, 120)
        self.photo_label.setStyleSheet("border: 1px solid #ccc; border-radius: 8px; background: #fff;")
        self.photo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.photo_label.setText("Photo")
        header.addWidget(self.photo_label)

        info_layout = QFormLayout()
        info_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        info_layout.setFormAlignment(Qt.AlignmentFlag.AlignLeft)

        self.first_name = QLineEdit()
        self.last_name = QLineEdit()
        self.dob = QDateEdit()
        self.dob.setCalendarPopup(True)
        self.dob.setDate(QDate.currentDate())
        self.gender = QComboBox()
        self.gender.addItems(["Male", "Female", "Other"])
        self.phone = QLineEdit()
        self.email = QLineEdit()
        self.address = QLineEdit()
        self.city = QLineEdit()
        self.province = QComboBox()
        self.province.addItems(["AB", "BC", "MB", "NB", "NL", "NS", "NT", "NU", "ON", "PE", "QC", "SK", "YT"])
        self.postal = QLineEdit()

        info_layout.addRow("First Name:", self.first_name)
        info_layout.addRow("Last Name:", self.last_name)
        info_layout.addRow("Date of Birth:", self.dob)
        info_layout.addRow("Gender:", self.gender)
        info_layout.addRow("Phone:", self.phone)
        info_layout.addRow("Email:", self.email)
        info_layout.addRow("Address:", self.address)
        info_layout.addRow("City:", self.city)
        info_layout.addRow("Province:", self.province)
        info_layout.addRow("Postal Code:", self.postal)

        header.addLayout(info_layout)
        main_layout.addLayout(header)

        # === Tabs ===
        tabs = QTabWidget()
        tabs.addTab(self._create_general_tab(), "General")
        tabs.addTab(self._create_family_tab(), "Family")
        tabs.addTab(self._create_nursing_tab(), "Nursing Home")
        tabs.addTab(self._create_comm_tab(), "Communication")
        tabs.addTab(self._create_other_tab(), "Other")
        main_layout.addWidget(tabs)

        # === Save / Cancel Buttons ===
        btns = QHBoxLayout()
        btns.addStretch()
        save_btn = QPushButton("Save")
        cancel_btn = QPushButton("Cancel")
        btns.addWidget(save_btn)
        btns.addWidget(cancel_btn)
        main_layout.addLayout(btns)

    # ---------- TABS CREATION ----------
    def _create_general_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)

        med_group = QGroupBox("Medical Information")
        form = QFormLayout()
        form.addRow("Allergies:", QTextEdit())
        form.addRow("Conditions:", QTextEdit())
        form.addRow("Doctor:", QLineEdit())
        form.addRow("Preferred Pharmacy:", QLineEdit())
        med_group.setLayout(form)
        layout.addWidget(med_group)

        plan_group = QGroupBox("Plans / Insurance")
        form2 = QFormLayout()
        form2.addRow("Plan Name:", QLineEdit())
        form2.addRow("Plan Number:", QLineEdit())
        form2.addRow("Cardholder:", QLineEdit())
        plan_group.setLayout(form2)
        layout.addWidget(plan_group)
        return tab

    def _create_family_tab(self):
        tab = QWidget()
        layout = QFormLayout(tab)
        layout.addRow("Spouse Name:", QLineEdit())
        layout.addRow("Children:", QTextEdit())
        layout.addRow("Emergency Contact:", QLineEdit())
        layout.addRow("Emergency Phone:", QLineEdit())
        return tab

    def _create_nursing_tab(self):
        tab = QWidget()
        layout = QFormLayout(tab)
        layout.addRow("Nursing Home Name:", QLineEdit())
        layout.addRow("Room Number:", QLineEdit())
        layout.addRow("Nurse Contact:", QLineEdit())
        layout.addRow("Notes:", QTextEdit())
        return tab

    def _create_comm_tab(self):
        tab = QWidget()
        layout = QFormLayout(tab)
        layout.addRow("Preferred Contact Method:", QComboBox())
        layout.addRow("Language Preference:", QComboBox())
        layout.addRow("Email Opt-in:", QComboBox())
        layout.addRow("Text Opt-in:", QComboBox())
        return tab

    def _create_other_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        notes_group = QGroupBox("Additional Notes")
        notes_layout = QVBoxLayout(notes_group)
        notes_layout.addWidget(QTextEdit())
        layout.addWidget(notes_group)
        return tab
