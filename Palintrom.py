# 1221
Tuple = (1,2,3,3,2,1,5)
SizeofTuple = (len(Tuple))-1

Startingpoint = 0
Result = True
while(Startingpoint < SizeofTuple):
    if (Tuple[Startingpoint]!= Tuple[SizeofTuple]):
        Result = False     
        print("Tuple is not a Palintrom")
        break
    else:
        Startingpoint += 1
        SizeofTuple -= 1

if Result == True:
    print("Tuple is a Palintrom")