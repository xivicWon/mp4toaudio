import ffmpeg
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import os
import threading

input_file = ""
output_file = ""

def log_message(msg):
    """로그창에 메시지 추가"""
    log_box.config(state=tk.NORMAL)
    log_box.insert(tk.END, msg + "\n")
    log_box.yview(tk.END)
    log_box.config(state=tk.DISABLED)

def update_status(status, color):
    """상태 표시 레이블 업데이트"""
    status_label.config(text=status, fg=color)

def select_file():
    global input_file
    path = filedialog.askopenfilename(
        title="MP4 파일 선택",
        filetypes=[("MP4 Files", "*.mp4")]
    )
    if path:
        input_file = path
        lbl_file.config(text=f"{path}")
        log_message(f"[INFO] MP4 파일 선택됨: {path}")
        update_status("READY", "blue")

def select_output():
    global output_file
    path = filedialog.asksaveasfilename(
        title="저장할 파일 경로",
        defaultextension=".mp3",
        filetypes=[("MP3 Files", "*.mp3"), ("WAV Files", "*.wav")]
    )
    if path:
        output_file = path
        lbl_output.config(text=f"{path}")
        log_message(f"[INFO] 저장 경로 지정됨: {path}")
        update_status("READY", "blue")

def convert_audio():
    """변환 버튼 클릭 시 실행"""
    if not input_file:
        messagebox.showerror("에러", "MP4 파일을 선택하세요.")
        return
    if not output_file:
        messagebox.showerror("에러", "저장 경로를 지정하세요.")
        return

    btn_convert.config(state=tk.DISABLED)
    update_status("PROCESSING...", "orange")
    log_message("[INFO] 변환 시작...")

    def run_conversion():
        try:
            ffmpeg.input(input_file).output(output_file, vn=None).run()
            log_message(f"[SUCCESS] 변환 완료! 저장 위치: {output_file}")
            update_status("SUCCESS", "green")
        except Exception as e:
            log_message(f"[ERROR] 변환 실패: {str(e)}")
            update_status("ERROR", "red")
            messagebox.showerror("실패", str(e))
        finally:
            btn_convert.config(state=tk.NORMAL)

    threading.Thread(target=run_conversion, daemon=True).start()

# GUI 설정
root = tk.Tk()
root.title("MP4 → 오디오 변환기")
root.geometry("700x450")

# 메인 프레임
main_frame = tk.Frame(root, padx=10, pady=10)
main_frame.pack(fill=tk.BOTH, expand=True)

# 좌측 영역
left_frame = tk.Frame(main_frame)
left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10)

tk.Button(left_frame, text="MP4 경로 선택", command=select_file, width=20).pack(pady=5)
lbl_file = tk.Label(left_frame, text="선택된 파일 없음", anchor="w", wraplength=300, justify="left")
lbl_file.pack(pady=5, fill=tk.X)

tk.Button(left_frame, text="저장 경로 선택", command=select_output, width=20).pack(pady=5)
lbl_output = tk.Label(left_frame, text="저장 경로 없음", anchor="w", wraplength=300, justify="left")
lbl_output.pack(pady=5, fill=tk.X)

# 우측 영역
right_frame = tk.Frame(main_frame)
right_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10)

btn_convert = tk.Button(right_frame, text="변환 시작", command=convert_audio, width=20, height=5, bg="lightblue")
btn_convert.pack(pady=20)

# 로그 출력 영역
log_box = scrolledtext.ScrolledText(root, height=10, state=tk.DISABLED, wrap=tk.WORD)
log_box.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 5))

# 상태 표시 영역 (로그 아래)
status_frame = tk.Frame(root, padx=10, pady=5)
status_frame.pack(fill=tk.X, expand=False, side=tk.BOTTOM, anchor="e")

status_label = tk.Label(status_frame, text="IDLE", fg="gray", font=("Arial", 12, "bold"))
status_label.pack(side=tk.RIGHT)

root.mainloop()
