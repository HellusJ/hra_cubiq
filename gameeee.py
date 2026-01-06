import tkinter as tk 

filename = "map1.txt"

with open(filename, "r", encoding="utf-8") as f:
    lines = [line.rstrip("\n") for line in f]

grid = [list(line) for line in lines]

player_x = 0
player_y = 0
for y, row in enumerate(grid):
    for x, ch in enumerate(row):
        if ch == "P":
            player_x, player_y = x, y

tile = 30
coin_counter = 0  

root = tk.Tk()
canvas = tk.Canvas(
    root,
    width=len(grid[0]) * tile,
    height=len(grid) * tile,
    bg="black"
)

canvas.pack()

def draw():
    canvas.delete("all")
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            sx = x * tile
            sy = y * tile

            if ch == "#":
                canvas.create_rectangle(sx, sy, sx+tile, sy+tile, fill="#B3B3B3")
            else:
                canvas.create_rectangle(sx, sy, sx+tile, sy+tile, fill="#171717")

            if ch == "C":
                canvas.create_oval(sx, sy, sx+tile, sy+tile, fill="#fbff00")

            if ch == "P":
                canvas.create_rectangle(sx, sy, sx+tile, sy+tile, fill="#04c0ff")

    canvas.create_text(
        5, 5,
        anchor="nw",
        text=f"Coins: {coin_counter}",
        fill="white",
        font=("Arial", 14)
    )

def try_move(dx, dy):
    global player_x, player_y, coin_counter

    nx = player_x + dx
    ny = player_y + dy

    if grid[ny][nx] == "#":
        return

    if grid[ny][nx] == "C":
        coin_counter += 1

    if grid[ny][nx] == "B":
        root.after(500, root.destroy)
        return

    if coin_counter == 8:
        root.after(500, root.destroy)

    grid[player_y][player_x] = "."
    player_x = nx
    player_y = ny
    grid[player_y][player_x] = "P"
    draw()

root.bind("<Up>", lambda e: try_move(0, -1))
root.bind("<Down>", lambda e: try_move(0, 1))
root.bind("<Left>", lambda e: try_move(-1, 0))
root.bind("<Right>", lambda e: try_move(1, 0))

draw()
root.mainloop()
