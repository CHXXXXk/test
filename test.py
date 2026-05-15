# 计算bmi kg/m^2
height = float(input("请输入你的身高："))
weight = float(input("请输入你的体重："))
bmi = weight / (height / 100) ** 2
print(f'{bmi=:.1f}')
if 18.5 <= bmi < 24:
    print("healthy")
elif bmi > 24:
    print("overweight")
else:
    print("underweight")

#match-case应用
status_code=int(input('响应码：'))
