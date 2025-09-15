import sqlite3

# Создаем подключение к базе данных (файл my_database.db будет создан)
db = sqlite3.connect('cartographer.db')

# Cоздает объект "курсор" для выполнения SQL-запросов и операций с базой данных
cursor = db.cursor()

# Создаем объект "Users" в базе данных
cursor.execute('''
CREATE TABLE IF NOT EXISTS Users (
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT NOT NULL,
age INTEGER NOT NULL
)
''')

# Создаем объект "Left Angels" в базе данных
cursor.execute('''
CREATE TABLE IF NOT EXISTS Left_Angels (
id INTEGER PRIMARY KEY AUTOINCREMENT,
userId INTEGER,
left_ankle FLOAT,
left_ankle_min FLOAT,
left_ankle_max FLOAT,
left_knee FLOAT,
left_knee_min FLOAT,
left_knee_max FLOAT,
left_hip_joint FLOAT,
left_hip_joint_min FLOAT,
left_hip_joint_max FLOAT,
FOREIGN KEY (userId) REFERENCES Users (id) ON DELETE CASCADE                                                                          
)
''')

# Создаем объект "Right Angels" в базе данных
cursor.execute('''
CREATE TABLE IF NOT EXISTS Right_Angels (
id INTEGER PRIMARY KEY AUTOINCREMENT,
userId INTEGER,
right_ankle FLOAT,
right_ankle_min FLOAT,
right_ankle_max FLOAT,
right_knee FLOAT,
right_knee_min FLOAT,
right_knee_max FLOAT,
right_hip_joint FLOAT,
right_hip_joint_min FLOAT,
right_hip_joint_max FLOAT,
FOREIGN KEY (userId) REFERENCES Users (id) ON DELETE CASCADE                                                                                                 
)
''')

# Создаем объект "Front Angels" в базе данных
cursor.execute('''
CREATE TABLE IF NOT EXISTS Front_Angels (
id INTEGER PRIMARY KEY AUTOINCREMENT,
userId INTEGER,
left_hip_joint FLOAT,
left_hip_joint_min FLOAT,
left_hip_joint_max FLOAT,
right_hip_joint FLOAT,
right_hip_joint_min FLOAT,
right_hip_joint_max FLOAT,
FOREIGN KEY (userId) REFERENCES Users (id) ON DELETE CASCADE                                                                                                 
)
''')

# Добавляем нового пользователя
#cursor.execute('INSERT INTO Users (username, email, age) VALUES (?, ?, ?)', ('newuser', 'newuser@example.com', 28))

# Сохраняем изменения и закрываем соединение
db.commit()
db.close()