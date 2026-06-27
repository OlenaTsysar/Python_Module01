
def empty(n):

    while True:
        if n == '':
            print('Vveli pustuju stroku')
            n = input('Vvedite estse ras: ')
        else:
            return n


def valid_name():

    name = empty(input('Vvedite imja: '))
    return name




def valid_phone():

    while True:
        phone = empty(input('vvedite telefon: '))
        if len(phone) == 13 and phone.startswith('+') and phone[1:].isdigit():
            return phone




def valid_email():

    while True:
        email = empty(input('Vvedite email: '))
        if  '@' in email and '.' in email:
            return email
            break


def write_file(v):
    with open('contact.txt', 'a') as file:
        file.write(v + '\n')

def read_file():
    with open("contact.txt", 'r') as file:
        contact_list = file.readlines()
        return contact_list
    

def list_contacts():
    contacts = []
    contact = {}
    list1 = read_file()

    for x in list1:
        x = x.split(' | ')

        contact = {
            'name': x[0],
            'phone': x[1],
            'email': x[2]
            }
        contacts.append(contact)
    
    return contacts

def add_contact():
    contacts = []
    contact = {}
    contact["name"] = valid_name()
    contact["phone"] = valid_phone()
    contact["email"] = valid_email()
    contacts.append(contact)

    d = f'{contact["name"]} | {contact["phone"]} | {contact["email"]}'
    write_file(d)
    print("✅ Контакт успешно добавлен!")


def search_contact():  
    contacts = []
    contact = {}
    contacts = list_contacts()

    name1 = valid_name()
    phone1 = valid_phone()
    found = False
    for contact in contacts:

        if contact["name"] == name1 or contact["phone"] == phone1:
            print(contact)
            
        else:
            found = True
   

    if not found:
        print("❌ Контакт не найден.") 
        return   

def delete_contact():
    contacts = []
    contact = {}
    contacts = list_contacts()
    len_cont = len(contacts)

    name1 = valid_name()
    phone1 = valid_phone()
    count = 0

    with open('contact.txt', 'w') as file:
        
        for contact in contacts:
            if contact["name"] == name1 or contact["phone"] == phone1:
                print("✅ Контакт удалён!")
               
            else:
                d = f'{contact["name"]} | {contact["phone"]} | {contact["email"]}'
                file.write(d)
                count += 1
 
        if count == len_cont:
            print("❌ Контакт не найден.")


def edit_contact(): 
    contacts = []
    contact = {}
    contacts = list_contacts()

    name1 = valid_name()
    phone1 = valid_phone() 
    found = False
    
    for contact in contacts:

        if contact["name"] == name1 or contact["phone"] == phone1:
            contact["name"] = valid_name()
            contact["phone"] = valid_phone()
            contact["email"] = valid_email()
            print(contact)
            found = True
            print("✅ Контакт обновлён!")
            break

    if found != True:
        print("❌ Контакт не найден.")

    with open('contact.txt', 'w') as file:
        for contact in contacts:
            d = f'{contact["name"]} | {contact["phone"]} | {contact["email"]}'
            file.write(d)
   

def sort_contact():
    contacts = []
    contact = {}
    contacts = list_contacts()

    contacts.sort(key = lambda x: x['name'])
 
    for x in contacts:
        x = f'x["name"] | x["phone"] | x["email"]'

    print(contacts)

print('1. Добавить контакт')
print('2. Найти контакт')
print('3. Удалить контакт')
print('4. Обновить контакт')
print('5. Просмотреть контакты')
print('6. Выйти')

while True:
    choice = int(input('Vvedite svoi vibor: '))

    match choice:
        case 1:
            add_contact()
        case 2:
            search_contact()
        case 3:
            delete_contact()
        case 4:
            edit_contact()
        case 5:
            sort_contact()
        case 6:
            break
        case _:
            print('❌ Неверный выбор. Попробуйте снова.')
