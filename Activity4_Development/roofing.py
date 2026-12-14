def verity(value, highNum, lowNum):
    try:
        int(value)
    except ValueError:
        return False
    else:
        if int(value) > highNum or int(value) < lowNum:
            return False
        else:
            return True
name = input('Name: ')
adress = input('Adress: ')
length = input('Length: ')
lengthV = verity(length, 15, 5)
while lengthV == False:
    length = input('Error! Please input within the parameters\nLength: ')
    lengthV = verity(length, 15, 5)
lengthV = int(length)
length = lengthV
width = input('Width: ')
widthV = verity(width, 5, 3)
while widthV == False:
    width = input('Error! Please input within the parameters\nWidth: ')
    widthV = verity(width, 5, 3)
widthV = int(width)
width = widthV
area = width * length
if area >= 15 and area <= 21:
    panels = 8
    MPO = 3
elif area >= 22 and area <= 29:
    panels = 12
    MPO = 4.5
elif area >= 30 and area <= 39:
    panels = 16
    MPO = 6.4
else:
    panels = 20
    MPO = 8
cost = 1200
cost += 195 * panels
if panels <= 12:
    installCost = 2300
elif panels >= 16 and panels <= 20:
    installCost = 4200
cost += installCost
print('Name: ' + name + '\nAdress: ' + adress + '\nMaximum Power Output: ' + str(MPO) + '\nInstallation Cost: ' + str(installCost) + '\nTotal: ' + str(cost))
file = open("june26 other.txt", "w")
file.write('Name: ' + name + '\nAdress: ' + adress + '\nMaximum Power Output: ' + str(MPO) + '\nInstallation Cost: ' + str(installCost) + '\nTotal: ' + str(cost))
file.close()
