class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f'Restaurant Name: {self.restaurant_name}')
        print(f'Type of Cuisine: {self.cuisine_type}')

    def open_restaurant(self):
        print(f'{self.restaurant_name} is open!')

class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type):
        self.flavors = ['strawberry', 'blueberry', 'chocolate', 'durian', 'vanilla']
        super().__init__(restaurant_name, cuisine_type)

    def ice_cream_flavors(self):
        print('You can get the following flavours: ')
        print(f'\t{self.flavors}')

ice_cream = IceCreamStand('MoMoYo', 'Ice-cream')
ice_cream.describe_restaurant()
ice_cream.ice_cream_flavors()
