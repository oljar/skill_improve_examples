class  Contact:
    all_contacts= []
    def __init__(self,name,email):
        self.name = name
        self.email = email
        Contact.all_contacts.append(self) # Python szuka w instancjach i klasie gdy wywołanie metody.all_contacts

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"{self.name!r}, {self.email!r})"
            f")"
        )

class Supplier(Contact):

    def order(self,order):
        "Metoda nadpisana"
        print(f"Order {order} from {self.name}")


c_1 = Contact("John","john@wp.pl")
c_2 = Supplier("Jane","jane@wp.pl")

c_3 = Supplier("Janet","janet@wp.pl")
# print("Tylko dostawcy:")
# for c in Contact.all_contacts:
#     if isinstance(c, Contact):
#         print(c)


print(c_3.all_contacts)

##########################################################
# jeśli chcesz zapisać dane w zmiennej klasowej

class Foo:
    _storage = {}

    def __init__(self, value):
        Foo._storage[id(self)] = value

    def get_value(self):
        return Foo._storage[id(self)]

obj = Foo(999)
print(obj.get_value())   # 999  # wyświetli
print(obj.__dict__)      # {} # nie wyświeli

########################################################################

class ContactList(list['Contact']):  # type hinting
    def search(self, name):
        matching_contacts = []
        for contact in self:
            if name in contact.name:
                matching_contacts.append(contact)
        return matching_contacts
class Contact:
    all_contacts = ContactList()
    def __init__(self, name, email):
        self.name = name
        self.email = email
        Contact.all_contacts.append(self)
    def __repr__(self):
        return (
            f"{self.__class__.__name__}("f"{self.name!r}, {self.email!r})"
        f")"
        )
class Friend(Contact):
    def __init__(self,name,email,phone):
        super().__init__(name,email)        # super powoduje że bazowa metoda __init__ jest wywołana
        self.phone = phone


c1=Contact("Jan ","jan@wp.pl")
c2=Contact("Janet","janet@wp.pl")
c3=Contact("Janet","janet@wp.pl")
c4=Friend(name="Kola",email="kola@wp.pl",phone=123456789)



print ( Contact.all_contacts)
print ( c4.phone)