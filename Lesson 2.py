while True:
    inches = float(input("Inches: "))
    
    if inches < 0:
        break
        
    print(f"{inches * 2.54} cm")