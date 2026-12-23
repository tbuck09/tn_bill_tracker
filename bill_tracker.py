from typing import List
import os
import requests
from bs4 import BeautifulSoup

ZLEAD = 4

class UrlConstructor:
    def __init__(self, general_assembly: int, bill_number: int, chamber: str):
        self.BASE_URL = "https://wapp.capitol.tn.gov/apps/BillInfo/Default"

        self.general_assembly: int = general_assembly
        self.bill_number: str = str(bill_number).zfill(ZLEAD)
        self.chamber: str = chamber[0].upper()
        self.params: List = self._build_params()
        self.target_url: str = self._set_target()
        print(self.target_url)

    def _build_params(self) -> List:
        params_dict = {
            "BillNumber": f"{self.chamber}B{self.bill_number}",
            "ga": self.general_assembly
        }

        params = [f"{k}={v}" for k, v in params_dict.items()]

        return params

    def _set_target(self) -> str:
        params = "&".join(self.params)
        target = f"{self.BASE_URL}?{params}"

        return target

    
class BillTracker:
    def __init__(self, general_assembly: int, bill_number: int, chamber: str, cache_path: str = None):
        self.general_assembly = int(general_assembly)
        self.bill_number = int(bill_number)
        self.chamber = str(chamber)
        self.cache_path = cache_path
        self.bill_id = f"{self.general_assembly}_{self.chamber}{self.bill_number}"

        uc = UrlConstructor(self.general_assembly, self.bill_number, self.chamber)
        self.url = uc.target_url

        self.current_filepath = self._set_current_filepath()

    def _set_current_filepath(self) -> str:
        filepath = self.cache_path or '.'
        filename = f"current_{self.bill_id}.html"

        return os.path.join(filepath, filename)

    def check_bill(self):
        res = self._request_bill()
        remote_state = self._parse_html(res.text)

        is_tracked = self._is_tracked()

        if not is_tracked:
            self._start_tracking(remote_state)
        else:
            cached_state = self._get_cached_state()

            is_updated = not self._is_match(cached_state, remote_state)

            if is_updated:
                self._update_state(remote_state)

    def _request_bill(self) -> requests.Response:
        print(f"Pulling bill data from {self.url}")
        res = requests.get(self.url)
        res.raise_for_status()
        print("Bill data pulled successfully.")
        
        return res

    def _parse_html(self, html_doc: str) -> str:
        soup = BeautifulSoup(html_doc, 'html.parser')
        bill_status = soup.select("#tabpanel-bill-history")[0].select("table")[0].get_text() # soup.select() returns an array. We're only looking for the first table, which is on the left in the UI.

        return bill_status

    def _is_tracked(self) -> bool:
        is_tracked = os.path.exists(self.current_filepath)
        if is_tracked:
            print(f"Tracking file exists for {self.bill_id}. Bill is already actively tracked.")
        else:
            print(f"{self.bill_id} is not currently being tracked.")

        return is_tracked

    def _start_tracking(self, bill_state: str) -> None:
        print(f"Writing bill state to a new file: {self.current_filepath}")

        with open(self.current_filepath, "w") as file:
            file.write(bill_state)

        print(f"New file created to track bill {self.bill_id} at path: {self.current_filepath}")

    def _get_cached_state(self) -> str:
        state = None

        with open(self.current_filepath, "r") as file:
            state = file.read()

        return state

    def _is_match(self, cached_html: str, current_html) -> bool:
        match = cached_html == current_html
        if match:
            print("No state change.")
        else:
            print(f"Changes detected between last state recorded and present state at URL for {self.bill_id}.")

        return match

    def _update_state(self, new_state: str) -> None:
        print("Update!")
        print(f"\tSee changes at {self.url}")

        with open(self.current_filepath, "w") as file:
            file.write(new_state)
        
        print(f"File for tracking bill state updated for {self.bill_id}")
