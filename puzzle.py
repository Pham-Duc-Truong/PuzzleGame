import sys
import csv
from datetime import datetime
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QRadioButton, QGroupBox, QLabel, QTextEdit, QSizePolicy
)
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import QTimer, Qt, QThread, pyqtSignal

from puzzle_logic.ClickableLabel import ClickableLabel
from puzzle_logic.shuffler import shuffle_state_solvable, shuffle_state_easy
from puzzle_logic.heuristic import h1, h3, h4, manhattan, linear_conflict
from puzzle_logic.astar import a_star
from puzzle_logic.idastar import ida_star
from puzzle_logic.render import state_to_image, split_image
from puzzle_logic.save_file import save_solution

class SolverThread(QThread):
    solved = pyqtSignal(object, object, float)
    failed = pyqtSignal(str)

    def __init__(self, start_state, N, heuristic_func, algorithm):
        super().__init__()
        self.start_state = start_state[:] if isinstance(start_state, list) else start_state
        self.N = N
        self.heuristic_func = heuristic_func
        self.algorithm = algorithm

    def run(self):
        try:
            start_time = datetime.now()
            if self.algorithm == "ida":
                solution, info = ida_star(self.start_state, self.N, self.heuristic_func)
            else:
                solution, info = a_star(self.start_state, self.N, self.heuristic_func)
            elapsed = (datetime.now() - start_time).total_seconds()
            self.solved.emit(solution, info, elapsed)
        except Exception as e:
            self.failed.emit(str(e))

