test_dict = {"key1": 1,"Key2": 1,"Key3": 2, "Key4": 1,"Key5": 3,"Key6": 2}
print(f"original dictionary: {test_dict}")
K = int(input("Enter the targeted value: "))
res = 0
for key_value in test_dict:
    if test_dict[key_value] == K:
        res += 1

print(f"The final cocunt is: {res}")
