# 問題1：for文を使った合計計算

nums = [10, 20, 30, 40, 50]
sum = 0
int(sum)
for x in nums:
    sum = sum + x
    # print(sum)

print(f"合計：{sum}")


# 問題2：while文を使った繰り返し
# 期待する実行結果
# 2
# 4
# 6
# 8
# 10
# y = []
y = 0
while y < 10 :
    y += 1
    if y % 2 == 0 :
        print(y);

logs = [
    "SUCCESS",
    "FAILED",
    "FAILED",
    "SUCCESS",
    "FAILED"
]
sum = 0
temp = "str"
x = 0
for temp in logs :
    if temp == "FAILED" :
        sum += 1 ;
print(f"認証失敗件数:{sum}")