class PuzzleWindow(QWidget):
    def __init__(self, N=3):
        super().__init__()
        self.N = N
        self.setWindowTitle("Sliding Puzzle")
        self.resize(850, 650)
        self.setStyleSheet("background-color: #181825;")

        self.tiles = split_image("image/anh1.jpeg", N)
        self.state = shuffle_state_solvable(N)
        self.solution = None
        self.solution_info = None
        self.step = 0
        self.elapsed = 0  # time thủ công
        self.timer_running = False
        self.solver_heuristic = None

        self.init_ui()
        self.update_display()

    def init_ui(self):
        main = QHBoxLayout()
        main.setContentsMargins(20, 20, 20, 20)
        main.setSpacing(25)

        #Cột trái
        left = QVBoxLayout()
        left.setSpacing(12)

        btn_style = """
            QPushButton {
                background-color: #313244; color: #cdd6f4;
                border: 1px solid #89b4fa; border-radius: 8px;
                padding: 10px; font-size: 13px; font-weight: bold;
            }
            QPushButton:hover { background-color: #89b4fa; color: #1e1e2e; }
        """

        self.btn_start   = QPushButton("Bắt đầu")
        self.btn_stop    = QPushButton("Dừng lại")
        self.btn_shuffle = QPushButton("Trộn bài")
        self.btn_solve   = QPushButton("Giải hình")
        self.btn_save    = QPushButton("Lưu kết quả")

        for btn in (self.btn_start, self.btn_stop, self.btn_shuffle, self.btn_solve, self.btn_save):
            btn.setStyleSheet(btn_style)
            btn.setFixedHeight(38)
            left.addWidget(btn)

        left.addSpacing(15)

        hgroup = QGroupBox("Heuristic")
        hgroup.setStyleSheet("""
            QGroupBox { color: #f38ba8; font-weight: bold; font-size: 12px; 
                        border: 1px solid #f38ba8; border-radius: 8px; padding: 8px; }
        """)
        hl = QVBoxLayout()
        self.h1_btn = QRadioButton("Misplaced Tiles")
        self.h2_btn = QRadioButton("Manhattan (mặc định)")
        self.h3_btn = QRadioButton("Linear Conflict")
        self.h4_btn = QRadioButton("Euclidean")
        self.h5_btn = QRadioButton("Linear+Manhattan")
        self.h2_btn.setChecked(True)
        for r in (self.h1_btn, self.h2_btn, self.h3_btn, self.h4_btn, self.h5_btn):
            r.setStyleSheet("font-size: 12px;")
            hl.addWidget(r)
        hgroup.setLayout(hl)

        algo_group = QGroupBox("Thuật toán")
        algo_group.setStyleSheet("""
            QGroupBox {
                color: #94e2d5;
                font-weight: bold;
                font-size: 12px;
                border: 1px solid #94e2d5;
                border-radius: 8px;
                padding: 8px;
            }
        """)
        algol = QVBoxLayout()
        self.algo_astar = QRadioButton("A*")
        self.algo_idastar = QRadioButton("IDA*")
        self.algo_astar.setChecked(True)
        for rb in (self.algo_astar, self.algo_idastar):
            rb.setStyleSheet("font-size: 12px;")
            algol.addWidget(rb)
        algo_group.setLayout(algol)
        algo_group.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)

        h_algo_layout = QHBoxLayout()
        h_algo_layout.addWidget(hgroup)
        h_algo_layout.addWidget(algo_group)
        h_algo_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        left.addLayout(h_algo_layout)

        self.time_label = QLabel("0 giây")
        self.time_label.setStyleSheet("color: #a6e3a1; font-size: 20px; font-weight: bold;")
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left.addWidget(self.time_label)

        self.info_label = QLabel("")
        self.info_label.setStyleSheet("color: #f5c2e7; font-size: 14px;")
        self.info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left.addWidget(self.info_label)

        self.log_box = QTextEdit()
        self.log_box.setReadOnly(True)
        self.log_box.setStyleSheet("background-color: #313244; color: #cdd6f4; font-size: 13px; border: 1px solid #89b4fa;")
        self.log_box.setFixedHeight(170)
        left.addWidget(self.log_box)

        left.addStretch()

        #Cột phải
        right = QVBoxLayout()
        right.setSpacing(18)
        right.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.label = ClickableLabel()
        self.label.setFixedSize(480, 480)
        self.label.setScaledContents(False)
        self.label.setStyleSheet("border: 7px solid #89b4fa; background-color: #313244;")
        self.label.clicked.connect(self.handle_click)
        right.addWidget(self.label, alignment=Qt.AlignmentFlag.AlignCenter)

        preview_box = QVBoxLayout()
        preview_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.previewLabel = QLabel()
        self.previewLabel.setFixedSize(173, 136)
        self.previewLabel.setStyleSheet("border: 4px solid #a6e3a1;")
        self.previewLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pix = QPixmap("image/anh1.jpeg")
        if not pix.isNull():
            self.previewLabel.setPixmap(pix.scaled(165, 165, Qt.AspectRatioMode.KeepAspectRatio,
                                                   Qt.TransformationMode.SmoothTransformation))
        preview_box.addWidget(self.previewLabel)
        right.addLayout(preview_box)

        main.addLayout(left)
        main.addLayout(right)
        self.setLayout(main)

        self.anim_timer = QTimer()
        self.anim_timer.timeout.connect(self.play_step)
        self.clock_timer = QTimer()
        self.clock_timer.timeout.connect(self.update_time)
        self.clock_timer.start(1000)

        self.btn_start.clicked.connect(self.start_timer)
        self.btn_stop.clicked.connect(self.stop_timer)
        self.btn_shuffle.clicked.connect(self.shuffle)
        self.btn_solve.clicked.connect(self.solve_handler)
        self.btn_save.clicked.connect(self.save_result)

    def get_heuristic(self):
        if self.h1_btn.isChecked(): return h1
        elif self.h2_btn.isChecked(): return manhattan
        elif self.h3_btn.isChecked(): return h3
        elif self.h4_btn.isChecked(): return h4
        elif self.h5_btn.isChecked(): return linear_conflict

    def get_algorithm(self):
        return "ida" if self.algo_idastar.isChecked() else "astar"

    def handle_click(self, pos):
        if not self.label.isEnabled() or not self.timer_running: return
        pix = self.label.pixmap()
        if pix is None: return

        disp_w, disp_h = pix.width(), pix.height()
        lbl_w, lbl_h = self.label.width(), self.label.height()
        offset_x, offset_y = (lbl_w - disp_w)//2, (lbl_h - disp_h)//2

        x, y = pos.x()-offset_x, pos.y()-offset_y
        if x<0 or y<0 or x>=disp_w or y>=disp_h: return

        tw, th = disp_w/self.N, disp_h/self.N
        c, r = int(x//tw), int(y//th)
        idx = r*self.N + c
        z = self.state.index(0)
        zr, zc = divmod(z, self.N)

        if abs(zr - r) + abs(zc - c) == 1:
            self.state[z], self.state[idx] = self.state[idx], self.state[z]
            self.update_display()
            if self.is_solved():
                self.timer_running = False
                self.label.setEnabled(False)
                self.log_box.append(f"Bạn đã giải xong thủ công trong {self.elapsed} giây!")
                self.save_to_history(len(self.state)-1, time_used=self.elapsed)

    def is_solved(self):
        return self.state == list(range(self.N*self.N))

    def update_display(self, highlight_idx=None):
        img = state_to_image(self.state, self.tiles, self.N, highlight_idx)
        qimg = QImage(img.data, img.shape[1], img.shape[0], img.strides[0], QImage.Format.Format_BGR888)
        pix = QPixmap.fromImage(qimg)
        pix = pix.scaled(self.label.width(), self.label.height(),
                         Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.label.setPixmap(pix)

    def save_to_history(self, steps, time_used=None):
        filename = "puzzle_home/history.csv"
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        level = f"{self.N}x{self.N}"
        if time_used is None: time_used = self.elapsed
        with open(filename, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([now, level, f"{time_used:.2f}", steps])

    def start_timer(self):
        self.timer_running = True
        self.elapsed = 0
        self.time_label.setText("0 giây")

    def stop_timer(self):
        self.timer_running = False
        self.anim_timer.stop()

    def update_time(self):
        if self.timer_running:
            self.elapsed += 1
            self.time_label.setText(f"{self.elapsed} giây")

    def shuffle(self):
        self.stop_timer()
        if self.N >= 4:
            self.state = shuffle_state_easy(self.N, steps=20)
        else:
            self.state = shuffle_state_solvable(self.N)
        self.elapsed = 0
        self.time_label.setText("0 giây")
        self.log_box.clear()
        self.update_display()
        self.label.setEnabled(True)

    def solve_handler(self):
        if getattr(self, "solver_thread", None) is not None and self.solver_thread.isRunning():
            return
        self.label.setEnabled(False)
        self.timer_running = True

        self.log_box.clear()
        algo = self.get_algorithm()
        algo_name = "IDA*" if algo=="ida" else "A*"
        self.log_box.append(f"BẮT ĐẦU GIẢI {algo_name}")
        self.log_box.append("Đang giải... Vui lòng chờ.")

        heuristic_func = self.get_heuristic()
        self.solver_heuristic = heuristic_func

        self.solver_thread = SolverThread(self.state, self.N, heuristic_func, algo)
        self.solver_thread.solved.connect(self.on_solve_done)
        self.solver_thread.failed.connect(self.on_solve_failed)
        self.solver_thread.start()

    def on_solve_done(self, solution, solution_info, elapsed_seconds):
        if not solution:
            self.label.setEnabled(True)
            self.timer_running = False
            self.log_box.append("Không tìm thấy lời giải!")
            return
        self.solution = solution
        self.solution_info = solution_info or {}
        self.step = 0

        step_count = len(self.solution) - 1 if self.solution else 0
        self.log_box.append(f"Tìm được lời giải: {step_count} bước. Bắt đầu.")

        # Lưu thời gian giải thuật toán
        self.save_to_history(step_count, time_used=elapsed_seconds)

        self.anim_timer.start(450)

    def on_solve_failed(self, err_msg):
        self.label.setEnabled(True)
        self.timer_running = False
        self.log_box.append("Lỗi khi chạy thuật toán: " + err_msg)

    def play_step(self):
        if not self.solution:
            self.anim_timer.stop()
            self.label.setEnabled(True)
            self.timer_running = False
            self.info_label.setText("")
            return
        if self.step >= len(self.solution):
            self.anim_timer.stop()
            self.label.setEnabled(True)
            self.timer_running = False
            self.info_label.setText("")
            self.update_display()
            self.log_box.append("HOÀN THÀNH GIẢI")
            return

        self.state = self.solution[self.step]
        highlight_idx = None
        move = ""
        if self.step + 1 < len(self.solution):
            next_state = self.solution[self.step+1]
            highlight_idx = next_state.index(0)
            move = self.get_move(self.state, next_state)

        self.update_display(highlight_idx)

        key = tuple(self.state)
        if isinstance(self.solution_info, dict) and key in self.solution_info:
            g,f = self.solution_info[key]
        else:
            g = self.step
            if self.solver_heuristic:
                try: f = g + float(self.solver_heuristic(self.state,self.N))
                except: f = g
            else: f = g

        self.log_box.append(f"Bước {self.step+1}: g={g}, f={f:.2f}, hướng={move}")
        self.step += 1

    def get_move(self, cur, nxt):
        zc = cur.index(0)
        zn = nxt.index(0)
        r1,c1 = divmod(zc,self.N)
        r2,c2 = divmod(zn,self.N)
        if r2<r1: return "Lên"
        if r2>r1: return "Xuống"
        if c2<c1: return "Trái"
        if c2>c1: return "Phải"
        return "-"

    def save_result(self):
        ok,msg = save_solution(self.solution, self.solution_info, self.elapsed)
        self.info_label.setText(msg)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = PuzzleWindow(3)
    win.show()
    sys.exit(app.exec())
