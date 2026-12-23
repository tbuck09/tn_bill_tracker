"""
# TODO
* [ ] Add logging
* [x] Retrieve text from website
* [ ] If bill isn't already tracked, create a "current" version for that bill to compare to.
* [ ] Check if the text on the website matches the "current" version from the previous check.
  * [ ] If different:
    * [ ] Overwrite the existing "current" version
    * [ ] Send notification (this is an item itself)
* [ ] Send email notification
"""

from _configs import configs
import os
import requests
from bs4 import BeautifulSoup

def get_bill_status(html: str):
    soup = BeautifulSoup(html, 'html.parser')
    bill_status = soup.select("#tabpanel-bill-history")[0].select("table")[0].get_text()

    return bill_status

base_url = "https://wapp.capitol.tn.gov/apps/BillInfo/Default"
chamber_parsed = f"{configs.chamber[0].upper()}B"
bill_number_parsed = "{:04d}".format(int(configs.bill_number))
full_bill_number = f"{chamber_parsed}{bill_number_parsed}"
ga_number = configs.general_assembly
bill_url = f"{base_url}?BillNumber={full_bill_number}&ga={ga_number}"

print(f"Pulling bill data from {bill_url}")
res = requests.get(bill_url)
print("Bill data pulled successfully.")

current_filename = f"current_{ga_number}_{full_bill_number}.html"
if os.path.exists(current_filename):
    print(f"Tracking file exists for {ga_number}_{full_bill_number}. Bill is already actively tracked.")
    
    bill_status = get_bill_status(res.text)

    with open(current_filename, "r") as read_file, open(current_filename, "w") as write_file:
        previous_status= read_file.read()
        if bill_status != previous_status:
            print(f"Changes detected between last state recorded and present state at URL for {ga_number}_{full_bill_number}.")
            print("Update!")
            write_file.write(bill_status)
            print(f"File for tracking bill state updated for {ga_number}_{full_bill_number}")
else: # First time tracking this bill (presumably)
    print(f"{ga_number}_{full_bill_number} is not currently being tracked.")
    print(f"Writing bill state to a new file: {current_filename}")
    with open(current_filename, "w") as file:
        file.write(res.text)
        print(f"New file created to track bill {ga_number}_{full_bill_number}")
