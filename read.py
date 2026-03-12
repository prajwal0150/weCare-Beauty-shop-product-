

def read_File():
    product_list = []
    with open('products.txt', 'r') as file:
        lines = file.read().strip().split('\n')
        for line in lines:
            position = [p.strip() for p in line.split(',')]
            if len(position) == 5:
                product_list.append(position)  # Append to 2D list
    return product_list  # Return 2D list
