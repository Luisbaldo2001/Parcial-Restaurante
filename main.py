from Restaurante import Restaurate
from db import db

def main():
        restaurant = Restaurate(db)
        restaurant.start()

main()

