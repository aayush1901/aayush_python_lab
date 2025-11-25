def area_perimeter(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter


x,y = area_perimeter(5, 3)
print(f"Area: {x}, Perimeter: {y}")
