weather = (1, 0, 0, 1, 1, 0)
sunny = 0
rainy = 0

for i in range(0, 6):
    if(weather[i]==0):
        sunny+=1
    else:
        rainy+=1

if(sunny>rainy):
    print("Sunny weather")

elif (sunny == rainy):
    print("We don't know the weather")

else:
    print("Rainy weather\n")