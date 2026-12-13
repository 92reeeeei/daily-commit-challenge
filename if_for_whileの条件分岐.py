# 基本のif文   
score = 85

if score >= 90:
    print("優秀")
elif score >= 70:
    print("合格")
elif score >= 60:
    print("ぎりぎり合格")
else:
    print("不合格")
# => 合格
# （85は「>= 60」も満たすが、先に真になった「>= 70」だけが実行される）

# 三項演算子（条件式）
result = "合格" if score >= 60 else "不合格"
print(result)  # => 合格
print("合格" if score >= 60 else "不合格")

# 複合条件
age = 20
has_id = True
if age >= 18 and has_id:
    print("入場できます")     # => 入場できます

# in演算子
fruits = ["apple", "banana", "cherry"]
if "apple" in fruits:
    print("りんごがあります")  # => りんごがあります
print("apple" in fruits)

# match文（Python 3.10+）
command = "quit"
match command:
    case "quit":
        print("終了します")    # => 終了します
    case "help":
        print("ヘルプを表示します")
    case _:
        print(f"不明なコマンド: {command}")
