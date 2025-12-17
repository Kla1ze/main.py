def find_closest_neighbors(data):
    if len(data) < 2:
        return None
    
    idx1, idx2 = 0, 1
    min_diff = abs(data[1] - data[0])
    
    for i in range(1, len(data) - 1):
        current_diff = abs(data[i+1] - data[i])
        if current_diff < min_diff:
            min_diff = current_diff
            idx1, idx2 = i, i + 1
            
    return data[idx1], data[idx2]

def main():
    try:
        raw_input = input("Введіть числа через пробіл: ")
        numbers = [float(x) for x in raw_input.split()]
        
        result = find_closest_neighbors(numbers)
        
        if result:
            print(f"Найближча пара: {result[0]} та {result[1]}")
        else:
            print("Масив занадто малий.")
    except ValueError:
        print("Помилка: введіть коректні числа.")

if __name__ == "__main__":
    main()