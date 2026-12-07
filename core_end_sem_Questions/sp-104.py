try:
    index = int(input("enter the index to access: "))
    numbers = input("enter the numbers: ").split()

    number_list = list(map(int, numbers))

    if index < 0 or index >= len(number_list):
        raise IndexError

    number_list[index] += 10
    print("Updated list:", number_list)

except ValueError:
    print("The Invalid Data Type Entered")

except IndexError:
    print("The Index is out of range")

finally:
    print("Attempted")