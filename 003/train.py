seat=input("enter the type of seat: ").lower()
match seat:
    case "sleeper":
        print("you have a base level seat without ac")
    case "ac":
        print("you have ac")
    case "general":
        print("good luck finding a seat")
    case "luxury":
        print("have a very comfortable journey")
    case _:
        print("invalid seat type")