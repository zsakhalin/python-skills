def camelToSnake(text):
    result = "".join(f"_{char.lower()}" if char.isupper() else char for char in text)
    return result

print(camelToSnake("helloWorld"))
print(camelToSnake("myVariableName"))
print(camelToSnake("freecodecampDailyChallenges"))