import pandas as pd

s = pd.Series([[19, 21], [43, 74], [15, 69]])
new_s = s.explode()

print(new_s)
