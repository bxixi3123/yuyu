from app import app, db, Food, User

with app.app_context():
    # 检查是否有食物数据
    foods = Food.query.all()
    print(f"现有食物数量: {len(foods)}")
    for food in foods:
        print(f"- {food.food_name} (卡路里: {food.calories}, 推荐时间: {food.recommend_time}, 天气: {food.weather_conditions})")
    
    # 检查是否有用户数据
    users = User.query.all()
    print(f"\n现有用户数量: {len(users)}")
    for user in users:
        print(f"- 用户ID: {user.user_id}, 健康状况: {user.health_condition}, 过敏食物: {user.allergic_foods}")