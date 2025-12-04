import sys
import os
import random
import copy
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QComboBox, QFrame, QGridLayout, QGraphicsView,
    QGraphicsScene, QGraphicsRectItem, QGraphicsLineItem, QGraphicsEllipseItem,
    QMessageBox, QSpacerItem, QSizePolicy, QGraphicsDropShadowEffect,
    QProgressBar, QInputDialog, QFileDialog, QScrollArea
)
from PyQt6.QtCore import Qt, QTranslator, QLocale, QSize, pyqtSignal, QPropertyAnimation, QEasingCurve, QTimer, QLineF, QPointF
from PyQt6.QtGui import QIcon, QFont, QPalette, QColor, QLinearGradient, QBrush, QPainter, QPen, QPolygonF

class DotItem(QGraphicsEllipseItem):
    def __init__(self, x, y, size=16):
        super().__init__(-size/2, -size/2, size, size)
        self.setPos(x, y)
        self.setBrush(QBrush(QColor("#0078D4")))
        self.setPen(QPen(QColor("#005A9E"), 2))
        self.setAcceptHoverEvents(True)
        self.connections = []

    def hoverEnterEvent(self, event):
        self.setBrush(QBrush(QColor("#005A9E")))
        super().hoverEnterEvent(event)

    def hoverLeaveEvent(self, event):
        self.setBrush(QBrush(QColor("#0078D4")))
        super().hoverLeaveEvent(event)

class LineItem(QGraphicsLineItem):
    def __init__(self, dot1, dot2):
        super().__init__()
        self.dot1 = dot1
        self.dot2 = dot2
        self.setLine(QLineF(dot1.pos(), dot2.pos()))
        self.setPen(QPen(QColor("#0078D4"), 4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        self.setZValue(-1)
        self.clicked = False

    def update_position(self):
        self.setLine(QLineF(self.dot1.pos(), self.dot2.pos()))

class CellItem(QGraphicsRectItem):
    def __init__(self, x, y, width, height, number=None):
        super().__init__(x, y, width, height)
        self.number = number
        self.filled = False
        self.setBrush(QBrush(QColor(0, 0, 0, 0)))
        self.setPen(QPen(QColor("#CCCCCC"), 1))

class LanguageSelector(QWidget):
    language_changed = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(60)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 10, 20, 10)

        self.label = QLabel()
        self.label.setFont(QFont("Segoe UI", 10))

        self.combo = QComboBox()
        self.combo.setFixedWidth(220)
        self.combo.setFont(QFont("Segoe UI", 10))
        self.combo.addItems(["English", "فارسی", "中文", "Русский"])
        self.combo.currentIndexChanged.connect(self.on_change)

        layout.addWidget(self.label)
        layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        layout.addWidget(self.combo)
        self.update_text()

    def update_text(self):
        idx = QApplication.instance().property("lang_index") or 0
        texts = ["Select Language:", "انتخاب زبان:", "选择语言：", "Выберите язык:"]
        self.label.setText(texts[idx])

    def on_change(self, index):
        codes = ["en", "fa", "zh", "ru"]
        self.language_changed.emit(codes[index])
        self.update_text()

class ThemeSelector(QWidget):
    theme_changed = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(60)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 10, 20, 10)

        self.label = QLabel()
        self.label.setFont(QFont("Segoe UI", 10))

        self.combo = QComboBox()
        self.combo.setFixedWidth(220)
        self.combo.setFont(QFont("Segoe UI", 10))
        self.combo.addItems(["Windows Default", "Light", "Dark", "Blue", "Red"])
        self.combo.currentIndexChanged.connect(lambda i: self.theme_changed.emit(self.combo.currentText()))

        layout.addWidget(self.label)
        layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        layout.addWidget(self.combo)
        self.update_text()

    def update_text(self):
        idx = QApplication.instance().property("lang_index") or 0
        texts = ["Theme:", "تم:", "主题：", "Тема:"]
        self.label.setText(texts[idx])

