from_D_to_G = 15
from_A_to_G = 10
from_G_to_B = 11
from_A_to_B = 8
from_V_to_G = 17

#тк нам нужно найти прямое расстояние без заезда в г нам нужно найти отрезок заезда
#и если вычесть расстояния  (от а до г + от б до г) - от а до б, то найдется тот самы отрезок,
stop_at_G = (from_A_to_G + from_A_to_B) - from_A_to_B
from_D_to_V = from_D_to_G + from_G_to_B - stop_at_G
print("от Д до В:", from_D_to_V, "км")
