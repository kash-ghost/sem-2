import math
print("Select a shape for calculation:")
print("a-Circle\n b-Rectangle\n c-Triangle\n d-Square")
choice=input("Enter your choice(a,b,c,d):").lower()
if choice=='a':
    try:
        radius=float(input("Enter the radius of the circle: "))
        area=math.pi*radius**2
        perimeter =2*math.pi*radius
        print(f"Radius:{radius}")
        print(f"Area:{area}")
        print(f"Perimeter:{perimeter}")
    except ValueError:
        print("Invalid input. Please enter a numerical value for the radius.")
elif choice == 'b':
    try:
        length=float(input("Enter the length of the rectangle:"))
        width=float(input("Enter the width of the rectangle:"))
        area=length*width
        perimeter=2*(length+width)
        print(f"Length:{length}, Width:{width}")
        print(f"Area:{area}")
        print(f"Perimeter:{perimeter}")
    except ValueError:
        print("Invalid input. Please enter numerical values for length and width.")
elif choice=='c':
    try:
        base=float(input("Enter the base of the triangle: "))
        height=float(input("Enter the height of the triangle (for area): "))
        side1=float(input("Enter the length of side 1: "))
        side2=float(input("Enter the length of side 2: "))
        side3=float(input("Enter the length of side 3: "))
        area=0.5*base*height
        perimeter=side1+side2+side3
        print(f"Base:{base},Height:{height}")
        print(f"Sides:{side1},{side2},{side3}")
        print(f"Area:{area}")
        print(f"Perimeter:{perimeter}")
    except ValueError:
        print("Invalid input. Please enter numerical values for all dimensions.")
elif choice=='d':
    try:
        side=float(input("Enter the side length of the square: "))
        area=side**2
        perimeter=4*side
        print(f"Side:{side}")
        print(f"Area:{area}")
        print(f"Perimeter:{perimeter}")
    except ValueError:
        print("Invalid input. Please enter a numerical value for the side.")
else:
    print("Invalid choice. Please select a, b, c, or d.")