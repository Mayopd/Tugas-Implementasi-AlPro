import time
import os

maze = [
    [1, 1, 1, 1],  
    [0, 1, 0, 0],  
    [0, 1, 1, 0], 
    [0, 0, 1, 1]   
]

ROWS = len(maze)
COLS = len(maze[0])

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_maze(path, status_pesan):
    clear_screen()
    print("=== VISUALISASI BACKTRACKING ===")
    print(f"Status: {status_pesan}\n")
    
    for i in range(ROWS):
        row_str = ""
        for j in range(COLS):
            if (i, j) in path:
                row_str += "🐀 " 
            elif maze[i][j] == 0:
                row_str += "⬛ " 
            else:
                row_str += "⬜ " 
        print(row_str)
    print("\n" + "-" * 30)
    time.sleep(0.8) 

def solve_maze(r, c, path):
    if r == ROWS - 1 and c == COLS - 1:
        path.append((r, c))
        print_maze(path, "🎉 HORE! Jalan keluar ditemukan!")
        return True

    if 0 <= r < ROWS and 0 <= c < COLS and maze[r][c] == 1 and (r, c) not in path:
        path.append((r, c))
        print_maze(path, f"Maju ke koordinat ({r}, {c})...")
        if solve_maze(r, c + 1, path): return True
        if solve_maze(r + 1, c, path): return True
        if solve_maze(r, c - 1, path): return True
        if solve_maze(r - 1, c, path): return True
        path.pop()
        print_maze(path, f"❌ Buntu di ({r}, {c})! BACKTRACKING (Mundur)...")
        return False

    return False

if __name__ == "__main__":
    jalur_tikus = []
    print("Memulai simulasi Rat in a Maze...")
    time.sleep(2)
    
    hasil = solve_maze(0, 0, jalur_tikus)
    
    if not hasil:
        print("Tikus terjebak, tidak ada jalan keluar!")