from clients.base_client import BaseClient

class PetClient(BaseClient):
    def create_pet(self, pet_data):
        headers = {
            "accept": "application/json",
            "Content-Type": "application/json"
        }
        return self.post("/pet", json=pet_data, headers=headers)
