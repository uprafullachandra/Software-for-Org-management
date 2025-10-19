# home_ui.py
import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFrame, QTableWidget, QTableWidgetItem,
    QStatusBar, QVBoxLayout, QHBoxLayout, QGridLayout, QSizePolicy,
    QListWidget, QSpacerItem
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QKeySequence, QFont, QPixmap, QAction, QIcon, QShortcut

# import the floating module windows (ensure these files exist)
from inbound_docs import InboundDocsWindow
from patient import PatientWindow
from drug import DrugWindow


class DummyWindow(QMainWindow):
    def __init__(self, title):
        super().__init__()
        self.setWindowTitle(title)
        self.setGeometry(420, 250, 460, 260)
        label = QLabel(f"This is the '{title}' window", self)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet("font-size: 16px; font-weight: bold; color: #0288d1;")
        self.setCentralWidget(label)


class HomeUIStyle:
    """Shared style constants."""
    BG = "#f5f7fa"
    CARD = "#ffffff"
    ACCENT = "#4fc3f7"    # sky blue
    DARK = "#2e2e2e"
    TEXT = "#333333"

    @staticmethod
    def app_stylesheet():
        return f"""
        QMainWindow {{
            background-color: {HomeUIStyle.BG};
            font-family: Segoe UI, Arial, sans-serif;
            color: {HomeUIStyle.TEXT};
        }}
        /* Topbar */
        .topbar {{
            background-color: {HomeUIStyle.CARD};
            border-bottom: 1px solid #e6eef6;
            border-radius: 8px;
        }}
        QPushButton.primary {{
            background-color: {HomeUIStyle.ACCENT};
            color: white;
            border-radius: 8px;
            padding: 8px 12px;
            font-weight: 700;
        }}
        QPushButton.primary:hover {{ background-color: #2fb3e6; }}
        QPushButton.secondary {{
            background-color: #3a3a3a;
            color: #fff;
            border-radius: 10px;
            padding: 10px;
            font-weight: 700;
        }}
        QFrame.card {{
            background-color: {HomeUIStyle.CARD};
            border-radius: 10px;
            border: 1px solid #e6eef6;
        }}
        QLabel.h1 {{ font-size: 18px; font-weight: 700; color: {HomeUIStyle.DARK}; }}
        QLabel.h2 {{ font-size: 14px; font-weight: 600; color: {HomeUIStyle.DARK}; }}
        QLabel.muted {{ color: #7d8a95; font-size: 12px; }}
        QStatusBar {{ background: transparent; border-top: 1px solid #e6eef6; }}
        QListWidget {{ background: transparent; border: none; }}
        """

class PharmacyUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pharmacy Management System")
        self.setGeometry(100, 100, 1280, 780)
        self.setStyleSheet(HomeUIStyle.app_stylesheet())

        # central container
        central = QWidget()
        central_layout = QVBoxLayout(central)
        central_layout.setSpacing(12)
        central_layout.setContentsMargins(14, 14, 14, 14)
        self.setCentralWidget(central)

        # ---------- Top bar (actions) ----------
        topbar = QFrame()
        topbar.setObjectName("topbar")
        topbar.setProperty("class", "topbar")
        topbar_layout = QHBoxLayout(topbar)
        topbar_layout.setContentsMargins(12, 10, 12, 10)
        topbar_layout.setSpacing(10)

        # Primary action buttons (sky-blue style)
        top_buttons = [
            ("Patient (F3)", self.open_patient_window),
            ("Drug (F5)", self.open_drug_window),
            ("Doctor (F7)", lambda: self.open_dummy_window("Doctor")),
            ("Workflow (F9)", lambda: self.open_dummy_window("Workflow")),
            ("Pickup (F10)", lambda: self.open_dummy_window("Pickup")),
            ("Drop-off (F11)", lambda: self.open_dummy_window("Drop-off")),
            ("New Rx (F12)", lambda: self.open_dummy_window("New Rx")),
            ("Start", lambda: self.open_dummy_window("Start"))
        ]

        for text, handler in top_buttons:
            btn = QPushButton(text)
            btn.setProperty("class", "primary")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(handler)
            btn.setFixedHeight(42)
            btn.setFixedWidth(140)
            topbar_layout.addWidget(btn)

        topbar_layout.addStretch()
        central_layout.addWidget(topbar)

        # ---------- Secondary toolbar (dark) ----------
        toolbar = QFrame()
        toolbar.setProperty("class", "card")
        toolbar.setStyleSheet(f"background-color: {HomeUIStyle.DARK}; padding: 10px; border-radius: 10px;")
        toolbar_layout = QHBoxLayout(toolbar)
        toolbar_layout.setContentsMargins(12, 6, 12, 6)
        toolbar_layout.setSpacing(12)

        toolbar_items = [
            ("Dashboard", lambda: self.open_dummy_window("Dashboard")),
            ("Callbacks", lambda: self.open_dummy_window("Callbacks")),
            ("Followups", lambda: self.open_dummy_window("Followups")),
            ("Notes", lambda: self.open_dummy_window("Notes")),
            ("Inbound Docs", self.open_inbound_docs),
            ("Outbound Fax", lambda: self.open_dummy_window("Outbound Fax")),
            ("Mail", lambda: self.open_dummy_window("Mail")),
            ("Calendar", lambda: self.open_dummy_window("Calendar"))
        ]
        for text, handler in toolbar_items:
            b = QPushButton(text)
            b.setProperty("class", "secondary")
            b.setFixedSize(120, 64)
            b.clicked.connect(handler)
            toolbar_layout.addWidget(b)

        central_layout.addWidget(toolbar)

        # ---------- Main content area: left sidebar + dashboard ---------- 
        content = QHBoxLayout()
        content.setSpacing(14)

        # Left sidebar (actions)
        left_panel = QFrame()
        left_panel.setProperty("class", "card")
        left_panel.setFixedWidth(210)
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(12, 12, 12, 12)
        left_layout.setSpacing(8)

        left_header = QLabel("Quick Actions")
        left_header.setProperty("class", "h2")
        left_layout.addWidget(left_header)

        side_buttons = [
            "Modify Rx", "Reprint Rx", "Cancel Rx", "Modify Specific Rx #",
            "Reprint Specific Rx #", "Counsel Rx"
        ]
        for t in side_buttons:
            sb = QPushButton(t)
            sb.setCursor(Qt.CursorShape.PointingHandCursor)
            sb.setFixedHeight(36)
            sb.setStyleSheet("background-color: #f1f5f8; border: 1px solid #e1eef6; border-radius: 8px;")
            sb.clicked.connect(lambda checked, tt=t: self.open_dummy_window(tt))
            left_layout.addWidget(sb)

        left_layout.addStretch()
        content.addWidget(left_panel)

        # Dashboard cards area (center)
        dashboard_area = QVBoxLayout()
        dashboard_area.setSpacing(12)

        # Top summary cards row
        summary_row = QHBoxLayout()
        summary_row.setSpacing(12)

        # helper to create card
        def make_card(title, subtitle=None, height=140):
            f = QFrame()
            f.setProperty("class", "card")
            l = QVBoxLayout(f)
            l.setContentsMargins(12, 12, 12, 12)
            lbl = QLabel(title)
            lbl.setProperty("class", "h1")
            l.addWidget(lbl)
            if subtitle:
                sub = QLabel(subtitle)
                sub.setProperty("class", "muted")
                l.addWidget(sub)
            l.addStretch()
            f.setFixedHeight(height)
            return f

        summary_row.addWidget(make_card("Today", "Quick summary"))
        summary_row.addWidget(make_card("Work in Progress", "Orders, verifications"))
        summary_row.addWidget(make_card("Pickups", "Ready for pickup"))

        dashboard_area.addLayout(summary_row)

        # Middle content: two-column layout with tables/cards
        mid_row = QHBoxLayout()
        mid_row.setSpacing(12)

        # Left big work card
        work_card = QFrame()
        work_card.setProperty("class", "card")
        wv = QVBoxLayout(work_card)
        wv.setContentsMargins(12, 12, 12, 12)
        title = QLabel("Rx Work in Progress")
        title.setProperty("class", "h2")
        wv.addWidget(title)
        table1 = QTableWidget(6, 6)
        table1.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        table1.setHorizontalHeaderLabels(["Overdue", "0-1 hrs", "1-4 hrs", "4+ hrs", "Tomorrow", "Total"])
        table1.verticalHeader().setVisible(False)
        # light placeholder content
        for r in range(6):
            for c in range(6):
                table1.setItem(r, c, QTableWidgetItem(""))
        wv.addWidget(table1)
        mid_row.addWidget(work_card, stretch=3)

        # Right smaller card
        right_col = QVBoxLayout()
        right_top = make_card("Notifications", "Recent alerts", height=200)
        right_mid = make_card("Shortcuts", "Quick links", height=180)
        right_col.addWidget(right_top)
        right_col.addWidget(right_mid)
        mid_row.addLayout(right_col, stretch=1)

        dashboard_area.addLayout(mid_row)

        # Lower row: small stats
        lower_row = QHBoxLayout()
        lower_row.setSpacing(12)
        lower_row.addWidget(make_card("Daily Chart", "Placeholder", height=150))
        lower_row.addWidget(make_card("Trends", "Placeholder", height=150))
        dashboard_area.addLayout(lower_row)

        content.addLayout(dashboard_area, stretch=1)
        central_layout.addLayout(content)

        # ---------- Footer / status ----------
        status = QStatusBar()
        status.showMessage("User: TP (Telus Pharmacist)  |  Modern Dashboard")
        self.setStatusBar(status)

        # keep references to children windows
        self.child_windows = []

        # Keyboard shortcuts
        sc_f3 = QShortcut(QKeySequence("F3"), self)
        sc_f3.activated.connect(self.open_patient_window)
        sc_f5 = QShortcut(QKeySequence("F5"), self)
        sc_f5.activated.connect(self.open_drug_window)

    # ---------- Window openers ----------
    def open_dummy_window(self, title):
        w = DummyWindow(title)
        self.child_windows.append(w)
        w.show()

    def open_inbound_docs(self):
        w = InboundDocsWindow()
        self.child_windows.append(w)
        w.show()

    def open_patient_window(self):
        w = PatientWindow()
        self.child_windows.append(w)
        w.show()

    def open_drug_window(self):
        w = DrugWindow()
        self.child_windows.append(w)
        w.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PharmacyUI()
    window.showMaximized()
    sys.exit(app.exec())
