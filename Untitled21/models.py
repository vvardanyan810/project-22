import json
import os
class Contact:

    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def to_dict(self):
        return{
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
        }    
 

    classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["phone"], data["email"])    

    def __str__(self):
        return f"{self.name} | {self.phone} | {self.email}"

class ContactBook:
    def __init__(self, filename="contact.json"):
        self.filename = filename
        self.contacts = []
        self.load()

    def add(self, contact):
        self.contacts.append(contact)
        self.save()

    def remove(self, name):
        for c in self.contacts:
            if c.name.lower() == name.lower():
                self.contacts.remove(c)
                self.save()
                return True
            return False
    def search(self, keyword):
        keyword = keyword.lower()
        return[
            c for c in self.contacts
            if keyword in c.name.lower()
            or keyword in c.phone.lower()
            or keyword in c.email.lower()
        ]            
    def list_all(self):
        return self.contacts

    def save(self):
        data = [c.to_dict() for c in self.contacts]
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self):
        if not os.path.exists(self.filename):
            self.contacts = []
            return
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load()
            self.contacts = [Contact.from_dict(item) for item in data]        
        except (json.JSONDecodeError,KeyError):

            self.contacts = []    
            
        
