from argparse import ArgumentParser

parser = ArgumentParser(
    prog="Bill Tracker",
    description="Tracks status of a given bill in the Tennessee House or Senate and sends notification."
)

parser.add_argument('-a', '--general_assembly', type=int, help="General Assembly number.")
parser.add_argument('-b', '--bill_number', type=int, help="Bill number. (No leading 0s.)")
parser.add_argument('-c', '--chamber', type=str.lower, choices=['house', 'senate', 'h', 's'], help="Chamber: House or Senate.")

args = parser.parse_args()
