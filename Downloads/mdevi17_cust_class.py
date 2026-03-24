#(91, 'Robert', 'Lewis', '1994-07-17', 'Wilsonborough', 'MT', '53741')
#(92, 'Kelly', 'Weber', '1999-08-01', 'Connieview', 'OK', '09271')
#(93, 'Timothy', 'Zhang', '2000-08-27', 'Porterport', 'IA', '97619')

import sqlalchemy as db
import json
from datetime import date
# if you want to see your Customer class in action,
# change the following line to import your Customer class

class Customer:
    student_name = "Mika Devillier"

    def __init__(self, customer_id, first_name, last_name, dob, city, state, zip_code):
        self.id = customer_id
        self.firstname = first_name
        self.lastname = last_name
        self.dob = dob
        self.city = city
        self.state = state
        self.zip = zip_code

    def full_name(self):
        return self.firstname + " " + self.lastname
    
    def age(self):
        birth_day = date.fromisoformat(self.dob)
        today = date.today()
        age = today.year - birth_day.year 
        return int(age)
    def adult(self):
        return self.age() >= 18
    
    def to_json(self):
        return {
            "id": self.id,
            "first_name": self.firstname,
            "last_name": self.lastname,
            "dob": self.dob,
            "city": self.city,
            "state": self.state,
            "zip": self.zip,
            "age": self.age(),
            "full_name": self.full_name(),
            "adult": self.adult()
        }
    
def main():
	# connect and read from customer.sqlite
    engine = db.create_engine('sqlite:///customer.sqlite')
    connection = engine.connect()

    # get all the attributes from the customer table
    results = connection.execute(db.text("select * from customer"))

    # create a list of customer objects
    customers = []
    for row in results:
        c = Customer(row[0], row[1], row[2], row[3], row[4], row[5], row[6])
        customers.append(c.to_json())

    # close the database connection
    connection.close()

    # output to a json file
    with open('customers_assignment6.json', 'w') as output:
        json.dump(customers, output)


#main function call
main()
