def get_attractions(city):

    attractions = {
        "东京": ["浅草寺","东京塔","秋叶原","涩谷十字路口"],
        "上海": ["外滩","东方明珠","迪士尼","豫园"],
        "北京": ["故宫","天安门","长城","颐和园"]
    }

    return attractions.get(city, ["暂无景点数据"])