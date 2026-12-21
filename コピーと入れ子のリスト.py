a = [0, 1, 2]

# ❌ = は「同じリストに別の名札を付ける」だけ
b = a
b.append(3)
print(a)         # => [0, 1, 2, 3]  a も変わってしまう

# ✅ コピーを作る
a = [0, 1, 2]
c = a.copy()     # スライス a[:] でも同じ
c.append(3)
print(a, c)      # => [0, 1, 2] [0, 1, 2, 3]

# 入れ子のリストは deepcopy が必要
import copy
nested = [[1, 2], [3, 4]]

shallow = nested.copy()
test = shallow.copy()
print(test)
deep = copy.deepcopy(nested)
nested[0].append(99)
print(shallow[0])   # => [1, 2, 99]  内側は共有されたまま
print(deep[0])      # => [1, 2]      完全に別物

# 2Dリスト（行列）
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(matrix[1][2])   # => 6（2行目の3番目）

# Tuple
# タプルの作成
point = (3, 4)
# print(point[2])
rgb = (255, 128, 0)
single = (42,)    # 要素1つのときはカンマが必要（(42) はただの整数）
print(type(single))   # => <class 'tuple'>

# 変更しようとするとエラーになる
# point[0] = 9
# => TypeError: 'tuple' object does not support item assignment

# アンパック（分解代入）
x, y = point
print(x, y)    # => 3 4
print()
# x.append(99) 分解代入された変数はlist型ではないため、追加ができない。xはint型

r, g, b = rgb
print(r, g, b) # => 255 128 0

# アスタリスクでまとめて受け取る
first, *rest = [1, 2, 3, 4, 5]
print(first)  # => 1
print(rest)   # => [2, 3, 4, 5]

# 関数から複数の値を返すときも実はタプル
def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([3, 1, 4])
print(low, high)   # => 1 4

# namedtuple - 要素に名前を付けたタプル
from collections import namedtuple
Point = namedtuple("Point", ["x", "y"])
p = Point(x=3, y=4)
print(p.x, p.y)   # => 3 4
print(p[0], p[1]) # => 3 4  インデックスでも取り出せる