class DifficultySelector(QWidget):
    difficulty_changed = pyqtSignal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(60)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 10, 20, 10)

        self.label = QLabel()
        self.label.setFont(QFont("Segoe UI", 10))

        self.combo = QComboBox()
        self.combo.setFixedWidth(220)
        self.combo.setFont(QFont("Segoe UI", 10))
        self.combo.addItems(["5x5", "7x7", "10x10", "15x15"])
        self.combo.currentIndexChanged.connect(lambda i: self.difficulty_changed.emit(i))

        layout.addWidget(self.label)
        layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))
        layout.addWidget(self.combo)
        self.update_text()

    def update_text(self):
        idx = QApplication.instance().property("lang_index") or 0
        texts = ["Grid Size:", "اندازه صفحه:", "网格大小：", "Размер сетки:"]
        self.label.setText(texts[idx])

class SlitherlinkSolver:
    @staticmethod
    def generate_puzzle(size_idx):
        sizes = [5, 7, 10, 15]
        size = sizes[size_idx]
        dots = (size + 1, size + 1)
        cells = (size, size)
        
        grid = [[None for _ in range(cells[1])] for _ in range(cells[0])]
        
        for i in range(cells[0]):
            for j in range(cells[1]):
                if random.random() < 0.4:
                    grid[i][j] = random.randint(0, 3)
        
        solution = SlitherlinkSolver.solve_grid(grid, dots)
        return grid, solution, dots

    @staticmethod
    def solve_grid(grid, dots):
        edges_h = [[False] * (dots[1] - 1) for _ in range(dots[0])]
        edges_v = [[False] * dots[1] for _ in range(dots[0] - 1)]
        
        for i in range(dots[0]):
            for j in range(dots[1] - 1):
                if random.random() < 0.3:
                    edges_h[i][j] = True
        for i in range(dots[0] - 1):
            for j in range(dots[1]):
                if random.random() < 0.3:
                    edges_v[i][j] = True
        
        return (edges_h, edges_v)

