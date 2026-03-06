import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np

current_image = None
tk_image = None
label = None


# ======= 你的均值滤波算法 =======
def mean_filter(data):

    height, width, _ = data.shape
    new_data = np.zeros_like(data)

    for i in range(1, height-1):
        for j in range(1, width-1):

            r_sum = 0
            g_sum = 0
            b_sum = 0

            for di in [-1,0,1]:
                for dj in [-1,0,1]:
                    r,g,b = data[i+di][j+dj]
                    r_sum += r
                    g_sum += g
                    b_sum += b

            new_data[i][j][0] = r_sum // 9
            new_data[i][j][1] = g_sum // 9
            new_data[i][j][2] = b_sum // 9

    return new_data


# ======= 选择图片 =======
def open_image():
    global current_image
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.bmp *.png *.jpg")]
    )

    if not file_path:
        return

    img = Image.open(file_path).convert("RGB")
    current_image = np.array(img).astype(int)

    update_display()


# ======= 更新窗口图片 =======
def update_display():
    global tk_image

    img = Image.fromarray(current_image.astype(np.uint8))

    img.thumbnail((600,600))

    tk_image = ImageTk.PhotoImage(img)
    label.config(image=tk_image)


# ======= 去噪一次 =======
def denoise_once():
    global current_image

    if current_image is None:
        return

    current_image = mean_filter(current_image)
    update_display()

# ======= 去噪五次 =========
def denoise_five():
    global current_image

    if current_image is None:
        return
    
    for _ in range(5):
        current_image = mean_filter(current_image)
    update_display()

# ======= 保存图片 =======
def save_image():
    if current_image is None:
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".bmp",
        filetypes=[("BMP", "*.bmp"), ("PNG", "*.png")]
    )

    if not file_path:
        return

    img = Image.fromarray(current_image.astype(np.uint8))
    img.save(file_path)


# ======= GUI =======
root = tk.Tk()
root.title("图片去噪工具")

frame = tk.Frame(root)
frame.pack()

btn_open = tk.Button(frame, text="选择图片", command=open_image)
btn_open.pack(side="left", padx=5)

btn_denoise = tk.Button(frame, text="进行一次去噪", command=denoise_once)
btn_denoise.pack(side="left", padx=5)

btn_denoise_five = tk.Button(frame, text="进行五次去噪", command=denoise_five)
btn_denoise_five.pack(side="left", padx=5)

btn_save = tk.Button(frame, text="保存图片", command=save_image)
btn_save.pack(side="left", padx=5)

label = tk.Label(root)
label.pack()

root.mainloop()