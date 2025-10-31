from sympy import symbols, integrate

# กำหนด y เป็นตัวแปรเชิงสัญลักษณ์
y = symbols('y')

# ฟังก์ชันที่จะอินทิเกรต (x_ขวา - x_ซ้าย)
# (2 - y**2) - (2 - 4*y) = 4*y - y**2
f_y = 4*y - y**2

# อินทิเกรตในช่วงจุดตัด y=0 ถึง y=4
area = integrate(f_y, (y, 0, 4))

# แสดงผลลัพธ์
print(f"พื้นที่คือ: {area}")
print(f"ประมาณ: {area.evalf()}")
