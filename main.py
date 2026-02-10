import amadeus
import sheety
import time
import os
from dotenv import load_dotenv


load_dotenv()

mysheet=os.getenv("MYSHEET")
key=os.getenv("KEY")
secret=os.getenv("SECRET")

working_data=amadeus.AmadeusAPI(key,secret)
sheety_data=sheety.get_data(mysheet)[mysheet] #to get our sheet as a dict
print(sheety_data)

#here we give the iata code of each city
for row in sheety_data:
    if row['iataCode']=="":
        row["iataCode"]=working_data.get_iata_code(row['city'])
        # slowing down requests to avoid rate limit
        time.sleep(2)

print(sheety_data)

#we edit_the_row_by adding the iata
for row in sheety_data:
    row_id=str(row['id'])
    new_data=sheety.edit_row(row,mysheet=mysheet,row_id=row_id)


