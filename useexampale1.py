import mymodule

menu={
    """
    press 1 for addition
    press 2 for mul
"""
}

print(menu)
choice=int(input("enter your choice:"))


if choice == 1:
    print(mymodule.addition(10,20))
else:
    print(mymodule.mul(10,2))