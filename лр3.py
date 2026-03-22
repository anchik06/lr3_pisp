import numpy as np

def saaty(v):
    return v if v > 0 else 1 / abs(v)


#матрица попарных сравнений
def matrix(n, comparisons):
    """
    создаёт матрицу n×n из сравнений
    свойство реципрокности
    """
    m = np.ones((n, n))
    for (i, j), v in comparisons.items():
        if i != j:
            m[i, j] = saaty(v)
            m[j, i] = 1 / m[i, j]
    return m


#веса (нормировка + среднее)
def weights(m):
    norm = m / m.sum(axis=0)  #нормировка по столбцам
    return norm.mean(axis=1)  #среднее по строкам

def ahp():
    criteria = ["Зарплата", "Карьера", "Удалённость", "График", "Коллектив"]
    jobs = ["Компания А", "Компания Б", "Компания В"]
    #матрица сравнения критериев
    crit_comp = {
        (0, 1): 5, (0, 2): 3, (0, 3): 4, (0, 4): 2,
        (1, 2): 2, (1, 3): 3, (1, 4): 1,
        (2, 3): 2, (2, 4): -1, (3, 4): -2
    }

    #матрицы сравнения альтернатив
    alt_comp = {
        "Зарплата": {(0, 1): 3, (0, 2): 5, (1, 2): 2},
        "Карьера": {(0, 1): -2, (0, 2): 1, (1, 2): 3},
        "Удалённость": {(0, 1): 1, (0, 2): 4, (1, 2): 3},
        "График": {(0, 1): 2, (0, 2): 1, (1, 2): -1},
        "Коллектив": {(0, 1): 1, (0, 2): 2, (1, 2): 2}
    }

    #анализ матриц критериев
    cm = matrix(len(criteria), crit_comp)
    cw = weights(cm)

    print(f"веса критериев:")
    for i, c in enumerate(criteria):
        print(f"   {c}: {cw[i] * 100:.1f}%")

    #анализ матриц альтернатив
    aw = np.zeros((len(jobs), len(criteria)))
    for i, c in enumerate(criteria):
        m = matrix(len(jobs), alt_comp[c])
        aw[:, i] = weights(m)
    #умножение матрицы весов альтернатив на вектор весов критериев
    final = aw @ cw

    #рейтинг
    rating = sorted(zip(jobs, final), key=lambda x: x[1], reverse=True)
    print(f"итоговый рейтинг:")
    for i, (job, w) in enumerate(rating, 1):
        print(f"   {i}. {job}: {w * 100:.1f}%")

    print(f"выбор: {rating[0][0]}")
    return rating[0][0]


if __name__ == "__main__":
    ahp()