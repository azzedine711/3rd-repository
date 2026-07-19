def mta(a, b):
    # --------------- variables --------
    if type(a) is str:
        A = int(a[:-1]) ** 2
    if type(b) is str:
        B = int(b[:-1])** 2
    else:
        A = a**2
        B = b**2
    result = A + B    
    # -------------- logic --------
    if isinstance(a, int) and isinstance(b, int):
        print(f"({a}^2 + {b}^2)")
        print(result)
    elif isinstance(a, int) and not isinstance(b, int):
        print(f"({a}^2 + " + b + "^2)")
        print(f"({A}+ " + b + "^2)")
    elif not isinstance(a, int) and isinstance(b, int):
        print(f"({b}^2 + " + a + "^2 )")
        print(f"({a}^2 + {B}^2)")
    else:
        # Note: Added str() here so line 11 won't crash if it ever runs
        print("(" + str(a) + "^2 + " + str(b) + "^2)") 


mta(12 , 4)
    