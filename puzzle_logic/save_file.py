import pandas as pd

def save_solution(solution, solution_info, elapsed, filename="puzzle_result.xlsx"):
    if not solution or not solution_info:
        return False, "Chưa có kết quả để lưu!"
    try:
        data = []
        for i, state in enumerate(solution):
            state_str = ",".join(map(str, state))
            g, f = solution_info[tuple(state)]
            move = " "
            if i > 0:
                prev_state = solution[i - 1]
                zc = prev_state.index(0)
                zn = state.index(0)
                r1, c1 = divmod(zc, len(prev_state)**0.5)
                r2, c2 = divmod(zn, len(state)**0.5)
                r1, c1, r2, c2 = int(r1), int(c1), int(r2), int(c2)
                if r2 < r1:
                    move = "Lên"
                elif r2 > r1:
                    move = "Xuống"
                elif c2 < c1:
                    move = "Trái"
                elif c2 > c1:
                    move = "Phải"
            data.append({
                "step": i + 1,
                "state": state_str,
                "move": move,
                "g": g,
                "f": f
            })
        df = pd.DataFrame(data)
        df["time_seconds"] = elapsed
        df.to_excel(filename, index=False)
        return True, "Đã lưu kết quả thành công!"
    except Exception as e:
        return False, f"Lưu thất bại: {e}"
