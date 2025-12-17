import tkinter as tk
import time

filename = "maps/mapa.txt"

with open(filename, "r", encoding="utf-8") as f:
    lines = [line.rstrip("\n") for line in f]

grid = [list(line) for line in lines]

for row in grid: 
    print("".join(row))

player_x=0
player_y=0

for y, row in enumerate(grid):
    for x, ch in enumerate(row):
        if ch=="P":
            player_x, player_y = x,y
print(f"hrac je na pozici {player_x}, {player_y}")

tile = 40
coin_counter = 0

zacatek_odpoctu = time.time()  
konec_odpoctu = None         
celkovy_cas = None            

root=tk.Tk()

canvas=tk.Canvas(root, width=25*tile,height=15*tile, bg="black")
canvas.pack()

def draw():
    canvas.delete("all") #smaze platno
    for y,row in enumerate(grid):
        for x,ch in enumerate(row):
            sx = x * tile
            sy = y * tile
            if ch=="#":
                canvas.create_rectangle(sx,sy,sx+tile,sy+tile,fill="#444")
            else:
                canvas.create_rectangle(sx,sy,sx+tile,sy+tile,fill="#1e1e1e")
            if ch=="C":
                canvas.create_oval(sx,sy,sx+tile,sy+tile,fill="yellow")
            if ch=="P":
                canvas.create_rectangle(sx,sy,sx+tile,sy+tile,fill="red")
            if ch=="E":
                canvas.create_rectangle(sx,sy,sx+tile,sy+tile,fill="brown")

    canvas.create_text(48,13,text=f"coins: {coin_counter}", fill="white", font=("Arial", 16))

def try_move(dx,dy):
    global player_x, player_y, coin_counter
    global konec_odpoctu, celkovy_cas
    
    nx = player_x + dx
    ny = player_y + dy
    if grid[ny][nx]=="#":
        return 
    
    if grid[ny][nx]=="C":
        coin_counter += 1

    if grid[ny][nx]=="E":
        konec_odpoctu = time.time()                
        celkovy_cas = round(konec_odpoctu - zacatek_odpoctu,3)
        if coin_counter == 5:
            canvas.create_text(canvas.winfo_width()/8,canvas.winfo_height()/2.5,anchor = "nw", text=f"Konec hry, čas:{celkovy_cas} s", fill="white", font=("Arial", 60))
            return
        else:
            canvas.create_text(canvas.winfo_width()/7,canvas.winfo_height()/2.5,anchor = "nw", text=f"pobírejte všechny mince", fill="white", font=("Arial", 60))           
            return
    
    grid[player_y][player_x] = "."

    player_x=nx
    player_y=ny

    grid[player_y][player_x] = "P"
    draw()

root.bind("<Up>", lambda e: try_move(0,-1))
root.bind("<Down>", lambda e: try_move(0,1))
root.bind("<Left>", lambda e: try_move(-1,0))
root.bind("<Right>", lambda e: try_move(1,0))

draw()
root.mainloop()
