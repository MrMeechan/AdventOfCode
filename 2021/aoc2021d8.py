def part1():
    file = open("input.txt","r")
    file = file.read().split("\n")
    count = 0
    for line in file:
        line=line.split(" ")
        for digit in line:
            if len(digit) in [2,4,3,7]:
                count += 1
    print(count)

def part2():
    file = open("input.txt","r")
    file = file.read().split("\n")
    total = 0
    count = 0
    for bananan in file:
        bananan= bananan.split("|")
        line=bananan[0].split(" ")
        for counter in range(len(line)):
            if len(line[counter]) == 2:
                index1 = counter
            elif len(line[counter]) == 4:
                index4 = counter
            elif len(line[counter]) == 3:
                index7 = counter
            elif len(line[counter]) == 7:
                index8 = counter
        segmentArray = [""]*7
        # GET A
        for letter in line[index7]:
            if letter not in line[index1]:
                segmentArray[0]=letter

        #GET D, E and C candidates
        cands = []
        for digit in line:
            if len(digit) == 6:
                cands.append(digit)

        segments = {"a":0,"b":0,"c":0,"d":0,"e":0,"f":0,"g":0}
        for cand in cands:
            for letter in cand:
                segments[letter]+=1

        finalcands = []
        for cand in segments:
            if segments[cand] == 2:
                finalcands.append(cand)

        EandCcands = finalcands[:]
        for digit in line:
            if len(digit) == 5:
                for cand in finalcands[:]:
                    if cand not in digit:
                        finalcands.remove(cand)
        #GET D
        segmentArray[3]=finalcands[0]
        EandCcands.remove(finalcands[0])

        #GET F
        for letter in line[index1]:
            if letter not in EandCcands:
                segmentArray[5]=letter

        #GET C
        for letter in line[index1]:
            if letter != segmentArray[5]:
                segmentArray[2]=letter

        #GET B
        for letter in line[index4]:
            if letter not in segmentArray:
                segmentArray[1] = letter

        #GET e
        for letter in EandCcands:
            if letter != segmentArray[2]:
                segmentArray[4] = letter

        # have A, B, C, D, E, F

        #GET D
        for letter in line[index8]:
            if letter not in segmentArray:
                segmentArray[6]=letter

        code=[""]*10
        code[0] = segmentArray[0]+segmentArray[1]+segmentArray[2]+segmentArray[4]+segmentArray[5]+segmentArray[6]
        code[1] = segmentArray[2]+segmentArray[5]
        code[2] = segmentArray[0]+segmentArray[2]+segmentArray[3]+segmentArray[4]+segmentArray[6]
        code[3] = segmentArray[0]+segmentArray[2]+segmentArray[3]+segmentArray[5]+segmentArray[6]
        code[4] = segmentArray[1]+segmentArray[2]+segmentArray[3]+segmentArray[5]
        code[5] = segmentArray[0]+segmentArray[1]+segmentArray[3]+segmentArray[5]+segmentArray[6]
        code[6] = segmentArray[0]+segmentArray[1]+segmentArray[3]+segmentArray[4]+segmentArray[5]+segmentArray[6]
        code[7] = segmentArray[0]+segmentArray[2]+segmentArray[5]
        code[8] = segmentArray[0]+segmentArray[1]+segmentArray[2]+segmentArray[3]+segmentArray[4]+segmentArray[5]+segmentArray[6]
        code[9] = segmentArray[0]+segmentArray[1]+segmentArray[2]+segmentArray[3]+segmentArray[5]+segmentArray[6]

        outputString = ""
        for digit in bananan[-1].split(" "):
            for counter in range(10):
                if sorted(digit) == sorted(code[counter]):
                    outputString+=str(counter)
        total += int(outputString)
    print(total)

part2()
