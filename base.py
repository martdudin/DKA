class Patient:
    def __init__(self, age, weight, weight_on_arrival):
        self.age = age
        self.weight = weight
        self.weight_on_arrival = weight_on_arrival

    def __str__(self):
        return f"Vanus [a]: {self.age}, Kaal [kg]: {self.weight}, Kaal saabudes [kg]: {self.weight_on_arrival}"

p1 = Patient(25, 10, 25)
print(p1.age)

# Ask the user for the initial parameters
def input_patient_readings():
    print("Vanus: ")
    age = input()
    print("Viimane teadaolev kaal [kg]: ")
    weight = input()
    print("Kaal saabumisel [kg]: ")
    weight_on_arrival = input()
    print(f"Vanus {age}, Viimane {weight}, Saabumisel {weight_on_arrival}")

def dka_raskusaste(weight, weight_on_arrival):
    """Calculate the DKA raskusaste and (at the moment) print it

    :param int weight: last recorded weight [kg]
    :param int weight_on_arrival: weight on arrival [kg]
    """
    if weight_on_arrival > weight: raise Exception("Weight on arrival > last recorded weight")
    difference = weight - weight_on_arrival
    diff_percent = difference * 100 / weight
    #TODO: At the moment is print, but most likely will need to change
    if diff_percent < 5:
        print("DKA raskusaste: Kerge")
    if diff_percent >= 5 and diff_percent < 7:
        print("DKA raskusaste: Keskmine")
    if diff_percent >= 7:
        print("DKA raskusaste: Raske")

def vedeliku_kiirus(sailitusvedelik, vedeliku_defitsiit):
    """Calculate the vedeliku üleandmise kiirus in the unit ml/h

    :param int sailitusvedelik: amount in [ml]
    :param int vedeliku_defitsiit: amount in [ml]
    :return int: speed of ingestion in [ml/h]
    """
    speed = (sailitusvedelik + 0.5 * vedeliku_defitsiit) / 24
    return speed

def sailitusvedelik_vajadus(weight):
    """Calculate required ml/

    :param int weight: weight of patient
    :return integer: how many ml of "sailitusvedelik" per 24h
    """
    if weight < 11:
        return 100
    elif weight > 10 and weight <21:
        bonus = 50 * (weight - 10)
        return 1000 + bonus
    else:
        bonus = 20 * (weight - 20)
        return 1500 + bonus