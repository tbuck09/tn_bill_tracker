"""
# TODO
* [ ] Add logging
* [x] Retrieve text from website
* [x] If bill isn't already tracked, create a "current" version for that bill to compare to.
* [x] Check if the text on the website matches the "current" version from the previous check.
  * [ ] If different:
    * [x] Overwrite the existing "current" version
    * [ ] Send notification (this is an item itself)
* [ ] Send email notification
* [ ] Enable iterating over multiple bill configs
    * Currently unable to run this over a given JSON array - or at least, it's very complicated to do so because of the CLI args and the way the shell is parsing strings from the JSON file (double-quotes causing errors)."
"""

#
from _configs import configs
from bill_tracker import BillTracker

if __name__ == "__main__":
    bt = BillTracker(
        general_assembly = configs.general_assembly,
        bill_number = configs.bill_number,
        chamber = configs.chamber,
        cache_path = configs.tracking_cache_path
    )

    bt.check_bill()