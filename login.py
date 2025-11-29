def login(username, password):
   """
   Функція для входу в систему
   """
   if username and password:
       print(f"Користувач {username} увійшов у систему")
       return True
   return False

if __name__ == "__main__":
   login("admin", "password123")
