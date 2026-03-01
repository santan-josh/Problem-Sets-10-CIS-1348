line1 = input().split()
line2 = input().split()


if len(line1) != len(line2):
    print("No")
else:
   
    count1 = {}
    for w in line1:
        if w in count1:
            count1[w] = count1[w] + 1
        else:
            count1[w] = 1


    count2 = {}
    for w in line2:
        if w in count2:
            count2[w] = count2[w] + 1
        else:
            count2[w] = 1


    same = True


    for w in count1:
        if (w not in count2) or (count1[w] != count2[w]):
            same = False
            break

    if same:
        for w in count2:
            if (w not in count1) or (count2[w] != count1[w]):
                same = False
                break

    # Print result
    if same:
        print("Yes")
    else:
        print("No")