# PART 1 : ask for today`s temperature
temperature = int(input(" enter today`s temperature in celsius: "))

# PART 2: decide between a jacket and a t-shirt
if temperature < 20:
    outfit = "jacket"
    print("its cold today.")
    print("wear a", outfit)
else:
    outfit="t-shirt"
    print("its warm today.")
    print("wear a ", outfit)

# PART 3: ask whether it is raining
is_raining = input("is it raining? (yes/no): ")

# PART 4: add an umbrella reminder only if it is raining
if is_raining =="yes":
    print("bring an umbrella")

#PART 5: ask for the wind speed
wind_speed = int(input("enter the wind speed in km/h: "))

# PART 6: decide whether a windbreaker is needed
if wind_speed > 30:
    need_windbreaker = "yes"
    print("it is windy today. ")
    print(" wear a windbreaker over your", outfit)
else:
    need_windbreaker = "no"
    print("it is calm today.")
    print(" no windbreaker needed over your", outfit)

# PART 7:  ask weather there are puddles on the ground
has_puddles = input("are there puddles on the ground? (yes/no): ")

# PART 8: decide between boots and sneakers
if has_puddles == "yes":
    shoes = "boots"
    print(" the ground is wet.")
    print("wear", shoes)
else:
    shoes = "sneakers"
    print("the ground is dry.")
    print("wear", shoes)

# PART 9: this message always print, no matter what was chosen above
print(" ")
print("weather check complete!")

# PART 10: print the final outfit summary
print("===== WEATHER OUTFIT PICKER =====")
print("temperature:", temperature)
print("outfit chosen:", outfit)
print("windbreaker needed:", needs_windbreaker)
print("shoes chosen:", shoes)
print("=======================================================")
