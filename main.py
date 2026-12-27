line = "Mix 2c flour, 2t baking powder, ½t soda, 1t salt, 1T sugar; add 1¾c buttermilk, 2 yolks, 3T butter; rest 10m; fry on medium, buttered pan till bubbles pop/edges set, flip 1m; fold 2 whipped whites."

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
except OSError:
    pass

print(line)
