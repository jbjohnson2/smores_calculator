###TODO edge cases as in 40 marshmallows


def calculate_chocolate_bars(number_of_smores):
    rectangles_per_smore = 2
    rectangles_per_bar = 12
    bars_per_package = 6
    rectangles_per_package = rectangles_per_bar * bars_per_package 
    chocolate_needed = (number_of_smores * rectangles_per_smore) // rectangles_per_package + 1
    
    return chocolate_needed

def calculate_grahams(number_of_smores):
    grahams_per_package = 24
    grahams_needed = number_of_smores // 24 +1
    return grahams_needed

def calculate_mallows(number_of_smores):
    marshmallows_per_bag = 40
    marshmallows_needed = number_of_smores // marshmallows_per_bag + 1
    return marshmallows_needed

def main():
    number_of_smores = input('Enter the number of smores you need to make: ')
    number_of_smores = int(number_of_smores)

    chocolate_package_quantity = calculate_chocolate_bars(number_of_smores)
    graham_box_quantity = calculate_grahams(number_of_smores)
    marshmallow_bag_quantity = calculate_mallows(number_of_smores)

    print(f'You will need:\n\t {chocolate_package_quantity} packages of chocolate bars \n\t {graham_box_quantity} packages of graham crackers \n\t {marshmallow_bag_quantity} bags of marshmallows')

    print('\n\nQuantities based on 2 chocolate pieces, 1 full graham cracker sheet, and 1 marshmallow per smore')


if __name__ == '__main__':
    main()