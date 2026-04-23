import os
import django
from django.test import RequestFactory
from django.contrib.auth import get_user_model
from users.views import user_me

# Устанавливаем настройки Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'homework_project.settings')
django.setup()

# Создаем фабрику запросов
factory = RequestFactory()

# Получаем модель пользователя
User = get_user_model()

# Создаем тестового пользователя
user = User.objects.get(username='admin')

# Создаем запрос
request = factory.get('/api/users/me/')
request.user = user

# Вызываем view
response = user_me(request)

# Выводим результат
print(f"Status Code: {response.status_code}")
print(f"Response Data: {response.data}")

# Проверяем наличие поля phone
if 'phone' in response.data:
    print("✅ Поле 'phone' присутствует в ответе API")
else:
    print("❌ Поле 'phone' отсутствует в ответе API")

print("\nПолный ответ:")
import json
print(json.dumps(response.data, indent=2, ensure_ascii=False))
