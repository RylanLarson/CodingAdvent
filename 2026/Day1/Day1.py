
def main():
    with open("input.txt") as f:
        data = f.read().splitlines()

    IDs = {}
    ValueIDs = []
    most_common = 1
    least_common = 1

    for line in data:
        if line not in IDs:
            IDs[line] = 1
        else:
            IDs[line] += 1

    for key, value in IDs.items():
        ValueIDs.append((key, value))

    for i in range(len(ValueIDs) - 1):
        max_index = i
        for j in range(i + 1, len(ValueIDs)):
            if ValueIDs[j][1] > ValueIDs[max_index][1]:
                max_index = j
        if max_index != i:
            ValueIDs[i], ValueIDs[max_index] = ValueIDs[max_index], ValueIDs[i]
    
    for key in ValueIDs[:3]:
        most_common *= int(key[0])
    for key in ValueIDs[-3:]:
        least_common *= int(key[0])

    
    print(most_common)
    print(least_common)
    

if __name__ == "__main__":
    main()