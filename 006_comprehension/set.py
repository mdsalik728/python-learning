races=["f1","f2","f3","lemans","gt3","daytona","gt3","f1"]
unique={race for race in races if len(race)>3}
print(unique)


recipes={
    "masala":["ginger","clove","cardamom"],
    "spicy":["black pepper","ginger","cinnamon"]
    
}
unique={spice for ingredients in recipes.values() for spice in ingredients}
print(unique)