import random, json

from pydantic import BaseModel;
from typing import List;

class Contact(BaseModel):
    phone: str;
    work_phone: str;

class Adress(BaseModel):
    city: str;
    street: str;
    house_number: int;

class SystemUser(BaseModel):
    id: int;
    username: str;
    email: str;
    password: str;
    surname: str;
    name: str;
    isActive: bool;
    adress: Adress;
    contacts: List[Contact];

if __name__ == "__main__":
    #напишем основные параметры для класса
    id = random.randint(1, 1000);
    print(id);
    username = input("Введіть імя користувача: ").strip();
    if len(username) == 0:
        print("Імя користувача не може бути порожнім...");
        exit();
    surname = input("Прізвище: ").strip();
    if len(surname) == 0:
        print("Прізвище не може бути порожнім...");
        exit();
    email = input("Email: ").strip();
    if len(email) == 0:
        print("email не може бути порожнім...");
        exit();
    password = input("Password: ").strip();
    if len(password) == 0:
        print("Password не може бути порожнім");
        exit();
    name = input("Введіть псевдо: ").strip();
    isActive = True;
    city = input("Місто: ").strip();
    street = input("Вулиця: ").strip();
    try:
        house_number = int(input("Номер будинку: "));
    except ValueError:
        house_number = 0;
    phone = input("Телефон: ").strip();
    work_phone = input("Робочий телефон: ").strip();
    system_user = SystemUser(id = id,
                             username=username,
                             surname=surname,
                             email=email,
                             password=password,
                             name=name,
                             isActive=isActive,
                             adress=Adress(city=city,
                                           street=street,
                                           house_number=house_number),
                             contacts=[Contact(phone=phone, work_phone=work_phone)]);
    #теперь это добро превратим в json;
    json_str = system_user.model_dump_json();
    print(json_str);
    file = open("system_user.json", "w");
    file.write(json_str);
    file.close();
    #а теперь прочитаем это файл
    file = open("system_user.json", "r");
    json_str = json.load(file);
    file.close();
    #print(json_str);
    system_user = SystemUser.model_validate(json_str);
    print(system_user);





