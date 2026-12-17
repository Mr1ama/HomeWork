from fastapi import FastAPI, HTTPException

app = FastAPI(title="API станции роботов")

robots = [
    {"id": 1, "name": "Орион", "battery": 80, "status": "Готов к миссии"},
    {"id": 2, "name": "Вега", "battery": 15, "status": "Нужна зарядка"},
    {"id": 3, "name": "Нова", "battery": 55, "status": "Готов к миссии"},
]


@app.get("/robots")
def get_robots(needs_charging: bool = False):
    if needs_charging:
        return [
            robot
            for robot in robots
            if robot["battery"] <= 20
        ]
    return robots


@app.get("/robots/{robot_id}")
def get_robot(robot_id: int):
    for robot in robots:
        if robot["id"] == robot_id:
            return robot
    raise HTTPException(status_code=404, detail="Робот не найден")
