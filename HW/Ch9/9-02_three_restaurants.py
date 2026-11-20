class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f'Restaurant Name: {self.restaurant_name}')
        print(f'Type of Cuisine: {self.cuisine_type}')

    def open_restaurant(self):
        print(f'{self.restaurant_name} is open!')

restaurant1 = Restaurant('Lotus Garden', 'Thai')
restaurant1.describe_restaurant()

restaurant2 = Restaurant('Midnight Noodle House', 'Cantonese')
restaurant2.describe_restaurant()

restaurant3 = Restaurant('Olive & Thyme', 'Mediterranean')
restaurant3.describe_restaurant()