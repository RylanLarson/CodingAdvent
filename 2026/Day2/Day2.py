def main():
    with open("test.txt") as f:
        data = f.read()

    distance = 0
    position = 0
    instructions = ["r", "o", "y", "g", "b", "v", "r", "o", "y", "g", "b", "v"]
    for value in data:
        for step in instructions[position]:
            if step != value:
                distance += 1
                position += 1
            if step == value:
                position = 0
            distance += 1
            break
                

    print(distance)
    



if __name__ == "__main__":
    main()