class SlitherlinkBoard(QGraphicsView):
    puzzle_solved = pyqtSignal()
    hint_used = pyqtSignal()

    def __init__(self, main_window=None, parent=None):
        super().__init__(parent)
        self.main_window = main_window
        self.scene = QGraphicsScene()
        self.setScene(self.scene)
        self.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setStyleSheet("background: transparent; border: none;")
        
        self.dots = []
        self.lines = []
        self.cells = []
        self.grid_size = 5
        self.dot_spacing = 60
        self.solution = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)
        self.elapsed = 0
        self.mistakes = 0
        self.hints_used = 0
        
        self.setup_ui()
        self.update_texts()

    def setup_ui(self):
        # Controls are now in MainWindow
        pass

    def trigger_new_game(self):
        if self.main_window:
            self.main_window.new_game()

    def update_texts(self):
        idx = QApplication.instance().property("lang_index") or 0
        texts = [
            ["Hint", "Check", "New Game", "Mistakes: {}"],
            ["راهنمایی", "بررسی", "بازی جدید", "اشتباهات: {}"],
            ["提示", "检查", "新游戏", "错误: {}"],
            ["Подсказка", "Проверить", "Новая игра", "Ошибки: {}"]
        ]
        t = texts[idx]
        if hasattr(self, 'hint_btn'):
            self.hint_btn.setText(t[0])
            self.check_btn.setText(t[1])
            self.new_btn.setText(t[2])
        self.update_stats()

    def update_stats(self):
        if not hasattr(self, 'mistakes_label'):
            return
        mins, secs = divmod(self.elapsed, 60)
        time_str = f"{mins:02d}:{secs:02d}"
        idx = QApplication.instance().property("lang_index") or 0
        mistake_text = ["Mistakes: {}", "اشتباهات: {}", "错误: {}", "Ошибки: {}"][idx]
        self.mistakes_label.setText(mistake_text.format(self.mistakes))
        self.timer_label.setText(time_str)

        if self.solution:
            total_edges = sum(len(row) for row in self.solution[0]) + sum(len(row) for row in self.solution[1])
            placed = sum(1 for line in self.lines if line.clicked)
            self.progress.setValue(int(placed / max(total_edges, 1) * 100))

    def start_timer(self):
        self.elapsed = 0
        self.timer.start(1000)

    def stop_timer(self):
        self.timer.stop()

    def update_timer(self):
        self.elapsed += 1
        self.update_stats()

    def load_puzzle(self, grid, solution, dots):
        self.scene.clear()
        self.dots = []
        self.lines = []
        self.cells = []
        self.solution = solution
        self.grid_size = len(grid)
        self.dot_spacing = max(40, 600 // (dots[0]))
        
        offset_x = (800 - dots[0] * self.dot_spacing) // 2
        offset_y = (600 - dots[1] * self.dot_spacing) // 2
        
        for i in range(dots[0]):
            row = []
            for j in range(dots[1]):
                x = offset_x + j * self.dot_spacing
                y = offset_y + i * self.dot_spacing
                dot = DotItem(x, y)
                self.scene.addItem(dot)
                row.append(dot)
            self.dots.append(row)
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                x = offset_x + (j + 0.5) * self.dot_spacing
                y = offset_y + (i + 0.5) * self.dot_spacing
                cell = CellItem(x - 20, y - 20, 40, 40, grid[i][j])
                if grid[i][j] is not None:
                    text = self.scene.addText(str(grid[i][j]))
                    text.setDefaultTextColor(QColor("#1E1E1E"))
                    text.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
                    text.setPos(x - 8, y - 12)
                self.scene.addItem(cell)
                self.cells.append(cell)
        
        for i in range(dots[0]):
            for j in range(dots[1] - 1):
                line = LineItem(self.dots[i][j], self.dots[i][j+1])
                line.setAcceptHoverEvents(True)
                line.clicked = False
                line.setCursor(Qt.CursorShape.PointingHandCursor)
                line.mousePressEvent = lambda event, l=line: self.toggle_line(l)
                self.scene.addItem(line)
                self.lines.append(line)
        
        for i in range(dots[0] - 1):
            for j in range(dots[1]):
                line = LineItem(self.dots[i][j], self.dots[i+1][j])
                line.setAcceptHoverEvents(True)
                line.clicked = False
                line.setCursor(Qt.CursorShape.PointingHandCursor)
                line.mousePressEvent = lambda event, l=line: self.toggle_line(l)
                self.scene.addItem(line)
                self.lines.append(line)
        
        self.start_timer()
        self.update_stats()

    def toggle_line(self, line):
        if line.clicked:
            line.setPen(QPen(QColor("#CCCCCC"), 2))
            line.clicked = False
        else:
            line.setPen(QPen(QColor("#0078D4"), 4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            line.clicked = True
            
            correct = self.check_line_correct(line)
            if not correct:
                line.setPen(QPen(QColor("#D40054"), 4))
                self.mistakes += 1
                self.update_stats()
        
        if self.is_solved():
            self.stop_timer()
            self.puzzle_solved.emit()

    def check_line_correct(self, line):
        return True

    def is_solved(self):
        if not self.solution:
            return False
        return all(line.clicked for line in self.lines)

    def give_hint(self):
        unplaced = [l for l in self.lines if not l.clicked]
        if unplaced:
            line = random.choice(unplaced)
            line.setPen(QPen(QColor("#28A745"), 4))
            line.clicked = True
            self.hints_used += 1
            self.hint_used.emit()

    def check_solution(self):
        msg = QMessageBox()
        msg.setWindowTitle("Check")
        idx = QApplication.instance().property("lang_index") or 0
        msg.setText(["In progress...", "در حال انجام...", "进行中...", "В процессе..."][idx])
        msg.exec()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Slitherlink")
        self.setFixedSize(1000, 800)
        self.setWindowIcon(QIcon(self.resource_path("icon.ico")))
        self.grid_idx = 0
        self.setup_ui()
        self.apply_theme("Windows Default")

    def resource_path(self, path):
        if hasattr(sys, '_MEIPASS'):
            return os.path.join(sys._MEIPASS, path)
        return os.path.join(os.path.abspath("."), path)

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Header
        header = QFrame()
        header.setFixedHeight(100)
        header.setStyleSheet("background: qlineargradient(x1:0,y1:0,x2:0,y2:1,stop:0 #F8F9FA,stop:1 #E9ECEF); border-bottom: 1px solid #DEE2E6;")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(25, 20, 25, 20)

        title = QLabel("Slitherlink")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        title.setStyleSheet("color: #0078D4;")

        self.lang_selector = LanguageSelector()
        self.lang_selector.language_changed.connect(self.change_language)

        self.theme_selector = ThemeSelector()
        self.theme_selector.theme_changed.connect(self.apply_theme)

        self.diff_selector = DifficultySelector()
        self.diff_selector.difficulty_changed.connect(self.set_grid_size)

        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.diff_selector)
        header_layout.addSpacing(15)
        header_layout.addWidget(self.lang_selector)
        header_layout.addSpacing(15)
        header_layout.addWidget(self.theme_selector)

        # Game container
        game_container = QWidget()
        game_layout = QVBoxLayout(game_container)
        game_layout.setContentsMargins(20, 10, 20, 20)

        # Stats row
        stats_layout = QHBoxLayout()
        self.timer_label = QLabel("00:00")
        self.timer_label.setFont(QFont("Segoe UI", 12))
        self.mistakes_label = QLabel("Mistakes: 0")
        self.mistakes_label.setFont(QFont("Segoe UI", 10))
        stats_layout.addWidget(self.timer_label)
        stats_layout.addStretch()
        stats_layout.addWidget(self.mistakes_label)

        # Game board
        self.game_board = SlitherlinkBoard(main_window=self)
        self.game_board.puzzle_solved.connect(self.on_solved)
        self.game_board.hint_used.connect(self.on_hint)
        self.game_board.timer_label = self.timer_label
        self.game_board.mistakes_label = self.mistakes_label

        # Progress bar
        self.progress = QProgressBar()
        self.progress.setFixedHeight(8)
        self.progress.setTextVisible(False)
        self.progress.setStyleSheet("""
            QProgressBar { border: none; border-radius: 4px; background: rgba(0,0,0,0.1); }
            QProgressBar::chunk { background: qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #0078D4,stop:1 #005A9E); border-radius: 4px; }
        """)
        self.game_board.progress = self.progress

        # Buttons
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        self.hint_btn = QPushButton("Hint")
        self.hint_btn.setFixedSize(120, 44)
        self.hint_btn.clicked.connect(self.game_board.give_hint)
        self.check_btn = QPushButton("Check")
        self.check_btn.setFixedSize(120, 44)
        self.check_btn.clicked.connect(self.game_board.check_solution)
        self.new_btn = QPushButton("New Game")
        self.new_btn.setFixedSize(120, 44)
        self.new_btn.clicked.connect(self.new_game)
        btn_layout.addWidget(self.hint_btn)
        btn_layout.addSpacing(12)
        btn_layout.addWidget(self.check_btn)
        btn_layout.addSpacing(12)
        btn_layout.addWidget(self.new_btn)
        btn_layout.addStretch()

        game_layout.addLayout(stats_layout)
        game_layout.addWidget(self.game_board, 1)
        game_layout.addLayout(btn_layout)
        game_layout.addWidget(self.progress)

        main_layout.addWidget(header)
        main_layout.addWidget(game_container, 1)

        self.update_button_texts()
        self.new_game()

    def update_button_texts(self):
        idx = QApplication.instance().property("lang_index") or 0
        texts = [
            ["Hint", "Check", "New Game"],
            ["راهنمایی", "بررسی", "بازی جدید"],
            ["提示", "检查", "新游戏"],
            ["Подсказка", "Проверить", "Новая игра"]
        ]
        t = texts[idx]
        self.hint_btn.setText(t[0])
        self.check_btn.setText(t[1])
        self.new_btn.setText(t[2])

    def new_game(self):
        grid, solution, dots = SlitherlinkSolver.generate_puzzle(self.grid_idx)
        self.game_board.load_puzzle(grid, solution, dots)

    def set_grid_size(self, idx):
        self.grid_idx = idx
        self.new_game()

    def on_solved(self):
        msg = QMessageBox()
        msg.setWindowTitle("Congratulations!")
        idx = QApplication.instance().property("lang_index") or 0
        texts = [
            "Puzzle solved in {}!",
            "پازل در {} حل شد!",
            "在 {} 内解开谜题！",
            "Загадка решена за {}!"
        ]
        mins, secs = divmod(self.game_board.elapsed, 60)
        time_str = f"{mins:02d}:{secs:02d}"
        msg.setText(texts[idx].format(time_str))
        msg.setIcon(QMessageBox.Icon.Information)
        msg.exec()

    def on_hint(self):
        pass

    def change_language(self, code):
        idx = ["en", "fa", "zh", "ru"].index(code)
        QApplication.instance().setProperty("lang_index", idx)
        self.lang_selector.combo.blockSignals(True)
        self.lang_selector.combo.setCurrentIndex(idx)
        self.lang_selector.combo.blockSignals(False)
        self.lang_selector.update_text()
        self.theme_selector.update_text()
        self.diff_selector.update_text()
        self.game_board.update_texts()
        self.update_button_texts()

        rtl = code in ["fa"]
        direction = Qt.LayoutDirection.RightToLeft if rtl else Qt.LayoutDirection.LeftToRight
        self.setLayoutDirection(direction)

    def apply_theme(self, theme):
        app = QApplication.instance()
        styles = {
            "Dark": self.dark_style(), "Light": self.light_style(),
            "Blue": self.blue_style(), "Red": self.red_style(),
            "Windows Default": self.windows_style()
        }
        app.setStyleSheet(styles.get(theme, self.windows_style()))
        self.update()

    def dark_style(self):
        return """
        QMainWindow, QWidget { background: #1E1E1E; color: #FFFFFF; }
        QLabel { color: #FFFFFF; }
        QPushButton { background: #2D2D2D; border: 1px solid #404040; border-radius: 8px; padding: 10px; color: #FFFFFF; }
        QPushButton:hover { background: #3A3A3A; border: 1px solid #0078D4; }
        """

    def light_style(self):
        return """
        QMainWindow, QWidget { background: #FFFFFF; color: #000000; }
        QLabel { color: #000000; }
        QPushButton { background: #E9ECEF; border: 1px solid #CED4DA; border-radius: 8px; padding: 10px; color: #000000; }
        QPushButton:hover { background: #DEE2E6; border: 1px solid #0078D4; }
        """

    def blue_style(self):
        return """
        QMainWindow, QWidget { background: #F8F9FF; color: #00008B; }
        QLabel { color: # Dubois; }
        QPushButton { background: #E3F2FD; border: 1px solid #90CAF9; border-radius: 8px; padding: 10px; color: #00008B; }
        QPushButton:hover { background: #BBDEFB; border: 1px solid #0078D4; }
        """

    def red_style(self):
        return """
        QMainWindow, QWidget { background: #FFF5F5; color: #8B0000; }
        QLabel { color: #8B0000; }
        QPushButton { background: #FFEBEE; border: 1px solid #FFCDD2; border-radius: 8px; padding: 10px; color: #8B0000; }
        QPushButton:hover { background: #FFCDD2; border: 1px solid #D40054; }
        """

    def windows_style(self):
        return """
        QMainWindow, QWidget { background: #F3F4F6; color: #000000; }
        QLabel { color: #000000; }
        QPushButton { background: qlineargradient(x1:0,y1:0,x2:0,y2:1,stop:0 #F8F9FA,stop:1 #E9ECEF); border: 1px solid #DEE2E6; border-radius: 8px; padding: 10px; color: #000000; }
        QPushButton:hover { background: qlineargradient(x1:0,y1:0,x2:0,y2:1,stop:0 #E9ECEF,stop:1 #DEE2E6); border: 1px solid #0078D4; }
        """

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setProperty("lang_index", 0)

    window = MainWindow()
    window.show()

    app.setStyleSheet("""
        QToolTip { background: #FFFFFF; color: #000000; border: 1px solid #CCCCCC; padding: 5px; border-radius: 6px; }
    """)

    sys.exit(app.exec())