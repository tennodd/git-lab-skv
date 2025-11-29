def signup(username, email, password):
   """
   Функція реєстрації нового користувача
   """
   if username and email and password:
      print(f"Користувач {username} зареєстрований з email {email}")
      return True
   return False

if __name__ == "__main__":
   signup("newuser", "user@example.com", "securepass")
