passwords = {}
def create_password(service, password):
    """Создает новый пароль для указанного сервиса"""
    passwords[service] = password 

def check_passwords():
    """Возвращает словарь всех паролей"""
    return passwords 

def delete_password(service):
    """Удаляет пароль сервиса"""
    if service in passwords:
        del passwords[service] 
        return True
    return False 

def update_password(service, new_password):
    """Обновляет пароль сервиса"""
    if service in passwords:
        passwords[service] = new_password
        return True 
    return False
