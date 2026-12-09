X = 0
Y = 1
Z = 2
number = 179

segment1 = number // 3
segment1_remainder = number % 3

match segment1_remainder:
    case 2:
        symbol1 = "Z"
    case 1:
        symbol1 = "Y"
    case 0:
        symbol1 = "X"

segment2 = segment1 // 3
segment2_remainder = segment1 % 3

match segment2_remainder:
    case 2:
        symbol2 = "Z"
    case 1:
        symbol2 = "Y"
    case 0:
        symbol2 = "X"

segment3 = segment2 // 3
segment3_remainder = segment2 % 3

match segment3_remainder:
    case 2:
        symbol3 = "Z"
    case 1:
        symbol3 = "Y"
    case 0:
        symbol3 = "X"

segment4 = segment3 // 3
segment4_remainder = segment3 % 3

match segment4_remainder:
    case 2:
        symbol4 = "Z"
    case 1:
        symbol4 = "Y"
    case 0:
        symbol4 = "X"

segment5 = segment4 // 3
segment5_remainder = segment4 % 3

match segment5_remainder:
    case 2:
        symbol5 = "Z"
    case 1:
        symbol5 = "Y"
    case 0:
        symbol5 = "X"

print(f"""
{symbol5}{symbol4}{symbol3}{symbol2}{symbol1}

""")
