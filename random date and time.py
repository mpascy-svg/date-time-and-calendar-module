import random
import time

def GetRandomDate(startDate,endDate):
    print("printing random date between",startDate, "and", endDate)
    randomgenerator = random.random()
    dateformat='%m/%d/%Y'

    startTime=time.mktime(time.strptime(startDate, dateformat))
    endTime=time.mktime(time.strptime(endDate, dateformat))

    randomtime = startTime + randomgenerator * (endTime-startTime)
    randomDate = time.strftime(dateformat,time.localtime(randomtime))
    return randomDate

print("random Date =", GetRandomDate ("01/01/2016", "12/31/2018"

))