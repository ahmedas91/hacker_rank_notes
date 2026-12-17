# %%
# duplicates(['a', 'b', 'a', 'c', 'b', 'a'])                      # ['a', 'b', 'a']
# duplicates_within([('x', 1), ('y', 2), ('x', 4), ('x', 20)], 5)   # [('x', 4)]
# %%
l = [3, -1, -2, 4]

# %%
pos = []
for num in l:
    if num >= 0:
        pos.append(num)
pos
