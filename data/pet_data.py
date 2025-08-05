def create_pet_payload(name="doggie", status="available"):
    return {
        "id": 0,
        "category": {
            "id": 0,
            "name": "string"
        },
        "name": name,
        "photoUrls": ["string"],
        "tags": [
            {
                "id": 0,
                "name": "string"
            }
        ],
        "status": status
    }
