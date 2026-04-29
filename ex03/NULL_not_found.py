



def NULL_not_found(object: any) -> int:
    if object is None:
        print(f"Nothing: {str(object)} {type(object)}")
        return 0
    elif object == 0 and type(object) != bool:
        print(f"Zero: {str(object)} {type(object)}")
        return 0
    elif object == 0.0:
        print(f"Fake: {str(object)} {type(object)}")
        return 0
    elif object == "":
        print(f"Empty: {str(object)} {type(object)}")
        return 0
    elif isinstance(object, float) and object != object:
        print(f"Cheese: {object} {type(object)}")
        return 0
    else:
        print("Type not found")
        return 1


