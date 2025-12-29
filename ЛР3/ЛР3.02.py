import copy
def config(base, **overrides):
    result = copy.deepcopy(base)
    def deep_update(target, src):
        for key, value in src.items():
            if isinstance(value, dict) and isinstance(target.get(key), dict):
                deep_update(target[key], value)
            else:
                target[key] = value
    deep_update(result, overrides)
    return result
# ==== ПРОВЕРКА (будет вывод!) ====
base = {"db": {"host": "localhost", "port": 3306}}
new_config = config(base, db={"port": 3307})
print("Результат config():")
print(new_config)
print("\nИсходный base (должен остаться таким же):")
print(base)
import copy
def config(base, **overrides):
    result = copy.deepcopy(base)
    def deep_update(target, src):
        for key, value in src.items():
            if isinstance(value, dict) and isinstance(target.get(key), dict):
                deep_update(target[key], value)
            else:
                target[key] = value
    deep_update(result, overrides)
    return result
