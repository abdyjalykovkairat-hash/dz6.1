import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'homework_project.settings')
django.setup()

from django.contrib.auth import get_user_model
from users.serializers import UserSerializer

User = get_user_model()
user = User.objects.get(username='admin')

# Проверяем сериализатор
serializer = UserSerializer(user)
print("Сериализованные данные пользователя:")
print(serializer.data)

# Проверяем наличие поля phone
if 'phone' in serializer.data:
    print("\n✅ Поле 'phone' присутствует в сериализаторе")
else:
    print("\n❌ Поле 'phone' отсутствует в сериализаторе")

# Проверяем модель
print(f"\nПоле phone в модели: {user.phone}")
print(f"Тип поля phone: {type(user.phone)}")
