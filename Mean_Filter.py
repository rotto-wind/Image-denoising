from PIL import Image
import numpy as np

# 读取BMP
img = Image.open("input.bmp")
img = img.convert("RGB")

data = np.array(img)
data = data.astype(int)

height, width, _ = data.shape

# 创建新图像
new_data = np.zeros_like(data)

for i in range(1, height-1):
    for j in range(1, width-1):
        
        r_sum = 0
        g_sum = 0
        b_sum = 0
        
        # 遍历3x3邻域
        for di in [-1,0,1]:
            for dj in [-1,0,1]:
                r,g,b = data[i+di][j+dj]
                r_sum += r
                g_sum += g
                b_sum += b

        new_data[i][j][0] = r_sum // 9
        new_data[i][j][1] = g_sum // 9
        new_data[i][j][2] = b_sum // 9

# 保存结果
result = Image.fromarray(new_data.astype(np.uint8))
result.save("output.bmp")

print("去噪完成")